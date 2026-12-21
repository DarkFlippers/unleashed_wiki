---
title: "Pot Tester"
description: "Comprueba potenciómetros pasivos y analiza su respuesta eléctrica."
pack: extra
category: "GPIO"
appid: "gbhobbytech_pot_tester"
lastUpdated: false
original: ["https://github.com/gbhobbytech/flipper-pot-tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_pot_tester"]
---
# Pot Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gbhobbytech_pot_tester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Comprueba potenciómetros pasivos y analiza su respuesta eléctrica.

![Captura de pantalla de Pot Tester en Flipper Zero](/pack/screens/gbhobbytech_pot_tester.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Testers` |
| **Ruta en SD** | `/ext/apps/GPIO/Testers/gbhobbytech_pot_tester.fap` |
| **Autor** | Enlighten Tech |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/gbhobbytech/flipper-pot-tester" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un potenciómetro aislado y sin alimentación al pin `6` (`PB2`, extremo/VCC), pin `7` (`PC3`, cursor) y pin `8` (`GND`, extremo/GND); nunca apliques tensión externa ni conectes módulos alimentados o digitales.
- Abre `Apps → GPIO → Testers → Pot Tester` y pulsa dos veces `OK` en el menú principal para ver la guía de cableado (`Left`/`Right` navegan la ayuda).
- Elige `Live Test` (captura topes, posición/ADC en vivo; mantén `OK` para recalibrar), `Sweep Analysis` (3 barridos suaves de 3–5 s para detectar zonas sospechosas) o `Identify Pot` (topes + punto medio para resistencia/curva).
- Para `Calibration`, retira el potenciómetro, conecta una resistencia de `4.7`, `10`, `22` o `47 kΩ` entre los pines `6`+`7` (unidos) y el pin `8`, y captura; se guarda en `/ext/apps_data/gbhobbytech_pot_tester/calibration.bin`.

## Notas del paquete

Comprobador de potenciómetros pasivos (pull-up PB2 + ADC PC3): dial de posición en vivo, análisis en 3 pasadas, identificación de resistencia/curva y calibración de resistencia de referencia.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/gbhobbytech/flipper-pot-tester)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_pot_tester)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
