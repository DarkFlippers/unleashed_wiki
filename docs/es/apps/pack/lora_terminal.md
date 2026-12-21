---
title: "LoRA_Terminal"
description: "Envía y recibe mensajes a través de un módulo transceptor LoRa UART externo directamente desde Flipper Zero."
pack: extra
category: "GPIO"
appid: "lora_terminal"
lastUpdated: false
original: ["https://github.com/aafksab/LORA-Term", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/LORA_term"]
---
# LoRA_Terminal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lora_terminal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UART</span>
</div>

Envía y recibe mensajes a través de un módulo transceptor LoRa UART externo directamente desde Flipper Zero.

![Captura de pantalla de LoRA_Terminal en Flipper Zero](/pack/screens/lora_terminal.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `UART` |
| **Ruta en SD** | `/ext/apps/GPIO/UART/lora_terminal.fap` |
| **Autor** | aafksab |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/aafksab/LORA-Term" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta tu módulo LoRa UART al GPIO del Flipper: `TX` (pin 13) → `RX` del módulo, `RX` (pin 14) → `TX` del módulo y `GND` (pin 8 o 18); evita alimentar módulos desde `3.3V` (pin 9) porque no admite conexión en caliente.
- Abre `Apps → GPIO → UART → LoRA_Terminal` para fijar la velocidad en baudios, leer la salida UART y enviar comandos de texto o rápidos.
- Usa el teclado de consola personalizado para introducir comandos; mantén pulsadas las teclas para acceder a símbolos adicionales.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/aafksab/LORA-Term)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/LORA_term)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
