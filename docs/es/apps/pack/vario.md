---
title: "[BME280] Vario"
description: "Variómetro para parapente y senderismo con sensor de presión BME280."
pack: extra
category: "GPIO"
appid: "vario"
lastUpdated: false
original: ["https://github.com/xumbax/flipper-vario", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario"]
---
# [BME280] Vario

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/vario.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Variómetro para parapente y senderismo con sensor de presión BME280.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Sensors` |
| **Ruta en SD** | `/ext/apps/GPIO/Sensors/vario.fap` |
| **Autor** | xumbax |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

- Conecta un sensor de presión BME280 por I2C (`C0` SCL, `C1` SDA, `3.3V`, `GND`).
- Abre `Apps → GPIO → Sensors → [BME280] Vario` para supervisar la tasa de ascenso/descenso y la altitud; los registros de sesión se guardan en `/ext/VarioLog.csv`.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/xumbax/flipper-vario)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
