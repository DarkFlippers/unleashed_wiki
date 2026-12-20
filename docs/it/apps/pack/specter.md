---
title: "Specter"
description: "Bonifica di contro-sorveglianza: rileva passivamente campi attivi di lettori/skimmer NFC a 13,56 MHz nelle vicinanze (skimmer POS nascosti, lettori porte non autorizzati) tramite il chip NFC integrato."
pack: extra
category: "NFC"
appid: "specter"
lastUpdated: false
original: ["https://github.com/at0m-b0mb/Specter-FlipperZero", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/specter"]
---
# Specter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/specter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Bonifica di contro-sorveglianza: rileva passivamente campi attivi di lettori/skimmer NFC a 13,56 MHz nelle vicinanze (skimmer POS nascosti, lettori porte non autorizzati) tramite il chip NFC integrato.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | NFC |
| **Percorso SD** | `/ext/apps/NFC/specter.fap` |
| **Autore** | at0m-b0mb |
| **Versione** | `3.1.1` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/specter) |

## Come usarla

- Apri `Apps → NFC → Specter` ed esegui `Sweep - find it` per rilevare passivamente campi attivi a 13.56 MHz, oppure `Fingerprint - type` per classificare un lettore.
- Regola `Sensitivity`, `Survey time`, `Meter scale` e le modalità di avviso (`Sound`, `Vibrate`, `LED`, `Stealth`) per la scansione.
- Attiva `Save findings` per registrare i rilevamenti in `/ext/apps_data/specter/logbook.csv` e `logbook.txt`, oppure cancella la cronologia con `Clear logbook...`.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/at0m-b0mb/Specter-FlipperZero)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/specter)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/specter)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
