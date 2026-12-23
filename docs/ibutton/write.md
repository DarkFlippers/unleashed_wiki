---
title: Writing to blanks
order: 20
original: [https://docs.flipper.net/zero/ibutton/write, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/documentation/iButtonBlanks.md, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/main/ibutton, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/lib/ibutton, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/lib/ibutton/protocols/blanks]
sources: [unleashed-src, unleashed-docs, flipper-docs]
---
# Writing iButton keys to blanks

Original iButton keys have a factory ID that can't be changed. To copy one you need a **blank** — a rewritable key
whose ID can be programmed. Flipper Zero has two write modes:

- **Write ID** — writes the ID (ROM / code) to a blank. This is the usual "make a copy of my intercom key".
- **Full Write on Same Type** — for DS1992, DS1996 and DS1971 only: copies the **memory** contents onto another
  genuine key of the same type (DS1992 → DS1992). The target key keeps its own ID.

## Supported blanks

See [Keys and blanks](/ibutton/blanks) for the full key-to-blank compatibility table by commercial blank model.

| Write protocol (in Settings) | Blanks | Writes | Notes |
|---|---|---|---|
| **RW1990.1** | RW1990.1, TM08v2 | DS1990, DS1420 IDs | Inverted bits; automatically switches to a slower multi-pass write (~10 s or longer) on blanks that brown out mid-write |
| **RW1990.2** | RW1990.2 | DS1990, DS1420 IDs | Non-inverted RW1990 variant |
| **Arctic Bear** | Arctic Bear | DS1990 (`01`) IDs | Identifies the blank before writing so other blanks are untouched |
| **TM2004** | TM2004 (RW2004) | IDs of DS1990, DS1420, DS1992, DS1996, DS1971 and generic 1-Wire | Only the ID is written, even though the blank has memory |
| **RW057CM** | RW057C+, RW057CM+, RW057CM3, RW057CM4, RW23 | **Cyfral** (all 5 models), **Metakom** (RW057CM+, RW057CM3, RW057CM4) | Takes ~3 s; rewritable without erasing |
| **TM01x** | TM01A | DS1990, generic Dallas `(non-specific)`, **Cyfral**, **Metakom** | Cyfral/Metakom locks the blank until erased with **Extra Actions → Erase TM01x** |

The Flipper tries every enabled write protocol that fits your key, so you usually do not need to pick one by hand.

::: tip Unleashed
- **Settings → Write Blanks** lets you switch each write protocol on and off (all 6 are ON by default).
- The write screen shows which write protocol is being tried, and the success screen names the protocol that took it
  (for example *Written to TM2004!*).
- **Cyfral and Metakom** can be written to **RW057CM** (rewritable) and **TM01x** (erasable via **Extra Actions → Erase
  TM01x**) blanks.
- **Arctic Bear** blanks (for DS1990) and **TM01x** writing for generic Dallas `(non-specific)` keys are also supported.
:::

::: warning Do not write Cyfral / Metakom onto RW1990.1 or TM08v2
Do not touch an RW1990.1 or TM08v2 blank during a Cyfral or Metakom write. It cannot send Cyfral/Metakom codes, so the
write never succeeds — and because RW057CM uses RW1990.1 write commands, the ID already stored on the blank can be
overwritten.
:::

::: warning TM01x (TM01A) locks after Cyfral / Metakom — erase to reuse
For Cyfral and Metakom, the TM01x blank is written, read back and compared, and then **locked** (finalized) into Cyfral
or Metakom mode. While locked, it works as a key but stops answering 1-Wire and cannot be written again until you unlock
it with `iButton → Extra Actions → Erase TM01x`. If verification fails, the blank is not locked and stays writable. A
Dallas ID written to a TM01x does not lock it.

Metakom keys with bad parity are refused (*Invalid Metakom key: odd parity in byte N*).
:::

## Write ID

1. Open the key: `Saved` → key → **Write ID** (or **More → Write ID** after reading).

   ![Saved key menu with Emulate, Write ID, Edit and Rename](/screens/ibutton/saved_menu.png)

2. The screen shows **Writing ID**, `[Protocol]`, the key name (or *Unsaved Key*) and, in parentheses, the write
   protocol being tried — e.g. `(RW1990.1)`.

   ![Writing ID screen with the protocol [DS1990], the key name and the blank being tried, (RW1990.1)](/screens/ibutton/write.png)

3. Touch the blank to the **flat part** of the pad (left data pin + middle ground), like when reading. Hold still.
4. The Flipper tries every enabled write protocol that can carry this key and verifies the result.
5. **Written to RW1990.2!** (or *Successfully written!*) — done. The screen shows the write protocol name, not
   necessarily the commercial blank model.
6. Lift the blank and read it with `iButton → Read` to confirm it shows the same ID or code.

If a write fails, the Flipper shows no error and stays on **Writing ID**. If nothing happens for about 30 seconds,
press <kbd>Back</kbd> and verify the blank is listed in [Keys and blanks](/ibutton/blanks), its write protocol is ON in
Settings, and (for TM01A) the blank is not locked.

## Erasing a locked TM01x (TM01A) blank {#erase-tm01x}

A TM01A blank locked as Cyfral or Metakom must be erased before writing another key to it:

1. Go to `Main Menu → iButton → Extra Actions → Erase TM01x`.
2. Touch the blank to the **flat part** of the pad and hold still until **Successfully erased!** appears.
3. Write the new key with **Write ID**. An erased TM01A accepts any key listed for it in [Keys and blanks](/ibutton/blanks)
   (DS1990, generic Dallas, Cyfral or Metakom).

Other messages on the erase screen:

- **Nothing to Erase** (*This key already answers as Dallas*) — the blank is not locked; write it directly.
- **Cannot Erase** — poor contact, not a TM01x blank, or the blank did not unlock; press <kbd>Back</kbd>, reopen
  **Erase TM01x** and retry.
- **Erase TM01x missing. Update the SD resources** — reinstall the firmware with the SD card inserted so the plugin is
  installed.

## Full Write on Same Type

1. `Saved` → DS1992 / DS1996 / DS1971 key → **Full Write on Same Type**.
2. The screen shows **Full Writing**. Touch a genuine key of the **same** model (e.g. DS1992 → DS1992).
3. The memory is written; the target's own ID stays. The Flipper does not check the target model, so make sure it
   matches. This mode does not use the **Write Blanks** settings.

## Settings → Write Blanks

`Main Menu → iButton → Settings → Write Blanks` lists **RW1990.1**, **RW1990.2**, **Arctic Bear**, **TM2004**,
**RW057CM** and **TM01x** with **ON**/**OFF** (all ON by default). Toggle with <kbd>OK</kbd>/<kbd>←</kbd>/<kbd>→</kbd>;
it is saved when you leave, to `/ext/ibutton/.ibutton.settings`. The CLI `ikey write` uses the same setting.

If you know which blank you have, leaving only its write protocol ON can speed up writing and avoid sending commands
meant for other blanks. Turn the others back on before using a different blank.

If the page reports *Settings page missing. Update the SD resources*, reinstall the firmware with the SD card in.

## Errors

| Screen | Meaning |
|---|---|
| **Cannot Write** — *No blanks enabled. Enable one in Settings* | All blank write protocols are OFF |
| **Cannot Write** — *No enabled blank can write this key* | E.g. only RW1990 enabled for a Metakom key |
| **Cannot Write** — *This key cannot be written* (or the protocol's reason, e.g. odd parity) | The key's data is invalid for writing |
| Writing screen stays, LED blinking | No matching blank succeeded yet — check contact, blank model, Write Blanks settings, or whether a TM01A is locked |

## Troubleshooting

- **Contact.** The blank's centre must touch the data pin and its rim the ground pin.
- **Slow write.** RW057CM writes take about 3 seconds; some RW1990.1 / TM08v2 blanks automatically fall back to a slower
  multi-pass write that takes about 10 seconds or longer — keep holding the blank still.
- **Unknown blank type.** Check [Keys and blanks](/ibutton/blanks) and make sure the matching protocol is ON. Some
  cheap blanks are of types the Flipper can't program.
- **"Success" but the reader refuses the copy.** Some readers filter blanks (check for writable-blank behaviour) —
  nothing the Flipper can do about that.
- **Locked TM01x / TM01A.** A TM01A written as Cyfral or Metakom is locked and must be unlocked with
  `iButton → Extra Actions → Erase TM01x` before it can be rewritten.

## Related

- [Keys and blanks](/ibutton/blanks) · [Reading](/ibutton/read) · [Protocols](/ibutton/protocols) · [Add manually](/ibutton/add-manually)
