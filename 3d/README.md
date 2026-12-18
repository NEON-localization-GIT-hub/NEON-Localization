# NEON 3D Viewer

[Language catalog](index.txt) · [Translations](lang/)

Fetch `https://raw.githubusercontent.com/NEON-localization-GIT-hub/NEON-Localization/main/3d/index.txt` once. Resolve a selected ID relative to that URL, for example `lang/003.txt` for Ukrainian. No directory scan is needed.

## Catalog

Each UTF-8 line contains a BCP 47 tag, a permanent three-digit file ID, a positive integer revision and the native display name. Split at the first three spaces only. Never renumber languages. Increase the revision when the corresponding file changes. Publish the file and catalog together.

Prefer an explicit user choice. In automatic mode, try the device locales in order, matching the full tag first, then a compatible script and base language. Map Chinese in TW, HK and MO to zh-Hant and Chinese in CN and SG to zh-Hans. Prefer pt-BR for Brazil and pt elsewhere. Use built-in English when no match is available.

## Translation format

UTF-8, LF, no BOM. The first line is a display identifier such as 🌐«UA». Use the catalog tag for locale matching. Headers use uppercase tags except UK → UA for compatibility with the supplied example.

The next 131 lines are positional. Preserve duplicate entries and line order. Strip only the opening &« and the final » from each line. Inner quotation marks are part of the text. Append new strings at the end and retain a built-in fallback for missing entries.

Cache the catalog and the last valid translation locally. Validate new downloads before replacing a cached file. Keep user edits separately. These are integration notes for the Android client.

## Review

Ukrainian is the original. English is the translation reference. Other translations are machine-assisted drafts and need native review, especially for CAD terminology. Run `python3 3d/check.py` before publishing changes.
