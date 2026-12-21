---
title: "EM4100 Key generator"
description: "Genera elenchi di chiavi EM4100 da un file chiave RFID selezionato per l'app RFID Fuzzer."
pack: extra
category: "RFID"
appid: "key_generator"
lastUpdated: false
original: ["https://github.com/Milk-Cool/fz-em4100-generator", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/fz-em4100-generator"]
---
# EM4100 Key generator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/key_generator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Genera elenchi di chiavi EM4100 da un file chiave RFID selezionato per l'app RFID Fuzzer.

![Screenshot di EM4100 Key generator su Flipper Zero](/pack/screens/key_generator.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | RFID |
| **Percorso SD** | `/ext/apps/RFID/key_generator.fap` |
| **Autore** | @Milk-Cool |
| **Versione** | `1.1` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/key_generator) |

## Come usarla

- Apri `Apps → RFID → EM4100 Key generator` e seleziona un file chiave EM4100 `.rfid` esistente da `/ext/lfrfid`.
- Genera la lista di chiavi derivate, salvata in `/ext/rfidfuzzer/generated.txt` per l'uso con l'app RFID Fuzzer.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/Milk-Cool/fz-em4100-generator)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/fz-em4100-generator)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/key_generator)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
