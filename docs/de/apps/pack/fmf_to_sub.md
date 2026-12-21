---
title: "Music to Sub-GHz Radio"
description: "Konvertiert Flipper-Musikdateien (.FMF und .TXT) in Sub-GHz-Dateien (.SUB)."
pack: extra
category: "Sub-GHz"
appid: "fmf_to_sub"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/fmf_to_sub", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fmf_to_sub"]
---
# Music to Sub-GHz Radio

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fmf_to_sub.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Konvertiert Flipper-Musikdateien (.FMF und .TXT) in Sub-GHz-Dateien (.SUB).

![Music to Sub-GHz Radio-Screenshot auf dem Flipper Zero](/pack/screens/fmf_to_sub.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Sub-GHz |
| **SD-Pfad** | `/ext/apps/Sub-GHz/fmf_to_sub.fap` |
| **Autor** | jamisonderek |
| **Version** | `1.2` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/fmf_to_sub) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/fmf_to_sub" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Sub-GHz → Music to Sub-GHz Radio`, wähle `Configure`, stelle `Frequency` und `Modulation` ein (`AM650` ist ein guter Standard) und drücke `Back`.
- Wähle `Convert`, bestimme mit `Left`/`Right` die Nummer der `.sub`-Ausgabedatei, drücke `OK` und wähle einen `.fmf`- oder `.txt`-Song, um `Flip<N>.sub` nach `/ext/subghz/` zu exportieren.
- Öffne zum Mithören auf einem anderen Flipper `Sub-GHz → Read RAW → Configure`, stelle dieselbe `Frequency` und `Modulation` ein, setze `Sound` auf `On`, drücke `Back` und dann `OK` (`Rec`).

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/fmf_to_sub)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fmf_to_sub)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/fmf_to_sub)
- [← Alle Pack-Apps](/de/apps/pack/)
