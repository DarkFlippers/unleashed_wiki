---
title: "RFID Fuzzer"
description: "Fuzzer für LF-RFID-Leser."
pack: base
category: "RFID"
appid: "fuzzer_rfid"
lastUpdated: false
original: ["https://github.com/DarkFlippers/Multi_Fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer"]
---
# RFID Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fuzzer_rfid.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Fuzzer für LF-RFID-Leser.

![RFID Fuzzer-Screenshot auf dem Flipper Zero](/pack/screens/fuzzer_rfid.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | RFID |
| **SD-Pfad** | `/ext/apps/RFID/fuzzer_rfid.fap` |
| **Autor** | gid9798 xMasterX |
| **Version** | `1.8` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/fuzzer_rfid) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/DarkFlippers/Multi_Fuzzer" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → RFID → RFID Fuzzer` und wähle ein `125 kHz`-Protokoll (EM4100, HIDProx, PAC/Stanley, H10301, IoProxXSF, Paradox, Indala26, Viking, Pyramid, Keri, Jablotron, Electra, Idteck, Gallagher, Nexwatch).
- Wähle `Default Values`, `Load UIDs from file` (`.txt` in `/ext/rfidfuzzer`), `Load file` (Iteration über FlipperFormat-Schlüsselbytes) oder `BFCustomer ID` (Einzelbyte-Brute-Force).
- Regle Zeitverzögerung (`TD`) und Emulationszeit (`EmT`) zwischen `0.00`–`8.00s` (kurzer Druck `±0.01s`, langer Druck `±0.10s`); steuert die RFID-Hardware direkt an, sodass sehr kurze Timings die Felderkennung des Lesers verhindern können.

## Pack-Hinweise

Original von Ganapati & xMasterX.

## Ausführliche Anleitung

- [Vollständige Wiki-Anleitung für diese App lesen](/de/rfid/fuzzer)

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/DarkFlippers/Multi_Fuzzer)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/fuzzer_rfid)
- [← Alle Pack-Apps](/de/apps/pack/)
