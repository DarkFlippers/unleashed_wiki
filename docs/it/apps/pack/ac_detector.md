---
title: "AC Detector"
description: "Identifica il protocollo IR utilizzato dal telecomando di un condizionatore."
pack: extra
category: "Infrared"
appid: "ac_detector"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper_ac", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ac_detector"]
---
# AC Detector

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ac_detector.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Infrarossi / ACs</span>
</div>

Identifica il protocollo IR utilizzato dal telecomando di un condizionatore.

![Screenshot di AC Detector su Flipper Zero](/pack/screens/ac_detector.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Infrarossi |
| **Sottocartella** | `ACs` |
| **Percorso SD** | `/ext/apps/Infrared/ACs/ac_detector.fap` |
| **Autore** | xMasterX |
| **Versione** | `1.1` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/xMasterX/flipper_ac" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Infrared → ACs → AC Detector` per identificare quale telecomando AC corrisponde al tuo condizionatore.
- Punta il telecomando originale verso il ricevitore IR di Flipper e premi `Power` per catturare e decodificare il segnale.
- Il rilevatore indica il protocollo IR reale, i marchi comuni che lo usano e il telecomando da aprire in `Apps → Infrared → ACs`.
- Esegui sempre il rilevamento invece di scegliere in base al marchio: le unità OEM condividono spesso gli stessi protocolli tra brand diversi (es. Mitsubishi Electric vs Heavy Industries, oppure telecomandi Sharp/Gree che usano Kelvinator).

## Note del pacchetto

Identifica quale protocollo AC utilizza un telecomando.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/xMasterX/flipper_ac)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ac_detector)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
