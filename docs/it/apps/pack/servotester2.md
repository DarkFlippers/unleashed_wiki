---
title: "Servo Tester 2"
description: "Utilizza il pin A7 per l'uscita PWM del servomotore."
pack: extra
category: "GPIO"
appid: "servotester2"
lastUpdated: false
original: ["https://github.com/mhasbini/ServoTesterApp/tree/master", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ServoTesterApp"]
---
# Servo Tester 2

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/servotester2.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Utilizza il pin A7 per l'uscita PWM del servomotore.

![Screenshot di Servo Tester 2 su Flipper Zero](/pack/screens/servotester2.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Testers` |
| **Percorso SD** | `/ext/apps/GPIO/Testers/servotester2.fap` |
| **Autore** | @mhasbini |
| **Versione** | `1.0` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/mhasbini/ServoTesterApp/tree/master" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega il pin segnale PWM del servo al pin `A7` di Flipper e collega l'alimentazione del servo con un `GND` comune a Flipper.
- Apri `Apps → GPIO → Testers → Servo Tester 2` e premi `Up`/`Down` per cambiare tra le modalità `Manual`, `Center` e `Sweep`.
- In modalità `Manual` (0°–180°), premi `Left` per aumentare l'angolo di 10° e `Right` per diminuirlo di 10°.
- `Center` porta il servo a 90°; `Sweep` alterna tra 0° e 180° ogni 1 secondo.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/mhasbini/ServoTesterApp/tree/master)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ServoTesterApp)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
