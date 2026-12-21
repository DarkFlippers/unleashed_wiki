---
title: "DTMF Dolphin"
description: "Marcador DTMF (Dual-Tone Multi-Frequency), Bluebox y Redbox."
pack: base
category: "Tools"
appid: "dtmf_dolphin"
lastUpdated: false
original: ["https://github.com/litui/dtmf_dolphin", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dtmf_dolphin"]
---
# DTMF Dolphin

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dtmf_dolphin.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">Herramientas</span>
</div>

Marcador DTMF (Dual-Tone Multi-Frequency), Bluebox y Redbox.

![Captura de pantalla de DTMF Dolphin en Flipper Zero](/pack/screens/dtmf_dolphin.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | Herramientas |
| **Ruta en SD** | `/ext/apps/Tools/dtmf_dolphin.fap` |
| **Autor** | @litui & @xMasterX |
| **Versión** | `1.4` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/dtmf_dolphin) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/litui/dtmf_dolphin" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Tools → DTMF Dolphin` y elige `Dialer`, `Bluebox`, `Redbox (US)`/`(UK)`/`(CA)` o `Misc`.
- Usa la cruceta y `OK` para reproducir secuencias de tonos por el altavoz del Flipper o GPIO `A6` (pin 3).
- Nota de hardware: el tono de `2600 Hz` sale ~`33 Hz` agudo por límites de frecuencia de muestreo, y el zumbador PWM del Flipper degrada la pureza sinusoidal, por lo que decodificadores DTMF estrictos pueden no reconocer el audio del altavoz.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/litui/dtmf_dolphin)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dtmf_dolphin)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/dtmf_dolphin)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
