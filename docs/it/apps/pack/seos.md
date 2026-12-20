---
title: "Seos Compatible"
description: "Lettore/emulatore compatibile con Seos."
pack: extra
category: "NFC"
appid: "seos"
lastUpdated: false
original: ["https://github.com/bettse/seos_compatible", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos"]
---
# Seos Compatible

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/seos.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Lettore/emulatore compatibile con Seos.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | NFC |
| **Sottocartella** | `Access` |
| **Percorso SD** | `/ext/apps/NFC/Access/seos.fap` |
| **Autore** | bettse |
| **Versione** | `1.4` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/seos) |

## Come usarla

- Apri `Apps → NFC → Access → Seos Compatible` e scegli `Read NFC`, `Start BLE Reader`, `Saved` o `Saved (Seader)`.
- Esegui `NFC Emulate`, `BLE Emulate Central`, `BLE Emulate Peripheral`, `Write` o `Inspect` su una credenziale caricata.
- Per hardware esterno, collega `UART (TX 13 / RX 14)` o `LPUART (C0 / C1)` con `5V GPIO (pin 1)`; i file `.txt` Seader si caricano da `/ext/apps_data/seader`.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/bettse/seos_compatible)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/seos)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
