---
title: Build variants & included apps
order: 10
original: [https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/CHANGELOG.md, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/main, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/system]
sources: [unleashed-readme, unleashed-src]
---
# Build variants & included apps

Every Unleashed install combines up to **three layers** of apps:

1. **Built-in system apps** — part of the firmware itself, installed in **every** build.
2. **Base Pack (81 apps)** — curated community tools, sensors, and games, preinstalled in the **default** and <span class="ul-build-tag ul-build-e">e</span> builds.
3. **Extra Pack (314 apps)** — the full community collection, preinstalled only in the <span class="ul-build-tag ul-build-e">e</span> build.

## Build variants {#build-variants}

Release files are named `flipper-z-f7-update-(version)(e / c).tgz`. The trailing letter chooses which app packs are preinstalled:

| Build | File suffix | System apps | Base Pack (81) | Extra Pack (314) | Who it's for |
|---|:---:|:---:|:---:|:---:|---|
| **Default** | *(none)* | Yes | Yes | No | Everyday setup with core community apps |
| <span class="ul-build-tag ul-build-e">e</span> **Extra** | `e` | Yes | Yes | Yes | Everything preinstalled (395 pack apps) |
| <span class="ul-build-tag ul-build-c">c</span> **Clean** | `c` | Yes | No | No | Minimal install if you pick your own `.fap`s |

The easiest way to install or switch variants is the [Web Installer](/mobile/web-tools) (see [Installing Unleashed](/start/install)).

::: tip Built-in apps stay protected
System apps are **not** part of the Base or Extra packs. Updating Unleashed writes them cleanly to the SD card, so installing an app pack never overwrites or downgrades a built-in app.
:::

## Base and Extra packs {#base-and-extra-packs}

Both packs are maintained in [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/tree/dev) and browsable right here on the wiki with screenshots, wiring, and usage guides:

- **[Browse all 395 pack apps](/apps/pack/)** — filter by pack, category, or keyword
- **[Base Pack (81 apps)](/apps/pack/?pack=base)** — included in **default** and <span class="ul-build-tag ul-build-e">e</span> builds
- **[Extra Pack (314 apps)](/apps/pack/?pack=extra)** — included in the <span class="ul-build-tag ul-build-e">e</span> build

### Installing or updating a pack manually

To add a pack to a **default** or <span class="ul-build-tag ul-build-c">c</span> build (or update pack apps between firmware releases):

1. Download the Base or Extra `.zip` from [xMasterX/all-the-plugins releases](https://github.com/xMasterX/all-the-plugins/releases/latest).
2. Unpack it and copy the category folders into `/ext/apps/` on your microSD card.
3. Make sure the pack's API version matches your firmware (`Current API:` at the top of the firmware changelog).

## Built-in system apps (in every build)

### Main menu

Sub-GHz, Archive, Settings, and core services are compiled directly into the firmware. These built-in apps also appear in the Main Menu:

| App | What it does | Origin / authors |
|---|---|---|
| GPIO | GPIO pin control, USB-UART bridge, 1-Wire/iButton tools | OFW |
| iButton | Read, save, and emulate Dallas / Cyfral / Metakom keys | OFW |
| Infrared | Learn, save, and send IR signals; universal remotes | OFW |
| NFC | Read, save, emulate, and parse NFC cards | OFW |
| 125 kHz RFID | Read, save, emulate, and write LF RFID tags | OFW |
| Bad USB | DuckyScript payloads over USB, and BadKB over Bluetooth | OFW + BadKB (Willy-JL, ClaraCrazy, XFW) |
| U2F | FIDO U2F security token over USB ([U2F](/apps/u2f)) | OFW |
| Clock | Nightstand clock with brightness control, alarm, and timer ([Clock](/apps/clock)) | @nymda, @Willy-JL, @mishamyte, @xMasterX |
| Sub-GHz Remote | Bind up to 5 saved `.sub` files to buttons ([Sub-GHz Remote](/subghz/remote)) | @gid9798, @xMasterX |

### Inside `Main Menu → Apps`

| App | Folder | What it does | Origin / authors |
|---|---|---|---|
| MFKey | NFC | Recover MIFARE Classic keys from Detect Reader nonces ([MFKey](/nfc/mfkey-app)) | @noproto |
| T5577 | RFID | Read, edit, write, wipe, and sniff passwords on T5577 tags ([T5577](/rfid/t5577-app)) | @mishamyte |
| Nice O-Code | Sub-GHz | Recover installer code from Nice O-Code remotes ([Nice O-Code](/subghz/nice-o-code)) | @xMasterX |
| Security+ PIN | Sub-GHz | Recover keypad PIN from Security+ 2.0 captures ([Security+ PIN](/subghz/secplus-pin)) | @xMasterX |
| Seed Capturer | Sub-GHz | Collect Fix + Hop pairs for offline Seed recovery ([Seed Capturer](/subghz/seed-capturer)) | @xMasterX |
| Remote Analyzer | Sub-GHz | Decode remotes on internal CC1101 with built-in frequency analyzer ([Remote Analyzer](/subghz/remote-analyzer)) | @xMasterX |
| Sub-GHz RAW Edit | Sub-GHz | Trim, merge, and decode saved RAW `.sub` captures ([RAW editor](/subghz/raw-editor)) | Lechnio |
| SIM800 | GPIO | Drive a SIM800C/SIM800L GSM module: calls, SMS, USSD, AT ([SIM800](/gpio/sim800)) | @xMasterX |
| FindMy Flipper | Bluetooth | BLE beacon for Apple Find My / Google Find My Device ([FindMy Flipper](/apps/find-my-flipper)) | @MatthewKuKanich |
| USB Keyboard & Mouse | USB | HID keyboard/mouse remote over USB ([HID remote](/apps/hid-remote)) | OFW |
| Bluetooth Remote | Bluetooth | HID keyboard/mouse remote over Bluetooth ([HID remote](/apps/hid-remote)) | OFW |
| Snake Game | Games | Classic Snake ([Snake](/apps/snake)) | OFW |

Unleashed also ships **main menu styles** (`Settings → Main Menu → Style`, see [Main menu styles](/apps/menu-styles)) and the **JavaScript runner** for `.js` scripts (see [JavaScript](/dev/js-about)).

## Official Flipper Apps Catalog

Unleashed stays API-compatible with official firmware, so you can also install apps directly from [Flipper Lab](https://lab.flipper.net/apps) or the **Apps** tab of the [Flipper mobile app](/mobile/mobile-app). See [Installing from the official catalog](/apps/sd-card-apps#installing-from-the-official-catalog).

## Related pages

- [App Packs Directory (395 apps)](/apps/pack/)
- [Apps on the SD card (.fap)](/apps/sd-card-apps)
- [Troubleshooting apps](/apps/troubleshoot)
- [Installing Unleashed](/start/install)
