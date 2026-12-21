---
title: "Sniffer Card"
description: "Lee las trazas de autenticación MIFARE Classic capturadas de un lector por una tarjeta Super Sniffer y las guarda como nonces MFKey32 para que la aplicación MFKey recupere las claves."
pack: base
category: "NFC"
appid: "sniffer_card"
lastUpdated: false
original: ["https://github.com/DarkFlippers/super-sniffer-card", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/super-sniffer-card"]
---
# Sniffer Card

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sniffer_card.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Lee las trazas de autenticación MIFARE Classic capturadas de un lector por una tarjeta Super Sniffer y las guarda como nonces MFKey32 para que la aplicación MFKey recupere las claves.

![Captura de pantalla de Sniffer Card en Flipper Zero](/pack/screens/sniffer_card.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | NFC |
| **Ruta en SD** | `/ext/apps/NFC/sniffer_card.fap` |
| **Autor** | mishamyte |
| **Versión** | `0.2` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/DarkFlippers/super-sniffer-card" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → NFC → Sniffer Card` y elige `Set Sniffer UID` para cargar un UID objetivo desde una etiqueta, un volcado `.nfc` guardado o entrada manual.
- Apoya una tarjeta Super Sniffer de 4 o 7 bytes acorde contra el Flipper para escribir y verificar el UID (cada tarjeta solo acepta su longitud física de UID).
- Acerca la tarjeta sniffer al lector MIFARE Classic objetivo al menos dos veces por sector para capturar nonces de autenticación.
- Ejecuta `Read Sniffer Card` para inspeccionar sectores capturados, tipos de clave y nonces, y guárdalos en `/ext/nfc/.mfkey32.log` para MFKey.

## Notas del paquete

Lee las autenticaciones MIFARE Classic capturadas de un lector por una tarjeta Super Sniffer, las entrega a MFKey como nonces y permite configurar el UID de la tarjeta.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/DarkFlippers/super-sniffer-card)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/super-sniffer-card)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
