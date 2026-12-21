---
title: "Tesla Mod"
description: "Toolkit bus CAN per Tesla: bypass del blocco regionale FSD, rimozione avvisi (nag killer), dashboard BMS e altro. Richiede modulo CAN Add-On."
pack: extra
category: "GPIO"
appid: "tesla_mod"
lastUpdated: false
original: ["https://github.com/hypery11/flipper-tesla-fsd", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod"]
---
# Tesla Mod

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tesla_mod.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Toolkit bus CAN per Tesla: bypass del blocco regionale FSD, rimozione avvisi (nag killer), dashboard BMS e altro. Richiede modulo CAN Add-On.

![Screenshot di Tesla Mod su Flipper Zero](/pack/screens/tesla_mod.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Percorso SD** | `/ext/apps/GPIO/tesla_mod.fap` |
| **Autore** | hypery11 |
| **Versione** | `2.16.1` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/hypery11/flipper-tesla-fsd" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega una scheda CAN Add-On ai GPIO di Flipper (`A4`, `A6`, `A7`, `B3`) e connettila al bus CAN del veicolo Tesla (Model 3/Y/S/X).
- Apri `Apps → GPIO → Tesla Mod` e seleziona `HW3`, `HW4 (FSD V14)` o Legacy (`HW1`/`HW2`), oppure lascia che `0x398` rilevi automaticamente l'hardware.
- Usa la dashboard BMS live, la diagnostica, il nag killer, i comandi veicolo (`Hazard Lights`, `Auto Wipers Off`) o `TLSSC Restore` (`0x331`).
- Nota: le funzioni FSD richiedono una licenza Tesla FSD attiva (gli strumenti non-FSD no) e le modifiche CAN comportano rischi di ban sul VIN; le catture vengono salvate in `/ext/apps_data/tesla_mod/captures`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/hypery11/flipper-tesla-fsd)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
