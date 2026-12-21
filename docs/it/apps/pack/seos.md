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

![Screenshot di Seos Compatible su Flipper Zero](/pack/screens/seos.png)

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

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/bettse/seos_compatible" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → NFC → Access → Seos Compatible` e scegli `Read NFC`, `Start BLE Reader`, `Saved` o `Saved (Seader)`.
- Esegui `NFC Emulate`, `BLE Emulate Central`, `BLE Emulate Peripheral`, `Write` o `Inspect` su una credenziale caricata.
- Usa chiavi tutti zeri (`00`) e ADF OID `030107090000000000` di default; posiziona `keys.txt` in `/ext/apps_data/seos/` per caricare automaticamente chiavi personalizzate.
- Aggiungi altri set `*_keys.txt` in `/ext/apps_data/seos/` e selezionali con Key Switcher; i file `.txt` di Seader vengono caricati da `/ext/apps_data/seader`.
- Per hardware esterno collega `UART` (`TX` pin 13 / `RX` pin 14) o `LPUART` (`C0` / `C1`) con `5V` GPIO (`pin 1`).

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/bettse/seos_compatible)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/seos)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
