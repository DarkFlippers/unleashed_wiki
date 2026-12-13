---
title: Sub-GHz WarDriving
order: 205
original: [https://github.com/xMasterX/all-the-plugins/tree/main/base_pack/subghz_wardriving, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md]
sources: [unleashed-src, unleashed-readme]
---
# Sub-GHz WarDriving

**Sub-GHz WarDriving** (`Apps → Sub-GHz → Sub-GHz WarDriving`) es un receptor Sub-GHz con GPS pensado para
**mapear señales Sub-GHz** por una zona. Cada señal decodificada queda marcada con tus coordenadas GPS actuales y
puede guardarse automáticamente mientras caminas o conduces.

::: tip Unleashed
Sub-GHz WarDriving forma parte del pack **Base Apps** incluido en las compilaciones normal y `e` de Unleashed (consulta
[Aplicaciones incluidas en Unleashed](/es/apps/catalog)). **No** necesitas un módulo GPS físico: puedes enviar el GPS
directamente desde tu móvil por Bluetooth usando la aplicación complementaria [qUnleashed](/es/mobile/qunleashed-app) en modo **RPC**.
:::

::: warning
Usa esta aplicación únicamente con tus propios equipos o para investigación lícita e inspecciones de cobertura.
:::

## Menú principal

![Menú principal de Sub-GHz WarDriving: Read, Saved, Radio Settings](/screens/subghz/wardriving_menu.png)

| Elemento de menú | Qué hace |
|---|---|
| `Read` | Escucha señales Sub-GHz y etiqueta cada captura con las coordenadas GPS en directo |
| `Saved` | Abre los ficheros `.sub` de wardriving guardados para emularlos, renombrarlos, borrarlos o ver su información geográfica |
| `Radio Settings` | Elige radio interna/externa, potencia de TX, **GPS source**, pines/baudios UART, nombres de fichero y paso del contador |

## Configurar el GPS

Abre `Radio Settings` y ajusta `GPS source` según cómo suministres los datos de ubicación:

![Radio Settings de Sub-GHz WarDriving con GPS source configurado en RPC](/screens/subghz/wardriving_radio_settings.png)

### Opción 1: GPS del móvil por RPC (sin módulo físico)

Ajusta **`GPS source` → `RPC`** para tomar las coordenadas directamente de tu dispositivo móvil por enlace **Bluetooth (BLE)**
(o USB) desde la aplicación complementaria **[qUnleashed](/es/mobile/qunleashed-app)**.

::: important Requisitos del móvil para el modo RPC
- Instala y conecta **[qUnleashed](/es/mobile/qunleashed-app)** a tu Flipper por Bluetooth (o USB).
- Concede **permiso de ubicación** a qUnleashed en los ajustes de tu móvil.
- **Mantén qUnleashed en ejecución** mientras haces wardriving para que el Flipper siga recibiendo coordenadas (en Android,
  el servicio en primer plano de qUnleashed mantiene activa la conexión BLE en segundo plano).
:::

Cuando seleccionas `RPC`, `GPS Baudrate` y `GPS Pins` quedan bloqueados (`Not used in this source`): no hace falta
configurar nada más en el Flipper.

### Opción 2: Módulo GPS UART externo

Si utilizas un módulo GPS cableado en el conector GPIO del Flipper:

1. Ajusta `GPS source` a `NMEA` (la mayoría de los módulos GPS) o `Ubox` (módulos u-blox).
2. Ajusta `GPS Baudrate` (`4800`, `9600`, `19200`, `38400`, `57600` o `115200`; casi todos los módulos usan `9600`).
3. Ajusta `GPS Pins` a `13,14` (USART) o `15,16` (LPUART) según tu cableado.

Ajusta `GPS source` a `OFF` si quieres usar el receptor sin GPS.

## Capturar y mapear señales con Autosave

El flujo más práctico para mapear señales consiste en combinar **GPS por RPC (o UART)** con **Autosave**, así no
tienes que guardar cada señal a mano mientras te mueves.

![Configuración de Read en Sub-GHz WarDriving con Autosave activado](/screens/subghz/wardriving_config.png)

1. Conecta tu Flipper a **qUnleashed** por BLE (con el permiso de ubicación concedido y la app abierta), o conecta tu
   módulo GPS UART.
2. En `Radio Settings`, ajusta `GPS source` a `RPC` (o `NMEA` / `Ubox`). Opcionalmente activa `Protocol Names: ON` para
   añadir el nombre del protocolo como prefijo en los ficheros guardados.
3. Abre `Read`, pulsa <kbd>←</kbd> (`Config`) y activa **`Autosave: ON`**.
4. En el mismo menú `Config`, ajusta el receptor para tu recorrido:
   - `Frequency` y `Modulation`, o activa `Hopping` (fija un umbral RSSI de `-90dBm` a `-40dBm`) para escanear varias
     frecuencias automáticamente.
   - `Remove Duplicates: ON` para evitar guardar la misma señal una y otra vez (también puedes pulsar <kbd>OK</kbd> en
     esta fila para eliminar duplicados de la lista actual al instante).
   - `Delete Old Signals on Full Memory: ON` para que las sesiones largas sigan capturando sin llenar la RAM.
   - Filtros `Ignore ...` (`ReversRB2`, `Alarms`, `Sensors`, `Princeton`, `Nice Flor-S / Nice One`) para omitir
     dispositivos ruidosos que no quieras en tu mapa.
   - `Lock Keyboard` si llevas el Flipper en el bolsillo o en un soporte (desbloquéalo pulsando <kbd>Back</kbd> tres veces).
5. Vuelve a `Read` y espera a tener señal GPS fija antes de empezar a moverte.

### Indicadores de estado GPS durante la recepción

- **LED de estado:** parpadea en **verde** cuando el GPS tiene posición fija (`Sats > 0`), en **rojo** cuando el GPS
  está activado pero aún no fija posición, y en **cian** cuando `GPS source` está en `OFF`.
- **Contador inferior derecho:** alterna cada segundo entre el número de señales capturadas y el número de satélites en
  directo cuando el GPS está activado.

### Controles en `Read`

| Botón | Acción |
|---|---|
| <kbd>←</kbd> | Abrir `Config` |
| <kbd>↑</kbd> / <kbd>↓</kbd> | Recorrer las señales capturadas (muestra brevemente la hora de captura) |
| <kbd>OK</kbd> | Abrir los detalles de la señal (`< Geo`, `Send`, `Save >`) |
| Mantener <kbd>OK</kbd> | Transmitir rápidamente la señal seleccionada |
| Mantener <kbd>→</kbd> | Borrar la señal seleccionada de la lista de la sesión |

## Ver la información geográfica en el Flipper

Abre cualquier señal capturada desde `Read` y pulsa <kbd>←</kbd> (`Geo`), o abre un fichero guardado desde `Saved` y
elige `Geographic info`:

![Geographic info de Sub-GHz WarDriving con coordenadas de captura, satélites en directo, distancia y dirección](/screens/subghz/wardriving_geo.png)

La pantalla muestra las coordenadas donde se capturó la señal (`Captured at`), el número de satélites en directo (`Sats`),
la **distancia** en tiempo real (`m` / `km`) y la **dirección** de brújula de 8 puntos (`Dir`) desde tu posición actual
hasta el punto de captura, además de la hora UTC actual del GPS.

## Revisar tu mapa de señales después

Cada señal guardada es un fichero `.sub` estándar con las coordenadas `Lat:` / `Lon:` incrustadas, así que puedes
revisar y utilizar tus capturas en tres sitios:

- **En un ordenador — [map.unleashedflip.com](https://map.unleashedflip.com):** abre la herramienta web (consulta
  [Herramientas web](/es/mobile/web-tools)) y carga los ficheros `.sub` desde `/ext/subghz/wardriving/` y
  `/ext/subghz/wardriving/autosaved/` para representar todas las señales capturadas en un mapa interactivo.
- **En [qUnleashed](/es/mobile/qunleashed-app):** sincroniza el archivo de tu Flipper; las capturas de wardriving
  (incluidos los autoguardados) aparecen en `Archive → Wardriving`, y todos los ficheros geoetiquetados se muestran como
  chinchetas en `Tools → Saved Locations`.
- **En el Flipper — [Nearby Files](/es/apps/nearby-files):** abre `Apps → GPIO → Nearby Files` para ordenar
  automáticamente tus ficheros `.sub` de wardriving por distancia desde tu ubicación actual y abrir o emular los más
  cercanos en segundos.

## Dónde se guardan los ficheros

| Ruta | Contenido |
|---|---|
| `/ext/subghz/wardriving/` | Ficheros `.sub` de wardriving guardados manualmente |
| `/ext/subghz/wardriving/autosaved/` | Señales guardadas automáticamente cuando `Autosave` está en `ON` |

## Páginas relacionadas

- [Nearby Files](/es/apps/nearby-files) — explora ficheros Sub-GHz, NFC, RFID e iButton geoetiquetados ordenados por distancia
- [Aplicación complementaria qUnleashed](/es/mobile/qunleashed-app) — proporciona GPS por RPC vía BLE y muestra ubicaciones guardadas
- [Herramientas web](/es/mobile/web-tools) — incluye [map.unleashedflip.com](https://map.unleashedflip.com)
- [Sub-GHz Read](/es/subghz/read) y [Ajustes](/es/subghz/settings)
