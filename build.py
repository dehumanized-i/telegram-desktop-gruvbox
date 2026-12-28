#!/usr/bin/env python3
"""Build colors.tdesktop-theme and gruvbox.tdesktop-theme from palette.json."""

import json
import struct
import zipfile
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PALETTE_FILE = ROOT / "palette.json"
COLORS_FILE = ROOT / "colors.tdesktop-theme"
OUTPUT_FILE = ROOT / "gruvbox.tdesktop-theme"


def normalize_hex(hex_str: str) -> str:
    """Validate and normalize #RRGGBB or #RRGGBBAA hex string to lowercase."""
    if not isinstance(hex_str, str) or not hex_str.startswith("#"):
        raise ValueError(f"Expected hex color starting with '#': {hex_str!r}")
    h = hex_str[1:].lower()
    if len(h) not in (6, 8) or not all(c in "0123456789abcdef" for c in h):
        raise ValueError(f"Unsupported hex color format: {hex_str!r}")
    return f"#{h}"


def solid_png(hex_str: str, size: int = 16) -> bytes:
    """Encode a solid RGB PNG using only the Python standard library."""
    h = normalize_hex(hex_str)[1:]
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)

    def chunk(chunk_type: bytes, data: bytes) -> bytes:
        crc = zlib.crc32(chunk_type + data) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + chunk_type + data + struct.pack(">I", crc)

    header = b"\x89PNG\r\n\x1a\n"
    ihdr = struct.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0)
    raw = (b"\x00" + bytes((r, g, b)) * size) * size
    idat = zlib.compress(raw, level=9)
    return header + chunk(b"IHDR", ihdr) + chunk(b"IDAT", idat) + chunk(b"IEND", b"")


def main() -> None:
    data = json.loads(PALETTE_FILE.read_text(encoding="utf-8"))
    palette = {k: normalize_hex(v) for k, v in data.get("palette", {}).items()}
    wallpaper_key = data.get("wallpaper", "bg0_hard")
    wallpaper_hex = palette[wallpaper_key] if wallpaper_key in palette else normalize_hex(wallpaper_key)
    theme = data["theme"]

    lines = [
        "// Telegram Gruvbox Dark (Linux / Desktop)",
        "// Generated from palette.json by build.py — do not edit directly.",
        "",
    ]
    for key, raw_val in theme.items():
        if raw_val in palette:
            hex_val = palette[raw_val]
            lines.append(f"{key}: {hex_val}; // {raw_val}")
        else:
            hex_val = normalize_hex(raw_val)
            lines.append(f"{key}: {hex_val};")

    colors_bytes = ("\n".join(lines) + "\n").encode("utf-8")
    COLORS_FILE.write_bytes(colors_bytes)

    bg_bytes = solid_png(wallpaper_hex)

    with zipfile.ZipFile(OUTPUT_FILE, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for filename, payload in (("colors.tdesktop-theme", colors_bytes), ("background.png", bg_bytes)):
            info = zipfile.ZipInfo(filename, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, payload)

    print(f"Built {COLORS_FILE.name} and {OUTPUT_FILE.name} ({len(theme)} keys)")


if __name__ == "__main__":
    main()
