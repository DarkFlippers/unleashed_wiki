---
title: Nearby Files
order: 135
original: [https://github.com/xMasterX/all-the-plugins/tree/main/base_pack/nearby_files, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md]
sources: [unleashed-src, unleashed-readme]
---
# Nearby Files

**Nearby Files** (`Apps → GPIO → Nearby Files`) is a GPS-powered file browser for Flipper Zero. It scans your saved
**Sub-GHz**, **NFC**, **125 kHz RFID** and **iButton** files, filters to the ones that have GPS coordinates, sorts
them **closest first** from where you are standing, and opens whichever one you pick straight in its native app.

::: tip Unleashed
Nearby Files ships in the **Base Apps** pack included in regular and `e` Unleashed builds (see
[Apps that ship with Unleashed](/apps/catalog)). It works with **qUnleashed** over Bluetooth/USB in **RPC** mode as
well as with external UART GPS modules, and pairs directly with [Sub-GHz WarDriving](/subghz/wardriving).
:::

## How it works

![Nearby Files list showing saved files sorted by distance](/screens/apps/nearby_files_list.png)

1. When you launch the app, it waits for a valid GPS fix (`Waiting for GPS...` with live satellite count) and then
   scans your SD card (`Calculating distances...`).
2. Every supported file containing valid coordinates is ranked by straight-line distance from your current location
   and displayed as `[15m] Name`, `[180m] Name`, `[1.3km] Name`, or `[23km] Name`.
3. Press <kbd>OK</kbd> on any item to launch its matching Flipper app directly on that file. When you exit that app,
   Flipper automatically returns you to Nearby Files.
4. While you are scrolling the list, Nearby Files intentionally does **not** re-sort live so an entry never jumps
   under your thumb right as you press <kbd>OK</kbd>. After moving to a new spot, press <kbd>Back</kbd> and pick
   `Refresh List`.

### Supported file types

Nearby Files recursively scans these four folders (skipping `assets/` subfolders and hidden dotfiles):

| Folder | Extension | Opens in |
|---|---|---|
| `/ext/subghz/` | `.sub` | Sub-GHz (includes `/ext/subghz/wardriving/` and `/autosaved/`) |
| `/ext/nfc/` | `.nfc` | NFC |
| `/ext/lfrfid/` | `.rfid` | 125 kHz RFID |
| `/ext/ibutton/` | `.ibtn` | iButton |

## Menu and GPS source

Press <kbd>Back</kbd> from the file list (or from the GPS waiting screen) to open the menu:

![Nearby Files menu: Refresh List, Add GPS to file, GPS Source](/screens/apps/nearby_files_menu.png)

| Menu item | What it does |
|---|---|
| `Refresh List` | Re-read your current GPS fix and rescan/re-sort all geotagged files |
| `Add GPS to file` | Stamp your current GPS coordinates into any existing `.sub`, `.nfc`, `.rfid` or `.ibtn` file |
| `GPS Source` | Switch between `Companion app (RPC)` and `UART module (NMEA)` |
| `GPS Baudrate` | Set UART baudrate (`4800`–`115200`, default `9600`); locked in RPC mode |
| `About` | App version and credits |
| `Exit` | Close Nearby Files |

### Selecting the GPS source

![Nearby Files GPS Source selection with Companion app (RPC) selected](/screens/apps/nearby_files_gps_source.png)

#### Companion app (RPC) — phone GPS over BLE or USB

Choose **`Companion app (RPC)`** to get GPS coordinates from your phone using the
**[qUnleashed](/mobile/qunleashed-app)** companion app, with no extra hardware attached to the Flipper.

::: important Phone requirements for RPC mode
- Connect **[qUnleashed](/mobile/qunleashed-app)** to your Flipper over Bluetooth (BLE) or USB.
- Grant **location access** to qUnleashed on your phone.
- **Keep qUnleashed running** while using Nearby Files (if the app is closed or not connected, Nearby Files shows
  `No USB/BLE GPS` / `Connect companion GPS`).
:::

In RPC mode, `GPS Baudrate` is locked (`Not used in RPC mode`).

#### UART module (NMEA) — external GPS module

Choose **`UART module (NMEA)`** if you have an external NMEA GPS module wired to the GPIO header:

| GPS module pin | Flipper Zero GPIO pin |
|---|---|
| `VCC` | Pin `9` (`3.3V`) |
| `GND` | Pin `11` or `18` (`GND`) |
| `TX` | Pin `14` (`RX`) |
| `RX` | Pin `13` (`TX`) |

Set `GPS Baudrate` to match your module (most modules use `9600`). If you run into UART conflicts, make sure
`Settings → Expansion Modules → Listen UART` is set to `None`.

## Tagging existing files (`Add GPS to file`)

You can add GPS coordinates to any key or remote you already have saved — for example, your office NFC badge,
apartment 125 kHz fob, iButton key, or garage `.sub` remote:

1. Stand near the door, barrier, or reader and wait until Nearby Files has a GPS fix.
2. Press <kbd>Back</kbd> to open the menu and select **`Add GPS to file`**.
3. Pick the category (`SubGHz file`, `NFC file`, `LF RFID file`, or `iButton file`) and select the file.
4. Nearby Files writes (or updates) `Lat:` and `Lon:` with 6 decimal places directly inside the file.

In `.sub` files, `Lat:` and `Lon:` are inserted right before `Protocol:`; in `.nfc`, `.rfid`, and `.ibtn` files
they are appended at the end.

### Coordinate format

Nearby Files recognizes any of these field pairs inside a Flipper file (zero or missing values are skipped):

```text
Lat: 55.755826
Lon: 37.617300
```

`Latitude:` / `Longitude:` (and legacy `Latitute:`) are also accepted, so files created by
**[Sub-GHz WarDriving](/subghz/wardriving)** or edited by hand work out of the box.

## Using with Sub-GHz WarDriving and map tools

- **[Sub-GHz WarDriving](/subghz/wardriving):** capture signals with `Autosave: ON` — every `.sub` file in
  `/ext/subghz/wardriving/` is already geotagged and automatically shows up in Nearby Files whenever you return to
  that area.
- **Map viewers:** any `.sub`, `.nfc`, `.rfid` or `.ibtn` file tagged with `Add GPS to file` (or saved by
  WarDriving) can also be viewed on a map at **[map.unleashedflip.com](https://map.unleashedflip.com)** or in
  **[qUnleashed](/mobile/qunleashed-app)** (`Tools → Saved Locations`).

## Where settings are stored

| Path | Contents |
|---|---|
| `/ext/apps_data/nearby_files/config.bin` | Saved GPS source and UART baudrate |

## Related pages

- [Sub-GHz WarDriving](/subghz/wardriving) — capture and automatically geotag Sub-GHz signals
- [qUnleashed companion app](/mobile/qunleashed-app) — RPC GPS over BLE and `Tools → Saved Locations`
- [Web tools](/mobile/web-tools) — [map.unleashedflip.com](https://map.unleashedflip.com)
- [Apps that ship with Unleashed](/apps/catalog)
