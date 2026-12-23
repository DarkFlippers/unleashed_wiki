---
title: Sub-GHz Bruteforce
order: 150
original: [https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md, https://github.com/derskythe/flipperzero-subbrute, https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute]
sources: [unleashed-readme, unleashed-src]
---
# Sub-GHz Bruteforce

**Sub-GHz Bruteforce** is a static-code brute-force app from the Unleashed team. It goes through the possible codes of
a fixed-code protocol and transmits them one after another. You can use a preconfigured protocol from its list (CAME,
NICE, Ansonic, Holtek HT12X, Chamberlain, Linear / Linear Delta 3, UNILARM, SMC5326, PT2260, PT2262), or load your own
`.sub` file and pick 1 or 2 bytes to iterate.

::: warning
Use it only on your own equipment or with explicit permission. Brute-forcing someone else's gate or barrier is illegal
in most countries.
:::

::: tip Unleashed
The app is not part of the firmware image and is not in the firmware source tree. It ships as an external app (`.fap`)
in the Unleashed Base pack, built from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins). Install
the pack (see [Apps on the SD card](/apps/sd-card-apps)) and look for it under `Apps → Sub-GHz → Sub-GHz Bruteforcer`.
:::

## When it makes sense

- **Static (fixed) code only.** Brute force works only when the receiver accepts the same code forever, as with CAME
  12-bit, Nice Flo 12-bit, Princeton-style and similar dip-switch remotes. A rolling-code receiver (KeeLoq, Nice Flor-S,
  CAME Atomo and others) never accepts a guessed code, so brute force is useless there (see
  [Rolling codes](/subghz/rolling-codes)).
- **You lost the remote of your own static-code device** and do not know its code, or you want to test how quickly your
  own fixed-code system can be guessed.

If you still have a working remote, it is far faster to [read](/subghz/read) it.

## How to use it

### Preconfigured protocols

1. Open `Apps → Sub-GHz → Sub-GHz Bruteforcer`.
2. Pick a protocol and frequency with <kbd>↑</kbd>/<kbd>↓</kbd> (defaults to `CAME 12bit 433MHz`).
3. Optional: adjust how many times each code is repeated with <kbd>←</kbd>/<kbd>→</kbd> (`1`–`100`; modified values
   appear as `xN` on the right).
4. Press <kbd>OK</kbd> to open the attack screen, then press <kbd>OK</kbd> again to start transmitting. Keep the Flipper
   close to the receiver until it reacts.

### Your own `.sub` file

1. Save a signal of the target static protocol first, for example with [Read](/subghz/read) or
   [Add Manually](/subghz/add-manually).
2. In Sub-GHz Bruteforcer, scroll to **BF existing dump** at the bottom of the list and select your `.sub` file.
3. Use <kbd>←</kbd>/<kbd>→</kbd> to highlight the byte you want to iterate, and press <kbd>↑</kbd> to switch between
   **One byte** (256 codes) and **Two bytes** (65,536 codes). All other bytes stay as they are in the file.
4. Press <kbd>OK</kbd> to open the attack screen, then press <kbd>OK</kbd> to start.

## Attack screen controls

While the attack is **paused** (idle):

| Button | Action |
|---|---|
| <kbd>OK</kbd> | **Start** the brute-force sweep (while running, <kbd>OK</kbd> or <kbd>Back</kbd> stops it) |
| <kbd>←</kbd> / <kbd>→</kbd> | Step the current code by `-1` / `+1` (hold to jump `-50` / `+50`) |
| <kbd>↓</kbd> | **Resend** the current code once manually |
| Short <kbd>↑</kbd> (`Save`) | Save the current code as a `.sub` file in `/ext/subghz/` |
| **Hold <kbd>↑</kbd>** | **Open the Extra Settings menu** for the current protocol |

## Extra settings (hold <kbd>↑</kbd>) {#extra-settings}

On the attack screen (while not transmitting), **hold <kbd>↑</kbd>** to open the per-protocol **Extra Settings** menu.
The screen hint only shows `Save` for a short press, so holding <kbd>↑</kbd> is easy to overlook.

At first, the menu shows **TimeDelay** and **Show Extra**. Highlight **Show Extra** and press <kbd>OK</kbd> to reveal
the rest of the settings (they stay expanded for the rest of the session). Change any value with
<kbd>←</kbd>/<kbd>→</kbd>; pressing <kbd>Back</kbd> saves your changes automatically **per protocol** to
`/ext/apps_data/subghz_bruteforcer/bruteforcer.settings`.

| Setting | Range / default | When shown | What it does |
|---|---|---|---|
| **TimeDelay** | `0`–`255` ms (default `6`) | Always | Pause between consecutive transmitted codes during a sweep. `0` sends back-to-back for maximum speed; higher values give slow receivers time to decode each frame instead of missing the right code. |
| **Show Extra** | Action (<kbd>OK</kbd>) | Until expanded | Expands the menu to show **Repeats**, **Te** (if supported), and **PT2262Code** (for PT2262) for the current session. |
| **Repeats** | `1`–`100` (default `3`–`5` per protocol) | After **Show Extra** | How many times each code is sent per step. Synced with <kbd>←</kbd>/<kbd>→</kbd> on the main protocol list. Higher counts help stubborn receivers trigger reliably, at the cost of a slower sweep. |
| **Te** | `100`–`600` µs (protocol default) | After **Show Extra**, on protocols with a `TE` value (Holtek HT12X, UNILARM, SMC5326, PT2260, PT2262, or a loaded `.sub` file with `TE`) | Overrides the protocol's base pulse duration (`TE`, in microseconds). Useful when a remote's oscillator drifts from the standard timing (common on Princeton/PT2262 clones). Saved per built-in protocol; for loaded `.sub` files it applies only to the current file. |
| **PT2262Code** | `0001`, `0010`, `0100`, `1000`, `1100`, `0F00`, `00F0`, `F000`, `1001` (default `0001`) | After **Show Extra**, on **PT2262** 24-bit protocols only | Selects the 4-symbol button ("open") code appended after the 8 tri-state DIP switches, letting you match the button channel your receiver expects. Saved per PT2262 protocol slot. |

## Tips and common mistakes

- **Wrong frequency or modulation**: the receiver hears nothing. Check the band with the
  [Frequency Analyzer](/subghz/frequency-analyzer) first.
- **Receiver misses the code**: increase **Repeats** (with <kbd>→</kbd> on the protocol list or in Extra Settings) and
  raise **TimeDelay** (hold <kbd>↑</kbd> on the attack screen) so frames do not arrive too close together.
- **PT2262 / DIP remote does not trigger**: hold <kbd>↑</kbd> → **Show Extra** and try a different **PT2262Code** button
  channel, or fine-tune **Te** if the receiver's oscillator is off standard timing.
- **It runs a long time**: the number of codes grows exponentially with the number of bits. 12-bit codes are quick,
  while longer keys can take impractically long. Narrow the search by brute-forcing only the unknown 1–2 bytes of your
  own `.sub` file.
- **Transmission is blocked**: the frequency is outside the allowed range. See [Frequencies](/subghz/frequencies).

## Related pages

- [Sub-GHz Bruteforcer (App Pack entry)](/apps/pack/subghz_bruteforcer)
- [Supported systems](/subghz/supported-systems): which protocols are static
- [Add Manually](/subghz/add-manually)
- [.sub file format](/subghz/file-format)
