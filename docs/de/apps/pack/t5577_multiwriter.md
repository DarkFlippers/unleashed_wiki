---
title: "T5577 MultiWriter"
description: "Schreibt bis zu drei EM4100-Schlüssel auf einen T5577, liest sie zur Kontrolle zurück und sperrt den Tag."
pack: extra
category: "RFID"
appid: "t5577_multiwriter"
lastUpdated: false
original: ["https://github.com/Leptopt1los/t5577_multiwriter", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/t5577_multiwriter"]
---
# T5577 MultiWriter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/t5577_multiwriter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Schreibt bis zu drei EM4100-Schlüssel auf einen T5577, liest sie zur Kontrolle zurück und sperrt den Tag.

![T5577 MultiWriter-Screenshot auf dem Flipper Zero](/pack/screens/t5577_multiwriter.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | RFID |
| **SD-Pfad** | `/ext/apps/RFID/t5577_multiwriter.fap` |
| **Autor** | @Leptopt1los & (improved by @mishamyte) |
| **Version** | `0.3` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/t5577_multiwriter) |

## Verwendung

- Öffne `Apps → RFID → T5577 MultiWriter` und nutze `Write first key`, `Write second key` und `Write third key`, um bis zu drei EM4100-`.rfid`-Schlüssel auf einen T5577 zu schreiben.
- Prüfe mit `Check tag` die geschriebenen Blöcke und zähle mit `Test tag` 50 Frames, um sicherzustellen, dass alle programmierten Schlüssel gesendet werden.
- Verwalte den Passwortschutz über `Password`, `Lock tag` und `Unlock tag` (Hinweis: Leser, die aufeinanderfolgende identische Frames verlangen, lehnen Multi-Key-Tags ab).

## Pack-Hinweise

Verifiziertes Schreiben, Tag-Prüfung, Lesertest & Passwort von mishamyte.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Leptopt1los/t5577_multiwriter)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/t5577_multiwriter)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/t5577_multiwriter)
- [← Alle Pack-Apps](/de/apps/pack/)
