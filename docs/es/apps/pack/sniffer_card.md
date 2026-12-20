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

- Abre `Apps → NFC → Sniffer Card`, elige `Set Sniffer UID` y copia un UID objetivo de 4 o 7 bytes (desde etiqueta, volcado `.nfc` o entrada manual) a una tarjeta Super Sniffer compatible.
- Acerca la tarjeta sniffer al lector objetivo al menos dos veces por sector para capturar trazas de autenticación MIFARE Classic.
- Selecciona `Read Sniffer Card` para guardar los nonces en `/ext/nfc/.mfkey32.log` y recuperar claves con la aplicación MFKey.

## Notas del paquete

Lee las autenticaciones MIFARE Classic capturadas de un lector por una tarjeta Super Sniffer, las entrega a MFKey como nonces y permite configurar el UID de la tarjeta.

## Cómo conseguirla

Preinstalada en la compilación estándar de Unleashed y en la compilación e. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/DarkFlippers/super-sniffer-card)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/super-sniffer-card)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
