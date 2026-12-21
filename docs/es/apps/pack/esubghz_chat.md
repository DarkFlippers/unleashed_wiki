---
title: "Enhanced Sub-Ghz Chat"
description: "Envía mensajes de texto por radio Sub-GHz a otros Flippers."
pack: extra
category: "Sub-GHz"
appid: "esubghz_chat"
lastUpdated: false
original: ["https://github.com/twisted-pear/esubghz_chat", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/esubghz_chat"]
---
# Enhanced Sub-Ghz Chat

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esubghz_chat.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Envía mensajes de texto por radio Sub-GHz a otros Flippers.

![Captura de pantalla de Enhanced Sub-Ghz Chat en Flipper Zero](/pack/screens/esubghz_chat.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Sub-GHz |
| **Ruta en SD** | `/ext/apps/Sub-GHz/esubghz_chat.fap` |
| **Autor** | @twisted-pear & @xMasterX & more in ReadMe |
| **Versión** | `1.6` |
| **Catálogo oficial** | [Publicado por UFW](https://lab.flipper.net/apps/esubghz_chat) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/twisted-pear/esubghz_chat" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Sub-GHz → Enhanced Sub-Ghz Chat`, elige un modo de clave (`No encryption`, `Password`, `Hex Key`, `Generate Key` o `Read Key from NFC`) e introduce la frecuencia en `Hz`.
- Escribe un mensaje (o déjalo vacío para abrir el chat directamente); pulsa `Back` para volver a escribir y `Right` para mostrar la clave hex o compartirla por NFC con otro Flipper.
- En la vista de chat, mantén `OK` para bloquear el teclado y pulsa `Back` tres veces rápido para desbloquear (admite `5V GPIO` pin 1 para módulos RF externos).
- En modo `No encryption`, interopera con el chat Sub-GHz integrado de la CLI del Flipper (las secuencias de escape crudas de la CLI aparecerán en el chat).

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/twisted-pear/esubghz_chat)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/esubghz_chat)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/esubghz_chat)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
