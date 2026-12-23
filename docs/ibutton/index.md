---
title: iButton
original: [https://docs.flipper.net/zero/ibutton, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/documentation/iButtonBlanks.md, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/main/ibutton, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/lib/ibutton]
sources: [unleashed-src, unleashed-docs, flipper-docs, unleashed-readme]
---
# iButton

iButton ("touch memory", in the CIS often called *таблетка*) is a key in a small steel can that is read by touching
it to a reader. Most of them speak Dallas **1-Wire**; intercom systems also use **Cyfral** and **Metakom** keys.
Flipper Zero can read, save, emulate and write these keys.

## Hardware

The iButton module is a contact pad with three spring-loaded pogo pins on the iButton PCB.

- The two outer pins are data (connected to **GPIO pin 17**), the middle pin is **ground**.
- **Reading / writing a key**: the key touches the **flat part** of the pad — left data pin + middle ground pin.
- **Emulating to a reader**: the **protruding part** of the pad touches the reader — right data pin + middle ground.
- If the ground can't reach a reader's rim, use two wires: GPIO **17** (data) and GPIO **8, 11 or 18** (ground).

## Main menu

`Main Menu → iButton`:

![The iButton menu with Read, Saved, Add Manually, Extra Actions and Settings](/screens/ibutton/menu.png)

| Item | What it does | Page |
|---|---|---|
| **Read** | Detect the key type and read its ID (and memory for DS1992/1996/1971) | [Reading](/ibutton/read) |
| **Saved** | Browse `/ext/ibutton/` — emulate, write, edit, rename, delete | [Reading](/ibutton/read), [Writing](/ibutton/write) |
| **Add Manually** | Create a key from protocol + hex ID | [Add manually](/ibutton/add-manually) |
| **Extra Actions** | **Erase TM01x** — unlock a TM01x/TM01A blank locked as Cyfral or Metakom | [Writing](/ibutton/write), [Keys and blanks](/ibutton/blanks) |
| **Settings** | **Write Blanks** — which blank write protocols a write may target | [Writing](/ibutton/write), [Keys and blanks](/ibutton/blanks) |

::: tip Unleashed
Compared to the official docs, Unleashed has a **Settings → Write Blanks** page (`RW1990.1`, `RW1990.2`,
`Arctic Bear`, `TM2004`, `RW057CM`, `TM01x`), shows which write protocol is being tried and which one succeeded, writes
**Cyfral and Metakom** keys to **RW057CM** and **TM01x** blanks, unlocks locked **TM01x/TM01A** blanks via
**Extra Actions → Erase TM01x**, writes generic Dallas keys to **TM01x**, supports **Arctic Bear** and **DS1420**,
handles slow low-power **RW1990.1/TM08v2** blanks, and reads Dallas keys that do not answer Search ROM. The ReadMe also
lists an iButton Fuzzer plugin.
:::

## Pages in this section

- [Reading keys](/ibutton/read) — read, save, emulate, CRC errors.
- [Writing to blanks](/ibutton/write) — RW1990, Arctic Bear, TM2004, RW057CM, TM01x; Write ID, Full Write, Erase TM01x.
- [Keys and blanks](/ibutton/blanks) — which key type can be written to which blank model, and erasing TM01A.
- [Adding manually](/ibutton/add-manually) — create keys from an ID.
- [Supported protocols](/ibutton/protocols) — Dallas DS1990/1992/1996/1971/1420, generic 1-Wire, Cyfral, Metakom.
- [Fuzzer](/ibutton/fuzzer) — what the firmware ships for the iButton fuzzer app.
- [File format](/ibutton/file-format) — `.ibtn` files.

## Files

| Path | Contents |
|---|---|
| `/ext/ibutton/*.ibtn` | Saved keys (default name prefix `iBtn`) |
| `/ext/ibutton/.ibutton.settings` | Write Blanks setting |

::: warning
Copy and emulate only keys you own or are authorised to test.
:::
