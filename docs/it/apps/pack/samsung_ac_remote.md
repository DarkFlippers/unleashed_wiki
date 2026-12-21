---
title: "Samsung (Full)"
description: "Telecomando IR per condizionatori con protocollo Samsung."
pack: extra
category: "Infrared"
appid: "samsung_ac_remote"
lastUpdated: false
original: ["https://github.com/dappermint/samsung-ac-remote-flipper-app", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/samsung_ac_remote"]
---
# Samsung (Full)

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/samsung_ac_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Infrarossi / ACs</span>
</div>

Telecomando IR per condizionatori con protocollo Samsung.

![Screenshot di Samsung (Full) su Flipper Zero](/pack/screens/samsung_ac_remote.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Infrarossi |
| **Sottocartella** | `ACs` |
| **Percorso SD** | `/ext/apps/Infrared/ACs/samsung_ac_remote.fap` |
| **Autore** | xMasterX |
| **Versione** | `1.0` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/samsung_ac_remote) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/dappermint/samsung-ac-remote-flipper-app" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Infrared → ACs → Samsung (Full)` e punta il LED IR di Flipper verso un condizionatore Samsung.
- Usa D-pad e `OK` per controllare `Power` (on/off), `Mode` (`cool`/`heat`/`dry`/`fan`/`auto`), `Temp +/-` (`16`–`30 °C`, bloccata in modalità ventilazione), `Fan` (`auto`/`low`/`med`/`high`) e `Swing` verticale.
- Ogni pressione invia il frame Samsung A/C stateful completo; lo stato viene salvato automaticamente in `/ext/apps_data/samsung_ac_remote/state.txt`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/dappermint/samsung-ac-remote-flipper-app)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/samsung_ac_remote)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/samsung_ac_remote)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
