# Third-party notices

The Machine is open source under AGPL-3.0-only (see [LICENSE](LICENSE)). It does not copy or bundle third-party source code (fonts, icons, number words, emoji names and what draws a map aside, below): it runs on top of software you install yourself, which keeps its own license. This file lists that software and its license, for convenience.

## OpenClaw

The Machine is a service with an OpenClaw plugin. The installer installs OpenClaw from npm (`npm install -g openclaw`); that package ships its own `LICENSE` and `THIRD_PARTY_NOTICES.md`. The plugin imports OpenClaw's plugin SDK at run time from your installation.

```
MIT License

Copyright (c) 2026 OpenClaw Foundation

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Node packages

The installer installs these from npm at the exact versions in `package-lock.json` (`npm ci`, no install scripts). The to-do chat uses them to read a to-do's session from the OpenClaw Gateway. Each package ships its own license.

| Package | Version | License |
| --- | --- | --- |
| `@openclaw/gateway-client` | 2026.8.1 | MIT, OpenClaw Foundation |
| `@openclaw/gateway-protocol` | 2026.8.1 | MIT, OpenClaw Foundation |
| `ws` | 8.21.3 | MIT |
| `ipaddr.js` | 2.5.0 | MIT |
| `typebox` | 1.3.16 | MIT |

## Optional tools

Installed from their own package sources only when you use the feature that needs them. Each keeps its own license and copyright notice.

| Software | Used for | License |
| --- | --- | --- |
| Node.js | runs OpenClaw and the plugin | MIT |
| Python | runs the service | PSF License |
| Tailscale | private dashboard access | BSD-3-Clause |
| [`wacli`](https://github.com/openclaw/wacli), installed from the [Salesflare/wacli](https://github.com/Salesflare/wacli) fork (upstream plus read-only profile picture lookups) | local WhatsApp store, owner-approved WhatsApp sends and profile pictures | MIT, Copyright (c) 2026 Peter Steinberger |
| [Telethon](https://codeberg.org/Lonami/Telethon) 1.45.0, unpacked from PyPI by `machine/setup/telegram_release.py` (`pins/telegram-pin.json`) | Telegram chats: the logged-in device, reads and owner-approved sends | MIT, Copyright (c) 2016-Present LonamiWebs |
| [signal-cli](https://github.com/AsamK/signal-cli) 0.14.11, downloaded from its GitHub releases by `machine/setup/signal_release.py` (`pins/signal-pin.json`, checked against its sha256) and run as a separate program | Signal chats: the linked device, reads and owner-approved sends | GPL-3.0-only, Copyright (C) AsamK and contributors |
| [pyaes](https://github.com/ricmoo/pyaes) 1.6.1 | Telethon's AES | MIT, Copyright (c) 2014 Richard Moore |
| [rsa](https://github.com/sybrenstuvel/python-rsa) 4.9.1 | Telethon's RSA | Apache-2.0 |
| [pyasn1](https://github.com/pyasn1/pyasn1) 0.6.5 | used by rsa | BSD-2-Clause |
| [qrcode](https://github.com/lincolnloop/python-qrcode) 8.2 | the Telegram login QR code | BSD-3-Clause |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) 1.2.1 and the packages pinned in `pins/voice-requirements.txt` (without its media decoder, PyAV and FFmpeg), installed into their own virtualenv on first use | voice input on your own Machine, with a Whisper model from Hugging Face (`Systran/faster-whisper-small` or `-base`) | MIT; each package keeps its own license |
| [WeSpeaker](https://github.com/wenet-e2e/wespeaker) ResNet34-LM speaker model, trained on VoxCeleb, as ONNX from Hugging Face (`csukuangfj/speaker-embedding-models`, pinned revision), downloaded only with the `listen_voice_labels` experiment on | telling voices apart in Listen all day, on your own Machine (`machine/voice/voice_labels.py`) | CC BY 4.0, WeSpeaker authors |

## The search program

With `meaning_search` on, The Machine downloads a small program of its own (`search-core/`, in Rust) from this repository's releases. These packages are built into it, unmodified. Each is used under the MIT License, whose text is under [OpenClaw](#openclaw) above, with these copyright notices where the package has one:

| Package | Copyright |
| --- | --- |
| [memmap2](https://github.com/RazrFalcon/memmap2-rs) | Copyright (c) 2020 Yevhenii Reizner, Copyright (c) 2015 Dan Burkert |
| [serde_json](https://github.com/serde-rs/json), [serde_core](https://github.com/serde-rs/serde), [itoa](https://github.com/dtolnay/itoa), [zmij](https://github.com/dtolnay/zmij) | none in the package |
| [memchr](https://github.com/BurntSushi/memchr) | Copyright (c) 2015 Andrew Gallant |
| [libc](https://github.com/rust-lang/libc) and the Rust standard library | Copyright (c) The Rust Project Developers |
| [musl](https://musl.libc.org), on Linux | Copyright (c) 2005-2020 Rich Felker, et al. |

Its model, EmbeddingGemma 300M in 4 bits as [ggml-org](https://huggingface.co/ggml-org/embeddinggemma-300M-qat-q4_0-GGUF) publishes it, is not part of this repository. The Machine downloads it from there and converts it on your computer. It is provided under the [Gemma Terms of Use](https://ai.google.dev/gemma/terms), kept next to the model with a notice of the change (`pins/Gemma-Terms.txt`).

## Source Serif 4

The dashboard's headings use Source Serif 4 by Adobe, bundled unmodified as `brand/fonts/source-serif-4-latin.woff2` (the Latin subset Google Fonts serves). It is licensed under the SIL Open Font License 1.1; the full license is in [brand/fonts/OFL.txt](brand/fonts/OFL.txt).

## Inter

The dashboard's interface text uses Inter by The Inter Project Authors, bundled unmodified as `brand/fonts/inter-latin.woff2`, `brand/fonts/inter-cyrillic.woff2` and `brand/fonts/inter-cyrillic-ext.woff2` (the Latin, Cyrillic and Cyrillic Extended subsets Google Fonts serves). It is licensed under the SIL Open Font License 1.1; the full license is in [brand/fonts/Inter-OFL.txt](brand/fonts/Inter-OFL.txt).

The Wear OS watch face shows the date, the ring numbers and labels and the battery level in a fixed-weight instance of Inter (`mobile/android/watchface/src/main/res/font/machine_sans.ttf`), cut down to the characters it shows and with tabular figures turned on. It is under the same license.

## Nunito

The Wear OS watch face shows the time and the to-do count in Nunito by The Nunito Project Authors, as fixed-weight instances of the variable font cut down to the characters they show (`mobile/android/watchface/src/main/res/font/machine_time.ttf` and `machine_round.ttf`). It is licensed under the SIL Open Font License 1.1; the full license is in [brand/fonts/Nunito-OFL.txt](brand/fonts/Nunito-OFL.txt).

## Maps

The map under an answer in Chat is drawn by [Leaflet](https://leafletjs.com) 1.9.4 (BSD-2-Clause, Copyright (c) 2010-2023, Volodymyr Agafonkin, Copyright (c) 2010-2011, CloudMade) and [protomaps-leaflet](https://github.com/protomaps/protomaps-leaflet) 5.1.0 (BSD-3-Clause, Copyright 2021-2024 Protomaps LLC), copied from npm into `dashboard/map/` without their source map line, with their licenses beside them. `dashboard/map/package-lock.json` names these versions and what is built into them, so GitHub's and Aikido's security feeds warn when one of them has a known problem.

The map itself and the points of addresses are © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors, under the [Open Database License](https://opendatacommons.org/licenses/odbl/). The map's pieces come from the daily build of [Protomaps](https://protomaps.com), cut by `scripts/map_build.py`; the addresses come from [Photon's dump](https://download1.graphhopper.com/public/), packed by `scripts/map_addresses.py`.

## Unicode CLDR

The currency names in `machine/admin/currency_names.json` and the currency of each country in `machine/admin/country_currencies.json` come from the Unicode Common Locale Data Repository
([cldr-json](https://github.com/unicode-org/cldr-json) 49.1.0), made by `scripts/currency_names.py`, under the
[Unicode License v3](https://www.unicode.org/license.txt). Copyright © 1991-2026 Unicode, Inc.

## Simple Icons

The one-color source marks in the dashboard's rows (a to-do's source, the last check, search, timelines) are separate files in `dashboard/logos/mono/`, most of them paths from [Simple Icons](https://simpleicons.org)
(CC0 1.0), the rest simplified one-color versions drawn for The Machine. Their sources are in
[dashboard/logos/mono/NOTICE.md](dashboard/logos/mono/NOTICE.md). The logos and names are trademarks of their owners;
they only show which service a message came from or goes out on.

The service logos in Connections (its cards and + Add) are separate files in `dashboard/logos/`. Their sources and terms (Simple Icons
under CC0 1.0, the Android robot under CC BY 3.0, and others under their owners' brand terms) are in
[dashboard/logos/NOTICE.md](dashboard/logos/NOTICE.md). They are not covered by the AGPL.

## opuscule

The engine (`the-machine-engine`) reads voice messages with [opuscule](https://github.com/bryal/opuscule) 0.2.2, unchanged, under the [Mozilla Public License 2.0](https://mozilla.org/MPL/2.0/). Its source code is at that address and on [crates.io](https://crates.io/crates/opuscule/0.2.2).

## TinyASR

The engine turns speech into text with [tinyasr](https://github.com/dkaraush/tinyasr) (commit c2e03f2, copied unchanged into [engine/vendor/tinyasr](engine/vendor/tinyasr)), Telegram's TinyASR, under the
[Apache License 2.0](engine/vendor/tinyasr/LICENSE). A Machine downloads its models from [TelegramMessenger/TinyASR](https://huggingface.co/TelegramMessenger/TinyASR)
under the same license. They were trained primarily on [YODAS v3](https://huggingface.co/datasets/espnet/yodas3) (ESPnet, CC BY 3.0), and come with
[Silero VAD](https://github.com/snakers4/silero-vad) (MIT, Copyright (c) 2020-present Silero Team).

## emoji-data

`machine/emoji_names.json` holds the names Slack has for the standard emojis, taken from [emoji-data](https://github.com/iamcal/emoji-data) by `scripts/emoji_names.py`.

```
The MIT License (MIT)

Copyright (c) 2013 Cal Henderson

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Unicode CLDR number words

`machine/learning/number_words.json` holds the words for numbers in some 20 languages, taken from the Unicode CLDR data in ICU by `scripts/number_words.py`.

```
UNICODE LICENSE V3

COPYRIGHT AND PERMISSION NOTICE

Copyright © 2001–2026 Unicode, Inc.

NOTICE TO USER: Carefully read the following legal agreement. BY
DOWNLOADING, INSTALLING, COPYING OR OTHERWISE USING DATA FILES, AND/OR
SOFTWARE, YOU UNEQUIVOCALLY ACCEPT, AND AGREE TO BE BOUND BY, ALL OF THE
TERMS AND CONDITIONS OF THIS AGREEMENT. IF YOU DO NOT AGREE, DO NOT
DOWNLOAD, INSTALL, COPY, DISTRIBUTE OR USE THE DATA FILES OR SOFTWARE.

Permission is hereby granted, free of charge, to any person obtaining a
copy of data files and any associated documentation (the "Data Files") or
software and any associated documentation (the "Software") to deal in the
Data Files or Software without restriction, including without limitation
the rights to use, copy, modify, merge, publish, distribute, and/or sell
copies of the Data Files or Software, and to permit persons to whom the
Data Files or Software are furnished to do so, provided that either (a)
this copyright and permission notice appear with all copies of the Data
Files or Software, or (b) this copyright and permission notice appear in
associated Documentation.

THE DATA FILES AND SOFTWARE ARE PROVIDED "AS IS", WITHOUT WARRANTY OF ANY
KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT OF
THIRD PARTY RIGHTS.

IN NO EVENT SHALL THE COPYRIGHT HOLDER OR HOLDERS INCLUDED IN THIS NOTICE
BE LIABLE FOR ANY CLAIM, OR ANY SPECIAL INDIRECT OR CONSEQUENTIAL DAMAGES,
OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS,
WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION,
ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THE DATA
FILES OR SOFTWARE.

Except as contained in this notice, the name of a copyright holder shall
not be used in advertising or otherwise to promote the sale, use or other
dealings in these Data Files or Software without prior written
authorization of the copyright holder.

SPDX-License-Identifier: Unicode-3.0
```
