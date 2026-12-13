---
title: Nearby Files
order: 135
original: [https://github.com/xMasterX/all-the-plugins/tree/main/base_pack/nearby_files, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md]
sources: [unleashed-src, unleashed-readme]
---
# Nearby Files

**Nearby Files** (`Apps → GPIO → Nearby Files`) es un explorador de ficheros con GPS para Flipper Zero. Escanea tus
ficheros guardados de **Sub-GHz**, **NFC**, **RFID de 125 kHz** e **iButton**, filtra los que tienen coordenadas GPS,
los ordena **de más cercano a más lejano** respecto a donde estás y abre el que elijas directamente en su aplicación
nativa.

::: tip Unleashed
Nearby Files forma parte del pack **Base Apps** incluido en las compilaciones normal y `e` de Unleashed (consulta
[Aplicaciones incluidas en Unleashed](/es/apps/catalog)). Funciona tanto con **qUnleashed** por Bluetooth/USB en modo
**RPC** como con módulos GPS UART externos, y encaja directamente con [Sub-GHz WarDriving](/es/subghz/wardriving).
:::

## Cómo funciona

![Lista de Nearby Files mostrando ficheros guardados ordenados por distancia](/screens/apps/nearby_files_list.png)

1. Al iniciar la aplicación, espera una posición GPS válida (`Waiting for GPS...` con el número de satélites en directo)
   y después escanea tu tarjeta SD (`Calculating distances...`).
2. Cada fichero compatible que contenga coordenadas válidas se ordena por distancia en línea recta desde tu ubicación
   actual y se muestra como `[15m] Name`, `[180m] Name`, `[1.3km] Name` o `[23km] Name`.
3. Pulsa <kbd>OK</kbd> sobre cualquier elemento para abrir ese fichero directamente en su aplicación correspondiente del
   Flipper. Al salir de esa app, el Flipper vuelve automáticamente a Nearby Files.
4. Mientras recorres la lista, Nearby Files evita intencionadamente reordenar en directo para que ninguna entrada salte
   bajo tu dedo justo al pulsar <kbd>OK</kbd>. Cuando te muevas a otro sitio, pulsa <kbd>Back</kbd> y elige
   `Refresh List`.

### Tipos de ficheros compatibles

Nearby Files escanea de forma recursiva estas cuatro carpetas (omitiendo las subcarpetas `assets/` y los ficheros
ocultos que empiezan por punto):

| Carpeta | Extensión | Se abre en |
|---|---|---|
| `/ext/subghz/` | `.sub` | Sub-GHz (incluye `/ext/subghz/wardriving/` y `/autosaved/`) |
| `/ext/nfc/` | `.nfc` | NFC |
| `/ext/lfrfid/` | `.rfid` | RFID de 125 kHz |
| `/ext/ibutton/` | `.ibtn` | iButton |

## Menú y fuente de GPS

Pulsa <kbd>Back</kbd> desde la lista de ficheros (o desde la pantalla de espera de GPS) para abrir el menú:

![Menú de Nearby Files: Refresh List, Add GPS to file, GPS Source](/screens/apps/nearby_files_menu.png)

| Elemento de menú | Qué hace |
|---|---|
| `Refresh List` | Vuelve a leer tu posición GPS actual y reescanea/reordena todos los ficheros geoetiquetados |
| `Add GPS to file` | Graba tus coordenadas GPS actuales dentro de cualquier fichero `.sub`, `.nfc`, `.rfid` o `.ibtn` existente |
| `GPS Source` | Cambia entre `Companion app (RPC)` y `UART module (NMEA)` |
| `GPS Baudrate` | Fija la velocidad UART (`4800`–`115200`, por defecto `9600`); bloqueado en modo RPC |
| `About` | Versión de la app y créditos |
| `Exit` | Cierra Nearby Files |

### Seleccionar la fuente de GPS

![Selección de GPS Source en Nearby Files con Companion app (RPC) marcada](/screens/apps/nearby_files_gps_source.png)

#### Companion app (RPC) — GPS del móvil por BLE o USB

Elige **`Companion app (RPC)`** para obtener las coordenadas GPS de tu móvil mediante la aplicación complementaria
**[qUnleashed](/es/mobile/qunleashed-app)**, sin conectar hardware adicional al Flipper.

::: important Requisitos del móvil para el modo RPC
- Conecta **[qUnleashed](/es/mobile/qunleashed-app)** a tu Flipper por Bluetooth (BLE) o USB.
- Concede **permiso de ubicación** a qUnleashed en tu móvil.
- **Mantén qUnleashed en ejecución** mientras uses Nearby Files (si la app está cerrada o desconectada, Nearby Files
  muestra `No USB/BLE GPS` / `Connect companion GPS`).
:::

En modo RPC, `GPS Baudrate` queda bloqueado (`Not used in RPC mode`).

#### UART module (NMEA) — módulo GPS externo

Elige **`UART module (NMEA)`** si tienes un módulo GPS NMEA externo conectado al conector GPIO:

| Pin del módulo GPS | Pin GPIO del Flipper Zero |
|---|---|
| `VCC` | Pin `9` (`3.3V`) |
| `GND` | Pin `11` o `18` (`GND`) |
| `TX` | Pin `14` (`RX`) |
| `RX` | Pin `13` (`TX`) |

Ajusta `GPS Baudrate` para que coincida con tu módulo (la mayoría usa `9600`). Si encuentras conflictos en el puerto
UART, asegúrate de que `Settings → Expansion Modules → Listen UART` esté en `None`.

## Etiquetar ficheros existentes (`Add GPS to file`)

Puedes añadir coordenadas GPS a cualquier llave o mando que ya tengas guardado — por ejemplo, la tarjeta NFC de tu
oficina, el llavero de 125 kHz del portal, una llave iButton o el mando `.sub` del garaje:

1. Colócate cerca de la puerta, barrera o lector y espera a que Nearby Files tenga señal GPS fija.
2. Pulsa <kbd>Back</kbd> para abrir el menú y selecciona **`Add GPS to file`**.
3. Elige la categoría (`SubGHz file`, `NFC file`, `LF RFID file` o `iButton file`) y selecciona el fichero.
4. Nearby Files escribe (o actualiza) `Lat:` y `Lon:` con 6 decimales directamente dentro del fichero.

En los ficheros `.sub`, `Lat:` y `Lon:` se insertan justo antes de `Protocol:`; en los ficheros `.nfc`, `.rfid` e
`.ibtn` se añaden al final.

### Formato de coordenadas

Nearby Files reconoce cualquiera de estos pares de campos dentro de un fichero del Flipper (los valores cero o ausentes
se omiten):

```text
Lat: 55.755826
Lon: 37.617300
```

También acepta `Latitude:` / `Longitude:` (y el antiguo `Latitute:`), así que los ficheros creados por
**[Sub-GHz WarDriving](/es/subghz/wardriving)** o editados a mano funcionan directamente.

## Uso con Sub-GHz WarDriving y mapas

- **[Sub-GHz WarDriving](/es/subghz/wardriving):** captura señales con `Autosave: ON`; cada fichero `.sub` en
  `/ext/subghz/wardriving/` ya queda geoetiquetado y aparece automáticamente en Nearby Files cada vez que vuelvas a esa
  zona.
- **Visores de mapas:** cualquier fichero `.sub`, `.nfc`, `.rfid` o `.ibtn` etiquetado con `Add GPS to file` (o guardado
  por WarDriving) también puede verse en un mapa en **[map.unleashedflip.com](https://map.unleashedflip.com)** o en
  **[qUnleashed](/es/mobile/qunleashed-app)** (`Tools → Saved Locations`).

## Dónde se guardan los ajustes

| Ruta | Contenido |
|---|---|
| `/ext/apps_data/nearby_files/config.bin` | Fuente de GPS y velocidad UART guardadas |

## Páginas relacionadas

- [Sub-GHz WarDriving](/es/subghz/wardriving) — captura y geoetiqueta señales Sub-GHz automáticamente
- [Aplicación complementaria qUnleashed](/es/mobile/qunleashed-app) — GPS por RPC vía BLE y `Tools → Saved Locations`
- [Herramientas web](/es/mobile/web-tools) — [map.unleashedflip.com](https://map.unleashedflip.com)
- [Aplicaciones incluidas en Unleashed](/es/apps/catalog)
