# Telegram Gruvbox (Linux / Desktop)

Gruvbox dark theme for Telegram Desktop on Linux, designed to match [telegram-gruvbox-android](https://github.com/dehumanized-i/telegram-gruvbox-android) and cover the latest `desktop-app/lib_ui` color palette.

## Installation

1. Download `gruvbox.tdesktop-theme` from the latest release (or directly from this repository).
2. Send or drag `gruvbox.tdesktop-theme` into your **Saved Messages** in Telegram Desktop.
3. Click the file to preview it, then click **Apply This Theme**.

You can also apply it from **Settings → Chat Settings → Choose from file** (or the theme menu) by selecting `gruvbox.tdesktop-theme`.

## Customization & Manual Build

All color definitions live in `palette.json` using the official Gruvbox Dark hex values. `build.py` (Python 3 standard library only, no extra packages required) generates `colors.tdesktop-theme` and packages it with a matching solid `bg0_hard` (`#1d2021`) `background.png` into `gruvbox.tdesktop-theme`:

```bash
# Edit hex values or key mappings in palette.json, then rebuild:
python3 build.py
```

This regenerates `colors.tdesktop-theme` and `gruvbox.tdesktop-theme` in the repository root.

## Credits

Gruvbox dark palette: [morhetz/gruvbox](https://github.com/morhetz/gruvbox)

Color key reference: [desktop-app/lib_ui](https://github.com/desktop-app/lib_ui/blob/master/ui/colors.palette)

## License

This project is licensed under the [MIT License](LICENSE).
