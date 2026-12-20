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

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Testers` |
| **Ruta en SD** | `/ext/apps/GPIO/Testers/gbhobbytech_pot_tester.fap` |
| **Autor** | Enlighten Tech |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

- Conecta un potenciómetro pasivo a `B2` (pin 6, pull-up), `C3` (pin 7, ADC) y GND del Flipper.
- Abre `Apps → GPIO → Testers → Pot Tester` para ver el indicador de posición en directo, ejecutar un barrido de análisis en 3 pasadas e identificar resistencia y curva.
- Calibra con una resistencia de referencia; los datos de calibración se guardan en `/ext/apps_data/gbhobbytech_pot_tester/calibration.bin`.

## Notas del paquete

Comprobador de potenciómetros pasivos (pull-up PB2 + ADC PC3): dial de posición en vivo, análisis en 3 pasadas, identificación de resistencia/curva y calibración de resistencia de referencia.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/gbhobbytech/flipper-pot-tester)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_pot_tester)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
