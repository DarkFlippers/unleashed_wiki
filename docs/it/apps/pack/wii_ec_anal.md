---
title: "Wii EC Analyser"
description: "Applicazione per testare i controller di estensione Wii."
pack: extra
category: "GPIO"
appid: "wii_ec_anal"
lastUpdated: false
original: ["https://github.com/csBlueChip/FlipperZero_WiiEC", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wii_ec_anal"]
---
# Wii EC Analyser

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wii_ec_anal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Applicazione per testare i controller di estensione Wii.

![Screenshot di Wii EC Analyser su Flipper Zero](/pack/screens/wii_ec_anal.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Testers` |
| **Percorso SD** | `/ext/apps/GPIO/Testers/wii_ec_anal.fap` |
| **Autore** | @csBlueChip |
| **Versione** | `1.0` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/csBlueChip/FlipperZero_WiiEC" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un Wii Extension Controller (tramite WiiChuck/Nunchucky) alla I2C di Flipper: `+3V3`→`pin 9`, `SCL`→`C0` (`pin 16`), `SDA`→`C1` (`pin 15`), `GND`→`pin 18`.
- Attenzione: gli adattatori WiiChuck/Nunchucky non sono polarizzati — verifica l'orientamento dei pin prima di collegare per evitare inversioni di tensione.
- Apri `Apps → GPIO → Testers → Wii EC Analyser` (la schermata iniziale scompare premendo un tasto o dopo 3.5 s) per testare e calibrare Nunchuck e Classic Controller ufficiali.
- Funzionano solo i controller che supportano l'inizializzazione con bypass della cifratura; nella schermata di attesa premi `Left` per lo splash screen o `Back` per uscire.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/csBlueChip/FlipperZero_WiiEC)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wii_ec_anal)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
