---
title: "FDX-B Maker"
description: "Creatore di file in formato FDX-B per microchip veterinari."
pack: extra
category: "RFID"
appid: "fdxb_maker"
lastUpdated: false
original: ["https://github.com/snowsign/fdxb-maker", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fdxb-maker"]
---
# FDX-B Maker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fdxb_maker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Creatore di file in formato FDX-B per microchip veterinari.

![Screenshot di FDX-B Maker su Flipper Zero](/pack/screens/fdxb_maker.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | RFID |
| **Percorso SD** | `/ext/apps/RFID/fdxb_maker.fap` |
| **Autore** | Skye Gibbs |
| **Versione** | `1.0` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/fdxb_maker) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/snowsign/fdxb-maker" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → RFID → FDX-B Maker` e scegli `New` o `Edit` per creare o modificare file `.rfid` FDX-B conformi ISO in `/ext/lfrfid` (pronti per la scrittura su chip `T5577` o `EM4305`).
- Imposta `Country Code` (`0`–`999` ISO 3166; `900`–`998` produttore, `999` test; `1000`–`1023` non standard) e `National Identification Code` a 12 cifre (`0`–`274877906943`).
- Configura `Animal bit`, `Retagging` (`0`–`7`), `User info` (`0`–`31`), `Visual start digit` (`0`–`7`) e `RUDI bit` (lascia `No` per FDX-B standard).
- Usa `Data block` da 3 byte per byte personalizzati, `Off`, oppure la modalità `Temp` per codificare temperature da `74°F` a `125°F`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/snowsign/fdxb-maker)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fdxb-maker)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/fdxb_maker)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
