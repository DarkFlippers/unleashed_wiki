---
title: "SSD1306 Test"
description: "Strumento diagnostico per display OLED I2C SSD1306 (128x64, varianti con barra gialla e monocromatiche)."
pack: extra
category: "GPIO"
appid: "ssd1306_test"
lastUpdated: false
original: ["https://github.com/martinbogo/ssd1306_test", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssd1306_test"]
---
# SSD1306 Test

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ssd1306_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Displays</span>
</div>

Strumento diagnostico per display OLED I2C SSD1306 (128x64, varianti con barra gialla e monocromatiche).

![Screenshot di SSD1306 Test su Flipper Zero](/pack/screens/ssd1306_test.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Displays` |
| **Percorso SD** | `/ext/apps/GPIO/Displays/ssd1306_test.fap` |
| **Autore** | martin bogomolni |
| **Versione** | `1.1` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/ssd1306_test) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/martinbogo/ssd1306_test" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega l'OLED SSD1306: `VCC` → `3.3V` (`pin 9`), `GND` → `pin 18`, `SCL` → `C0` (`pin 16`), `SDA` → `C1` (`pin 15`) (mantieni linee I2C compatibili 3.3V).
- Apri `Apps → GPIO → Displays → SSD1306 Test` per rilevare automaticamente l'indirizzo I2C ed eseguire diagnostica o Clock + Status Board dal vivo.
- Verifica pixel e layout con i pattern (bianco/nero, scacchiera, linee, bordo, zona colore, riempimento pagina, gradiente, forme/testo) e scorrimento hardware a 8 velocità.
- Regola contrasto (`0`–`255`), comandi di inversione/ribaltamento/alimentazione o alterna modalità mono e barra gialla; lo stato viene salvato in `/ext/apps_data/ssd1306_test`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/martinbogo/ssd1306_test)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssd1306_test)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/ssd1306_test)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
