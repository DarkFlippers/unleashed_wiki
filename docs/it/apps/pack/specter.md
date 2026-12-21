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

![Screenshot di Specter su Flipper Zero](/pack/screens/specter.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | NFC |
| **Percorso SD** | `/ext/apps/NFC/specter.fap` |
| **Autore** | at0m-b0mb |
| **Versione** | `3.1.1` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/specter) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/at0m-b0mb/Specter-FlipperZero" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → NFC → Specter` per rilevare passivamente campi NFC attivi a 13.56 MHz senza trasmettere.
- Scegli `Sweep` per localizzare un lettore, `Fingerprint` per classificarne il comportamento, `Site Survey` per un controllo ambientale o `Watch Mode` per monitoraggio non presidiato.
- Regola `Sensitivity`, `Survey time`, `Meter scale` e avvisi (`Sound`, `Vibrate`, `LED`, `Stealth`) in base all'ambiente.
- Attiva `Save findings` per registrare i rilevamenti in `/ext/apps_data/specter/logbook.csv` e `logbook.txt`, oppure svuotali con `Clear logbook...`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/at0m-b0mb/Specter-FlipperZero)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/specter)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/specter)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
