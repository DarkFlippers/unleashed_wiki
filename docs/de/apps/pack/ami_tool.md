---
title: "AmiTool"
description: "NTAG215-Toolkit für den Flipper Zero zur Arbeit mit Tags für Spielkonsolen."
pack: extra
category: "NFC"
appid: "ami_tool"
lastUpdated: false
original: ["https://github.com/Firefox2100/ami-tool", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ami_tool"]
---
# AmiTool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ami_tool.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">NFC / Gaming</span>
</div>

NTAG215-Toolkit für den Flipper Zero zur Arbeit mit Tags für Spielkonsolen.

![AmiTool-Screenshot auf dem Flipper Zero](/pack/screens/ami_tool.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | NFC |
| **Unterordner** | `Gaming` |
| **SD-Pfad** | `/ext/apps/NFC/Gaming/ami_tool.fap` |
| **Autor** | Firefox2100 |
| **Version** | `0.3.0` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/Firefox2100/ami-tool" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → NFC → Gaming → AmiTool` und wähle `Read`, `Generate` (`Select by Name` oder `Select by Games`) oder `Blank Tag Emulation`.
- Lege deine eigene `key_retail.bin` in `/ext/apps_data/ami_tool` ab, um Charaktergenerierung und `Change UID`-Randomisierung freizuschalten (nicht enthalten).
- Wähle bei einem geladenen Tag `Emulate`, `Write to Tag` (leerer `NTAG215`), `Change UID`, `Usage Info` oder `Save to Storage` als `.nfc`; generierte Tags starten leer ohne Besitzer-/Spieldaten.
- Halte die Rückseite des Flippers beim Emulieren oder Schreiben an den Konsolen-Leser oder physischen Tag und sichere wichtige Tags vorher.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Firefox2100/ami-tool)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ami_tool)
- [← Alle Pack-Apps](/de/apps/pack/)
