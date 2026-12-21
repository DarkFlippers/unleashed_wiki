---
title: "FN Tester"
description: "Tester für Fiskalspeicher (FN/FN-M) russischer Registrierkassen."
pack: extra
category: "GPIO"
appid: "fn_test"
lastUpdated: false
original: ["https://github.com/polarikus/flipper-zero_fn_tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test"]
---
# FN Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fn_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Tester für Fiskalspeicher (FN/FN-M) russischer Registrierkassen.

![FN Tester-Screenshot auf dem Flipper Zero](/pack/screens/fn_test.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Testers` |
| **SD-Pfad** | `/ext/apps/GPIO/Testers/fn_test.fap` |
| **Autor** | Igor Danilov |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/fn_test) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/polarikus/flipper-zero_fn_tester" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein FN/FN-M-Fiskallaufwerk mit Flipper-UART: `TX` (Pin 13), `RX` (Pin 14), `GND` und `+3.3V` (oder LPUART `C0`/`C1`); die Expansion-Erkennung ist während des Betriebs deaktiviert, während USB-Logging aktiv bleibt.
- Öffne `Apps → GPIO → Testers → FN Tester` (wähle beim ersten Start oder über `Language / Язык` EN/RU; gespeichert in `/ext/apps_data/fn_test/settings.txt`) und sieh dir bei Bedarf das integrierte Pinout-Diagramm an.
- Lies FN-Seriennummer, Lebenszyklusphase, Schicht-/Belegnummern, OFD-Status, FFD-Versionen, MGM- vs. Produktionstyp, verbleibenden 5-Jahres-/30-Tage-Speicher und Warnflags aus.
- Navigiere Ergebnisse mit `Up`/`Down` (Zeilen), `Left`/`Right` (Seiten oder Bestätigungstasten), `OK` (öffnen/bestätigen) und `Back` (zurück); das Löschen von MGM-Testlaufwerken (`60 16`) erfordert Bestätigung und kann nicht abgebrochen werden (~30 s).

## Pack-Hinweise

Werkbank-Tester für Fiskalspeicher (FN/FN-M) russischer Registrierkassen über UART – Identität, Fiskalstatus, Lebensdauerzähler und Verkabelungsplan auf dem Bildschirm.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/polarikus/flipper-zero_fn_tester)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/fn_test)
- [← Alle Pack-Apps](/de/apps/pack/)
