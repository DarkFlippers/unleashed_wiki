---
title: Sub-GHz WarDriving
order: 205
original: [https://github.com/xMasterX/all-the-plugins/tree/main/base_pack/subghz_wardriving, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md]
sources: [unleashed-src, unleashed-readme]
---
# Sub-GHz WarDriving

**Sub-GHz WarDriving** (`Apps → Sub-GHz → Sub-GHz WarDriving`) is a GPS-enabled Sub-GHz receiver built for
**mapping Sub-GHz signals** across an area. Every decoded signal is stamped with your current GPS coordinates and
can be saved automatically while you walk or drive.

::: tip Unleashed
Sub-GHz WarDriving ships in the **Base Apps** pack included in regular and `e` Unleashed builds (see
[Apps that ship with Unleashed](/apps/catalog)). You do **not** need a hardware GPS module — you can stream GPS
directly from your phone over Bluetooth using the [qUnleashed](/mobile/qunleashed-app) companion app in **RPC** mode.
:::

::: warning
Use this app only with your own equipment or for lawful research and site surveys.
:::

## Main menu

![Sub-GHz WarDriving main menu: Read, Saved, Radio Settings](/screens/subghz/wardriving_menu.png)

| Menu item | What it does |
|---|---|
| `Read` | Listen for Sub-GHz signals and tag each capture with live GPS coordinates |
| `Saved` | Open saved wardriving `.sub` files to emulate, rename, delete, or view geographic info |
| `Radio Settings` | Choose internal/external radio, TX power, **GPS source**, UART pins/baudrate, filenames and counter step |

## Setting up GPS

Open `Radio Settings` and set `GPS source` to match how you supply location data:

![Sub-GHz WarDriving Radio Settings with GPS source set to RPC](/screens/subghz/wardriving_radio_settings.png)

### Option 1: Phone GPS via RPC (no hardware module)

Set **`GPS source` → `RPC`** to take coordinates directly from your mobile device over a **Bluetooth (BLE)** link
(or USB) from the **[qUnleashed](/mobile/qunleashed-app)** companion app.

::: important Phone requirements for RPC mode
- Install and connect **[qUnleashed](/mobile/qunleashed-app)** to your Flipper over Bluetooth (or USB).
- Allow **location access** for qUnleashed in your phone's permissions.
- **Keep qUnleashed running** while wardriving so the Flipper keeps receiving coordinates (on Android, qUnleashed's
  foreground service keeps the BLE link active in the background).
:::

When `RPC` is selected, `GPS Baudrate` and `GPS Pins` are locked (`Not used in this source`) — nothing else needs to
be configured on the Flipper.

### Option 2: External UART GPS module

If you use a wired GPS module on the Flipper's GPIO header:

1. Set `GPS source` to `NMEA` (most GPS modules) or `Ubox` (u-blox modules).
2. Set `GPS Baudrate` (`4800`, `9600`, `19200`, `38400`, `57600` or `115200` — most modules use `9600`).
3. Set `GPS Pins` to `13,14` (USART) or `15,16` (LPUART) to match your wiring.

Set `GPS source` to `OFF` if you want to run the receiver without GPS.

## Capturing and mapping signals with Autosave

The most useful workflow for mapping signals is combining **RPC (or UART) GPS** with **Autosave**, so you do not
have to save each signal by hand while moving.

![Sub-GHz WarDriving Read Config with Autosave enabled](/screens/subghz/wardriving_config.png)

1. Connect your Flipper to **qUnleashed** over BLE (location permission granted, app running), or plug in your UART
   GPS module.
2. In `Radio Settings`, set `GPS source` to `RPC` (or `NMEA` / `Ubox`). Optionally turn `Protocol Names: ON` to
   prefix saved filenames with the protocol name.
3. Open `Read`, press <kbd>←</kbd> (`Config`), and turn **`Autosave: ON`**.
4. In the same `Config` menu, tune the receiver for your route:
   - `Frequency` & `Modulation`, or enable `Hopping` (set an RSSI threshold from `-90dBm` to `-40dBm`) to scan across
     multiple frequencies automatically.
   - `Remove Duplicates: ON` to avoid saving the same signal over and over (you can also press <kbd>OK</kbd> on this
     row to deduplicate the current list right away).
   - `Delete Old Signals on Full Memory: ON` so long sessions keep capturing instead of filling up RAM.
   - `Ignore ...` filters (`ReversRB2`, `Alarms`, `Sensors`, `Princeton`, `Nice Flor-S / Nice One`) to skip noisy
     devices you do not want on your map.
   - `Lock Keyboard` if you put the Flipper in a pocket or mount (unlock by pressing <kbd>Back</kbd> three times).
5. Return to `Read` and wait for a GPS fix before moving.

### GPS status indicators while receiving

- **Status LED:** blinks **green** when GPS has a fix (`Sats > 0`), **red** when GPS is enabled but has no fix yet,
  and **cyan** when `GPS source` is `OFF`.
- **Bottom-right counter:** alternates every second between the number of captured signals and the live satellite
  count when GPS is enabled.

### Controls in `Read`

| Button | Action |
|---|---|
| <kbd>←</kbd> | Open `Config` |
| <kbd>↑</kbd> / <kbd>↓</kbd> | Browse captured signals (briefly shows capture timestamp) |
| <kbd>OK</kbd> | Open signal details (`< Geo`, `Send`, `Save >`) |
| Hold <kbd>OK</kbd> | Quick-transmit the highlighted signal |
| Hold <kbd>→</kbd> | Delete the highlighted signal from the session list |

## Viewing geographic info on the Flipper

Open any captured signal from `Read` and press <kbd>←</kbd> (`Geo`), or open a saved file from `Saved` and choose
`Geographic info`:

![Sub-GHz WarDriving Geographic info showing capture coordinates, live satellites, distance and direction](/screens/subghz/wardriving_geo.png)

The screen shows the coordinates where the signal was captured (`Captured at`), your live satellite count (`Sats`),
the live **distance** (`m` / `km`) and 8-point compass **direction** (`Dir`) from your current position back to the
capture spot, and the current UTC GPS time.

## Reviewing your signal map later

Every saved signal is a standard `.sub` file with embedded `Lat:` / `Lon:` coordinates, so you can review and use
your captures in three places:

- **On a computer — [map.unleashedflip.com](https://map.unleashedflip.com):** open the browser tool (see
  [Web tools](/mobile/web-tools)) and load `.sub` files from `/ext/subghz/wardriving/` and
  `/ext/subghz/wardriving/autosaved/` to plot all captured signals on an interactive map.
- **In [qUnleashed](/mobile/qunleashed-app):** sync your Flipper's archive — wardriving captures (autosaves included)
  appear under `Archive → Wardriving`, and all geotagged files are plotted as map pins in `Tools → Saved Locations`.
- **On the Flipper — [Nearby Files](/apps/nearby-files):** open `Apps → GPIO → Nearby Files` to automatically sort
  your captured wardriving `.sub` files by distance from your current location and open/emulate the closest ones in
  seconds.

## Where files are stored

| Path | Contents |
|---|---|
| `/ext/subghz/wardriving/` | Manually saved wardriving `.sub` files |
| `/ext/subghz/wardriving/autosaved/` | Signals saved automatically when `Autosave` is `ON` |

## Related pages

- [Nearby Files](/apps/nearby-files) — browse geotagged Sub-GHz, NFC, RFID and iButton files sorted by distance
- [qUnleashed companion app](/mobile/qunleashed-app) — provides RPC GPS over BLE and plots saved locations
- [Web tools](/mobile/web-tools) — includes [map.unleashedflip.com](https://map.unleashedflip.com)
- [Sub-GHz Read](/subghz/read) and [Settings](/subghz/settings)
