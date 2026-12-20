---
title: "Filter Scout"
description: "Emula una chiave da un dump .nfc e mostra quali filtri anti-clone esegue il lettore e quali tag li superano. Supporta lettori Vizit (Ultralight EV1) e Iron Logic (MIFARE Classic). Test tag esegue i filtri di un lettore Vizit o Iron Logic su un tag."
pack: base
category: "NFC"
appid: "filter_scout"
lastUpdated: false
original: ["https://github.com/DarkFlippers/filter-scout", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/filter-scout"]
---
# Filter Scout

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/filter_scout.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Emula una chiave da un dump .nfc e mostra quali filtri anti-clone esegue il lettore e quali tag li superano. Supporta lettori Vizit (Ultralight EV1) e Iron Logic (MIFARE Classic). Test tag esegue i filtri di un lettore Vizit o Iron Logic su un tag.

![Screenshot di Filter Scout su Flipper Zero](/pack/screens/filter_scout.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | NFC |
| **Sottocartella** | `Access` |
| **Percorso SD** | `/ext/apps/NFC/Access/filter_scout.fap` |
| **Autore** | mishamyte |
| **Versione** | `1.7` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Apri `Apps → NFC → Access → Filter Scout` e scegli `Scan reader` (chiave inclusa) o `Advanced scan` (un tuo dump `.nfc` da `/ext/nfc`).
- Avvicina Flipper a un lettore Vizit (Ultralight EV1) o Iron Logic (MIFARE Classic) per vedere quali filtri anti-clonazione vengono eseguiti.
- Premi `OK` per i dettagli dei controlli o `Right` per i tag vergini compatibili; usa `Test tag` per provare i filtri di un lettore su un tag fisico.

## Note del pacchetto

Emula una chiave da un dump .nfc e mostra quali filtri anti-clone applica un lettore Vizit o Iron Logic e quali tag li superano. Test tag esegue i filtri di un lettore Vizit o Iron Logic su un tag.

## Come ottenerla

Preinstallata nella build predefinita di Unleashed e nella build e. Per installarla separatamente, scarica il pacchetto Base dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/DarkFlippers/filter-scout)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/filter-scout)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
