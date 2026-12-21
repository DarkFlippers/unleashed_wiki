---
title: "FlipCrypt"
description: "Encrypt, decrypt, and hash text using a wide variety of classic and modern crypto tools."
pack: extra
category: "Tools"
appid: "flip_crypt"
lastUpdated: false
original: ["https://github.com/Tyl3rA/FlipCrypt", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipcrypt"]
---
# FlipCrypt

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flip_crypt.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Tools / Crypto</span>
</div>

Encrypt, decrypt, and hash text using a wide variety of classic and modern crypto tools.

![FlipCrypt screenshot on Flipper Zero](/pack/screens/flip_crypt.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Tools |
| **Subfolder** | `Crypto` |
| **SD path** | `/ext/apps/Tools/Crypto/flip_crypt.fap` |
| **Author** | @Tyl3rA |
| **Version** | `0.7` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/Tyl3rA/FlipCrypt" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Tools → Crypto → FlipCrypt` and choose `Ciphers`, `Hashes`, `Other`, `Decode Text`, or `Learn`.
- Includes 20 ciphers (AES-128, 3DES, Blowfish, Vigenère, Caesar, ROT-13, etc.), 10 hashes (SHA-1/224/256/384/512, BLAKE-2s, MurmurHash3), and Base16/32/58/64 encodings.
- On the output screen, save `.txt` results to `/ext/apps_data/flip_crypt/saved/`, emulate via NFC (`NTAG215`), or display a QR code (options depend on output length and free RAM).
- Disconnect `qFlipper` before generating QR codes to avoid out-of-memory crashes, and do not rely on outputs for security-critical encryption.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Tyl3rA/FlipCrypt)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipcrypt)
- [← All Pack Apps](/apps/pack/)
