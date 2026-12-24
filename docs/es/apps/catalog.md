---
title: Variantes de compilación y aplicaciones incluidas
order: 10
original: [https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/CHANGELOG.md, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/main, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/system]
sources: [unleashed-readme, unleashed-src]
---
# Variantes de compilación y aplicaciones incluidas

Cada instalación de Unleashed combina hasta **tres capas** de aplicaciones:

1. **Aplicaciones del sistema (integradas)** — forman parte del propio firmware y se instalan en **todas** las compilaciones.
2. **Pack Base (82 aplicaciones)** — herramientas, sensores y juegos seleccionados de la comunidad, preinstalados en la compilación **estándar** y en la <span class="ul-build-tag ul-build-e">e</span>.
3. **Pack Extra (314 aplicaciones)** — la colección completa de la comunidad, preinstalada solo en la compilación <span class="ul-build-tag ul-build-e">e</span>.

## Variantes de compilación {#build-variants}

Los archivos de lanzamiento se llaman `flipper-z-f7-update-(version)(e / c).tgz`. La letra final indica qué packs vienen preinstalados:

| Compilación | Sufijo | Sistema | Pack Base (82) | Pack Extra (314) | Para quién |
|---|:---:|:---:|:---:|:---:|---|
| **Estándar** | *(ninguno)* | Sí | Sí | No | Uso diario con las apps esenciales |
| <span class="ul-build-tag ul-build-e">e</span> **Extra** | `e` | Sí | Sí | Sí | Todo preinstalado (396 apps de packs) |
| <span class="ul-build-tag ul-build-c">c</span> **Clean** | `c` | Sí | No | No | Instalación mínima si eliges tus propios `.fap` |

La forma más sencilla de instalar o cambiar de variante es el [Web Installer](/es/mobile/web-tools) (véase [Instalar Unleashed](/es/start/install)).

::: tip Las aplicaciones integradas están protegidas
Las aplicaciones del sistema **no** forman parte de los packs Base o Extra. Las actualizaciones del firmware las escriben aparte en la SD, por lo que instalar un pack nunca sobrescribe una app integrada.
:::

## Packs Base y Extra {#base-and-extra-packs}

Ambos packs se mantienen en [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/tree/dev) y puedes explorarlos aquí mismo con capturas, cableados y guías de uso:

- **[Explorar las 396 apps de los packs](/es/apps/pack/)** — filtra por pack, categoría o palabra clave
- **[Pack Base (82 apps)](/es/apps/pack/?pack=base)** — incluido en las compilaciones **estándar** y <span class="ul-build-tag ul-build-e">e</span>
- **[Pack Extra (314 apps)](/es/apps/pack/?pack=extra)** — incluido en la compilación <span class="ul-build-tag ul-build-e">e</span>

### Instalar o actualizar un pack manualmente

Para añadir un pack a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span> (o actualizar apps entre lanzamientos del firmware):

1. Descarga el `.zip` de Base o Extra desde los [lanzamientos de xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest).
2. Descomprímelo y copia las carpetas de categorías en `/ext/apps/` de tu tarjeta microSD.
3. Comprueba que la versión de API del pack coincida con la del firmware (`Current API:` al principio del changelog).

## Aplicaciones del sistema integradas (en todas las compilaciones)

### Menú principal

Sub-GHz, Archive, Settings y los servicios principales están compilados en el firmware. Estas aplicaciones integradas también aparecen en el menú principal:

| Aplicación | Qué hace | Origen / autores |
|---|---|---|
| GPIO | control de pines GPIO, puente USB-UART, herramientas 1-Wire/iButton | OFW |
| iButton | leer, guardar y emular llaves Dallas / Cyfral / Metakom | OFW |
| Infrared | aprender, guardar y enviar señales IR; mandos universales | OFW |
| NFC | leer, guardar, emular y analizar tarjetas NFC | OFW |
| 125 kHz RFID | leer, guardar, emular y escribir etiquetas RFID LF | OFW |
| Bad USB | scripts DuckyScript por USB y BadKB por Bluetooth | OFW + BadKB (Willy-JL, ClaraCrazy, XFW) |
| U2F | token de seguridad FIDO U2F por USB ([U2F](/es/apps/u2f)) | OFW |
| Clock | reloj con control de brillo, alarma y temporizador ([Clock](/es/apps/clock)) | @nymda, @Willy-JL, @mishamyte, @xMasterX |
| Sub-GHz Remote | asignar hasta 5 archivos `.sub` a los botones ([Sub-GHz Remote](/es/subghz/remote)) | @gid9798, @xMasterX |

### Dentro de `Main Menu → Apps`

| Aplicación | Carpeta | Qué hace | Origen / autores |
|---|---|---|---|
| MFKey | NFC | recuperar claves MIFARE Classic de nonces de Detect Reader ([MFKey](/es/nfc/mfkey-app)) | @noproto |
| T5577 | RFID | leer, editar, escribir, borrar y capturar contraseñas en T5577 ([T5577](/es/rfid/t5577-app)) | @mishamyte |
| Nice O-Code | Sub-GHz | recuperar el código de instalador de mandos Nice O-Code ([Nice O-Code](/es/subghz/nice-o-code)) | @xMasterX |
| Security+ PIN | Sub-GHz | hallar el PIN del teclado en capturas Security+ 2.0 ([Security+ PIN](/es/subghz/secplus-pin)) | @xMasterX |
| Seed Capturer | Sub-GHz | recopilar pares Fix + Hop para recuperación offline de Seed ([Seed Capturer](/es/subghz/seed-capturer)) | @xMasterX |
| Remote Analyzer | Sub-GHz | decodificar mandos en CC1101 interno con analizador de frecuencias ([Remote Analyzer](/es/subghz/remote-analyzer)) | @xMasterX |
| Sub-GHz RAW Edit | Sub-GHz | recortar, unir y decodificar capturas RAW `.sub` ([Editor RAW](/es/subghz/raw-editor)) | Lechnio |
| SIM800 | GPIO | controlar un módulo GSM SIM800C/SIM800L: llamadas, SMS, USSD, AT ([SIM800](/es/gpio/sim800)) | @xMasterX |
| FindMy Flipper | Bluetooth | baliza BLE para Apple Find My / Google Find My Device ([FindMy Flipper](/es/apps/find-my-flipper)) | @MatthewKuKanich |
| USB Keyboard & Mouse | USB | mando HID de teclado/ratón por USB ([Mando HID](/es/apps/hid-remote)) | OFW |
| Bluetooth Remote | Bluetooth | mando HID de teclado/ratón por Bluetooth ([Mando HID](/es/apps/hid-remote)) | OFW |
| Snake Game | Games | el clásico Snake ([Snake](/es/apps/snake)) | OFW |

Unleashed también incluye **estilos del menú principal** (`Settings → Main Menu → Style`, véase [Estilos del menú principal](/es/apps/menu-styles)) y el **ejecutor de JavaScript** para scripts `.js` (véase [JavaScript](/es/dev/js-about)).

## Catálogo oficial de Flipper

Unleashed mantiene compatibilidad con la API oficial, así que también puedes instalar apps desde [Flipper Lab](https://lab.flipper.net/apps) o la pestaña **Apps** de la [app móvil de Flipper](/es/mobile/mobile-app). Véase [Aplicaciones en la tarjeta SD](/es/apps/sd-card-apps).

## Páginas relacionadas

- [Directorio de packs de aplicaciones (396 apps)](/es/apps/pack/)
- [Aplicaciones en la tarjeta SD (.fap)](/es/apps/sd-card-apps)
- [Solución de problemas con apps](/es/apps/troubleshoot)
- [Instalar Unleashed](/es/start/install)
