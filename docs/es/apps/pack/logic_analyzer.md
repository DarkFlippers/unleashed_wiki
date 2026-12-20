---
title: "Logic Analyzer"
description: "Usa el Flipper como analizador lógico Openbench Logic Sniffer (ols) en PulseView."
pack: extra
category: "GPIO"
appid: "logic_analyzer"
lastUpdated: false
original: ["https://github.com/g3gg0/flipper-logic_analyzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer"]
---
# Logic Analyzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/logic_analyzer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Usa el Flipper como analizador lógico Openbench Logic Sniffer (ols) en PulseView.

![Captura de pantalla de Logic Analyzer en Flipper Zero](/pack/screens/logic_analyzer.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Testers` |
| **Ruta en SD** | `/ext/apps/GPIO/Testers/logic_analyzer.fap` |
| **Autor** | @g3gg0 |
| **Versión** | `1.0` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/logic_analyzer) |

## Cómo usarla

- Conecta hasta 8 canales digitales (`C0` como canal 0, `C1` como canal 1, hasta `A7` como canal 7) y conecta el Flipper al ordenador por USB.
- Abre `Apps → GPIO → Testers → Logic Analyzer` y añade un dispositivo `Openbench Logic Sniffer (ols)` en PulseView en el segundo puerto serie del Flipper.
- Arma una captura única (hasta 16.384 muestras) en PulseView; vuelve a abrir la ventana de captura entre ejecuciones si hace falta.

## Notas del paquete

Cómo usar.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/g3gg0/flipper-logic_analyzer)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/logic_analyzer)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
