---
title: "DAP Link"
description: "Omogućuje korištenje Flippera kao debug sonde za ARM uređaje, implementira CMSIS-DAP protokol."
pack: base
category: "GPIO"
appid: "dap_link"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dap_link"]
---
# DAP Link

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dap_link.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Omogućuje korištenje Flippera kao debug sonde za ARM uređaje, implementira CMSIS-DAP protokol.

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | GPIO |
| **Podmapa** | `Programmers` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Programmers/dap_link.fap` |
| **Verzija** | `1.4` |
| **Službeni katalog** | [Službeni (OFW)](https://lab.flipper.net/apps/dap_link) |

## Kako koristiti

- Otvorite `Apps → GPIO → Programmers → DAP Link` i pregledajte `Help and Pinout` za spajanje ARM uređaja putem SWD/JTAG i opcijskog UART-a.
- Konfigurirajte `SWC SWD Pins`, `UART Pins` ili `Swap TX RX` u skladu s vezama vaše ploče.
- Spojite Flipper na računalo putem USB-a kako biste ga koristili kao CMSIS-DAP v1/v2 debug sondu i USB-UART most.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dap_link)
- [Flipper Lab katalog](https://lab.flipper.net/apps/dap_link)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
