---
title: "ServoTester"
description: "Utilizza il pin A7 per l'uscita PWM del servomotore. Dispone delle modalità Manuale, Centro e Auto."
pack: extra
category: "GPIO"
appid: "servotester"
lastUpdated: false
original: ["https://github.com/spin7ion/flipper-servotester", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/servotester"]
---
# ServoTester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/servotester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Utilizza il pin A7 per l'uscita PWM del servomotore. Dispone delle modalità Manuale, Centro e Auto.

![Screenshot di ServoTester su Flipper Zero](/pack/screens/servotester.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Testers` |
| **Percorso SD** | `/ext/apps/GPIO/Testers/servotester.fap` |
| **Autore** | Alexander Semion |
| **Versione** | `1.2` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/servotester) |

## Come usarla

- Collega il filo del segnale PWM del servo al pin `A7` di Flipper (e 5V sul pin 1 / GND se alimenti da Flipper un servo a basso assorbimento).
- Apri `Apps → GPIO → Testers → ServoTester` e scorri tra le modalità `Manual`, `Center` e `Auto` per testare il servo.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/spin7ion/flipper-servotester)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/servotester)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/servotester)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
