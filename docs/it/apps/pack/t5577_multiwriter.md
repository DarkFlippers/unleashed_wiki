---
title: "T5577 MultiWriter"
description: "Scrive fino a tre chiavi EM4100 su un singolo tag T5577, le rilegge per verifica e blocca il tag."
pack: extra
category: "RFID"
appid: "t5577_multiwriter"
lastUpdated: false
original: ["https://github.com/Leptopt1los/t5577_multiwriter", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/t5577_multiwriter"]
---
# T5577 MultiWriter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/t5577_multiwriter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Scrive fino a tre chiavi EM4100 su un singolo tag T5577, le rilegge per verifica e blocca il tag.

![Screenshot di T5577 MultiWriter su Flipper Zero](/pack/screens/t5577_multiwriter.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | RFID |
| **Percorso SD** | `/ext/apps/RFID/t5577_multiwriter.fap` |
| **Autore** | @Leptopt1los & (improved by @mishamyte) |
| **Versione** | `0.3` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/t5577_multiwriter) |

## Come usarla

- Apri `Apps → RFID → T5577 MultiWriter` e usa `Write first key`, `Write second key` e `Write third key` per scrivere fino a tre chiavi EM4100 `.rfid` su un singolo T5577.
- Esegui `Check tag` per verificare i blocchi scritti e `Test tag` per contare 50 frame e confermare che tutte le chiavi programmate vengano trasmesse.
- Gestisci la protezione con password tramite `Password`, `Lock tag` e `Unlock tag` (nota: i lettori che richiedono frame consecutivi identici rifiuteranno i tag multi-chiave).

## Note del pacchetto

Scritture verificate, controllo tag, test lettore e password a cura di mishamyte.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/Leptopt1los/t5577_multiwriter)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/t5577_multiwriter)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/t5577_multiwriter)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
