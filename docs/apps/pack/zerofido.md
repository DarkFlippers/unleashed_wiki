---
title: "ZeroFIDO"
description: "FIDO2 / WebAuthn security key implementation for passwordless and two-factor authentication over USB."
pack: extra
category: "Tools"
appid: "zerofido"
lastUpdated: false
original: ["https://github.com/MinorGlitch/zerofido", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/zerofido"]
---
# ZeroFIDO

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/zerofido.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Tools</span>
</div>

FIDO2 / WebAuthn security key implementation for passwordless and two-factor authentication over USB.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Tools |
| **SD path** | `/ext/apps/Tools/zerofido.fap` |
| **Author** | Alex Stoyanov |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/zerofido) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/MinorGlitch/zerofido" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Connect the Flipper Zero via USB (or tap over NFC where supported) and open `Apps → Tools → ZeroFIDO`.
- Register or sign in on FIDO2/WebAuthn or legacy U2F sites and approve user-presence prompts directly on the Flipper screen.
- Manage `ClientPIN`, saved discoverable passkeys (view details or delete), settings, and device reset inside the app.
- Warning: ZeroFIDO is experimental—always keep backup sign-in methods for your accounts.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/MinorGlitch/zerofido)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/zerofido)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/zerofido)
- [← All Pack Apps](/apps/pack/)
