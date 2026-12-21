---
title: "QR Code"
description: "Genera e visualizza codici QR sullo schermo di Flipper Zero a partire da file di testo salvati sulla scheda SD."
pack: extra
category: "Tools"
appid: "qrcode"
lastUpdated: false
original: ["https://github.com/bmatcuk/flipperzero-qrcode", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-qrcode"]
---
# QR Code

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/qrcode.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Strumenti</span>
</div>

Genera e visualizza codici QR sullo schermo di Flipper Zero a partire da file di testo salvati sulla scheda SD.

![Screenshot di QR Code su Flipper Zero](/pack/screens/qrcode.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Strumenti |
| **Percorso SD** | `/ext/apps/Tools/qrcode.fap` |
| **Autore** | Bob Matcuk |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/qrcode) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/bmatcuk/flipperzero-qrcode" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Crea file di testo `.qrcode` in `/ext/qrcodes` con `Filetype: QRCode`, `Version: 0` (più veloce) e `Message: <text>`.
- Per testo su più righe o codifica manuale usa `Version: 1` con più righe `Message:` e opzionalmente `QRMode` (`N` numerico, ecc.), `QRVersion` e `QRECC` in quest'ordine (scelti automaticamente se omessi).
- Apri `Apps → Tools → QR Code` e seleziona un file `.qrcode` per mostrarlo sullo schermo.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/bmatcuk/flipperzero-qrcode)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-qrcode)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/qrcode)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
