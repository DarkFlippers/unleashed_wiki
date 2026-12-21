---
title: "CFS Tag Writer+"
description: "Legge, scrive e clona i tag NFC delle bobine di filamento CFS."
pack: extra
category: "NFC"
appid: "cfs_tag_writer_plus"
lastUpdated: false
original: ["https://github.com/BaniMun/cfs-tag-writer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cfs_tag_writer_plus"]
---
# CFS Tag Writer+

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/cfs_tag_writer_plus.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Legge, scrive e clona i tag NFC delle bobine di filamento CFS.

![Screenshot di CFS Tag Writer+ su Flipper Zero](/pack/screens/cfs_tag_writer_plus.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | NFC |
| **Percorso SD** | `/ext/apps/NFC/cfs_tag_writer_plus.fap` |
| **Autore** | BaniMun |
| **Versione** | `1.5` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/cfs_tag_writer_plus) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/BaniMun/cfs-tag-writer" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → NFC → CFS Tag Writer+` e appoggia una bobina Creality CFS — o un qualsiasi tag generico scrivibile `MIFARE Classic 1K` — sul retro di Flipper.
- Usa `Reading tags` per ispezionare marca, materiale, colore, peso, lunghezza, seriale, UID e il payload `Raw / Details` ASCII+hex da 48 byte.
- Usa `Writing tags` (`brand → material → color → weight`, con 240 tonalità di colore), `Clone & Edit`, `Dual tag (x2)` (con richiesta di scambio per entrambi i tag della bobina) o `Erasing`.
- Gestisci i tag `.nfc` standard e i modelli salvati in `Saved Tags` e `Template` sotto `/ext/apps_data/cfs_tag_writer_plus`.

## Note del pacchetto

Legge, scrive, clona e cancella tag NFC di bobine di filamento CFS: selettore marca/materiale/colore/peso, libreria tag salvati e template riutilizzabili.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/BaniMun/cfs-tag-writer)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cfs_tag_writer_plus)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/cfs_tag_writer_plus)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
