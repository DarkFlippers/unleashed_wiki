---
title: Main Menu settings
order: 105
original: [https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/settings/main_menu_settings, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/applications/services/loader/loader_menu_config.h, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/system/menu_styles]
sources: [unleashed-src]
---
# Main Menu settings

**Main Menu → Settings → Main Menu** lets you customise the Flipper's main menu: switch the **menu style**, choose
how external app icons are scaled, **reorder** or **hide** built-in items, and **pin up to 30 external `.fap` apps**
right next to the built-in tools.

::: tip Unleashed
Stock firmware has a fixed main menu. **Menu Style** previously lived in `Settings → Desktop`, and has moved here
together with full menu-layout editing.
:::

## Overview

![Main Menu settings showing Style, Ext Icon, Reset to default, and Add external app](/screens/settings/main_menu.png)

The header shows **Main Menu** on the left and a context hint on the right (`◄ ►`, `Hold:Reset`, `OK:Add`,
`Hold:Hide`, `Hold:Show`, `Hold:Del`, `OK:Move`, or `▲▼` while moving an item).

The top three rows control global options (separated from the item list by a dotted line):

| Row | Values / action | What it does |
|---|---|---|
| **Style** | `Default` + installed styles | Switches the main menu visual style (`menu_style_*.fal` plugins in `/ext/apps_data/loader/plugins/`). Shows `Missing` if the selected style file was deleted, or `Unknown` if the SD card could not be read. See [Main menu styles](/apps/menu-styles) |
| **Ext Icon** | `Zoom`, `Smooth`, `Frame`, `10px` | How a pinned `.fap`'s 10×10 icon is rendered into the main menu's 14×14 icon slot (see below) |
| **Reset to default** | **Hold <kbd>OK</kbd>** | Restores the default built-in menu order, unhides all built-in apps, removes all pinned external `.fap` apps, and resets **Style** to `Default` and **Ext Icon** to `Zoom`. Short <kbd>OK</kbd> does nothing to prevent accidental resets |
| **Add external app** | opens `/ext/apps/` | Browse the microSD card and pin any `.fap` app into the main menu (up to 30 pinned apps) |

Change **Style** or **Ext Icon** with <kbd>←</kbd> / <kbd>→</kbd> (or press <kbd>OK</kbd> to step to the next value).

### External app icon scaling (`Ext Icon`)

Built-in main menu items have 14×14 icons, whereas `.fap` manifests store 10×10 icons. **Ext Icon** picks how
pinned `.fap` icons are scaled when cached for the main menu:

| Mode | Appearance |
|---|---|
| `Zoom` | Nearest-neighbour scale up to 14×14 |
| `Smooth` | Area-averaged scale up to 14×14 |
| `Frame` | Unscaled 10×10 centered inside a 1 px rounded frame |
| `10px` | Unscaled 10×10 centered with no frame |

## Reordering, hiding and pinning apps

Below `Add external app`, every entry in your main menu is listed in numbered order:

![Main Menu settings list showing a pinned EXT app, a shown built-in app, a hidden built-in app, and locked Settings](/screens/settings/main_menu_items.png)

### Row indicators

| Indicator | Meaning |
|---|---|
| Filled square (`■`) | Built-in app is **shown** in the main menu |
| Empty square (`□`) | Built-in app is **hidden** from the main menu |
| Padlock (`🔒`) | **Settings** — can be moved to any position, but cannot be hidden so you can always undo changes |
| `EXT` | Pinned external `.fap` app from `/ext/apps/` |
| `N/A` | Pinned `.fap` that could not be read (moved, deleted or SD card issue); kept with its cached name and icon until you remove it or restore the file |

### Controls

| Action | How |
|---|---|
| **Reorder an item** | Press <kbd>OK</kbd> on a numbered item to pick it up (the row shifts right and the header shows `▲▼`). Move with <kbd>↑</kbd> / <kbd>↓</kbd>, then press <kbd>OK</kbd> to drop it — or press <kbd>Back</kbd> to cancel and put it back |
| **Hide / show a built-in app** | **Hold <kbd>OK</kbd>** until the progress bar fills (short vibration confirms). Does not apply to `Settings` |
| **Pin an external `.fap`** | Select **Add external app** and press <kbd>OK</kbd>, then pick a `.fap` from `/ext/apps/`. New pins are placed at position `1.` so you can immediately move them where you want. Picking an app that is already pinned jumps to its existing entry |
| **Unpin an external app** | **Hold <kbd>OK</kbd>** on an `EXT` or `N/A` entry until the progress bar fills |
| **Reset to default** | Select **Reset to default** and **hold <kbd>OK</kbd>** until the progress bar fills (restores built-in order, unhides all items, removes pinned apps, resets `Style` to `Default` and `Ext Icon` to `Zoom`) |
| **Save and apply** | Press <kbd>Back</kbd> to leave **Main Menu**; changes are saved automatically, and the main menu rebuilds when you leave **Settings** |

## Where the layout is stored

| Path | Contents |
|---|---|
| `/int/.main_menu.settings` | Saved menu order, hidden flags, `Ext Icon` mode, and cached names + rendered 14×14 icons for pinned `.fap` apps |
| `/ext/apps_data/loader/plugins/` | Menu style plugins (`menu_style_*.fal`) |

- Because pinned app names and rendered 14×14 icons are cached inside `/int/.main_menu.settings`, opening the main
  menu stays instant without parsing `.fap` files. If an app is updated with a new name or icon, opening
  **Settings → Main Menu** refreshes its cached entry.
- Any new built-in app added by a firmware update is inserted automatically (right before `Settings` when `Settings`
  is last, or at the end otherwise).
- Saves write a spare copy first (`/int/.main_menu.settings.tmp`) and check an `!end` marker so an interrupted write
  never wipes your layout. If the layout file is ever damaged, the app offers to recover what can be read or reset
  to the default layout.

## Related pages

- [Settings](/start/settings) — full list of Settings menu items
- [Main menu styles](/apps/menu-styles) — all available styles (PS4, Wii, DSi, C64, CoverFlow, Grid, 3D, Macintosh…)
- [Desktop](/start/desktop) — status bar, Quick Settings, Dummy Mode and Favourite apps
- [Apps on the SD card (.fap)](/apps/sd-card-apps)
