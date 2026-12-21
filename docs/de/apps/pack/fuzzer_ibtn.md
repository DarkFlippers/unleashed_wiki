---
title: "iButton Fuzzer"
description: "Fuzzer für iButton-Leser."
pack: base
category: "iButton"
appid: "fuzzer_ibtn"
lastUpdated: false
original: ["https://github.com/DarkFlippers/Multi_Fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer"]
---
# iButton Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fuzzer_ibtn.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">iButton</span>
</div>

Fuzzer für iButton-Leser.

![iButton Fuzzer-Screenshot auf dem Flipper Zero](/pack/screens/fuzzer_ibtn.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | iButton |
| **SD-Pfad** | `/ext/apps/iButton/fuzzer_ibtn.fap` |
| **Autor** | gid9798 xMasterX |
| **Version** | `1.8` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/fuzzer_ibtn) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/DarkFlippers/Multi_Fuzzer" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → iButton → iButton Fuzzer` und wähle ein Protokoll (`DS1990` Dallas, `Metakom` oder `Cyfral`).
- Wähle einen Angriffsmodus: `Default Values` (eingebaute Liste), `Load UIDs from file` (eigene `.txt` in `/ext/ibtnfuzzer`), `Load file` (Iteration über FlipperFormat-Schlüsselbytes) oder `BFCustomer ID` (Einzelbyte-Brute-Force).
- Passe Zeitverzögerung (`TD`) und Emulationszeit (`EmT`) von `0.00` bis `8.00s` an (kurzer Druck `±0.01s`, langer Druck `±0.10s`; `0.00` nutzt die kleinste Verzögerung ungleich null), während die Kontakte am Leser anliegen.

## Pack-Hinweise

Original von xMasterX.

## Ausführliche Anleitung

- [Vollständige Wiki-Anleitung für diese App lesen](/de/ibutton/fuzzer)

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/DarkFlippers/Multi_Fuzzer)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/fuzzer_ibtn)
- [← Alle Pack-Apps](/de/apps/pack/)
