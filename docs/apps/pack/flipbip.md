---
title: "FlipBIP Crypto Wallet"
description: "Crypto wallet for Flipper."
pack: extra
category: "Tools"
appid: "flipbip"
lastUpdated: false
original: ["https://github.com/xtruan/FlipBIP", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipBIP"]
---
# FlipBIP Crypto Wallet

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipbip.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Tools / Crypto</span>
</div>

Crypto wallet for Flipper.

![FlipBIP Crypto Wallet screenshot on Flipper Zero](/pack/screens/flipbip.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Tools |
| **Subfolder** | `Crypto` |
| **SD path** | `/ext/apps/Tools/Crypto/flipbip.fap` |
| **Author** | Struan Clark (xtruan) |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/flipbip) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/xtruan/FlipBIP" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Tools → Crypto → FlipBIP Crypto Wallet` to generate `12`-, `18`-, or `24`-word BIP39 mnemonics (configured in settings) using the Flipper hardware RNG.
- Derives offline HD wallets for BTC (`m/44'/0'/0'/0` and SegWit BIP84 `m/84'/0'/0'/0` `bc1q...`), ETH (`m/44'/60'/0'/0`), DOGE (`m/44'/3'/0'/0`), and transparent ZEC (`m/44'/133'/0'/0`).
- Also derives Ledger-compatible XMR (`m/44'/128'/0'/0`), showing the 25-word seed, primary address, subaddresses 1–5, and private spend/view keys.
- Manage saved wallet entries under `/ext/apps_data/flipbip`.
- Runs close to the Flipper RAM limit: if launch fails with `furi_check failed`, simply try launching the app again.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/xtruan/FlipBIP)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipBIP)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/flipbip)
- [← All Pack Apps](/apps/pack/)
