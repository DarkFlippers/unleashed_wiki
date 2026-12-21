---
title: "NFC Canary"
description: "Rilevatore passivo di skimming NFC: attiva un allarme quando un lettore interroga il dispositivo."
pack: extra
category: "NFC"
appid: "nfc_canary"
lastUpdated: false
original: ["https://github.com/antitree/nfc_canary", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_canary"]
---
# NFC Canary

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_canary.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Rilevatore passivo di skimming NFC: attiva un allarme quando un lettore interroga il dispositivo.

![Screenshot di NFC Canary su Flipper Zero](/pack/screens/nfc_canary.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | NFC |
| **Percorso SD** | `/ext/apps/NFC/nfc_canary.fap` |
| **Autore** | antitree |
| **Versione** | `0.2` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/antitree/nfc_canary" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → NFC → NFC Canary` per rilevare passivamente lettori NFC attivi a 13.56 MHz (non trasmette mai; carte e tag passivi non lo attivano).
- All'avvio premi `OK` → `OK` per provare l'avviso sonoro, poi premi `Back` per armarlo e tieni Flipper in tasca o nello zaino.
- Verifica il rilevamento appoggiando uno smartphone sbloccato con NFC attivo al retro di Flipper.
- Gli eventi rilevati vengono registrati automaticamente in `/ext/apps_data/nfc_canary/events.csv`.

## Note del pacchetto

Rilevatore passivo di skimming NFC: attiva un allarme quando un lettore interroga il dispositivo.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/antitree/nfc_canary)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_canary)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
