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

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Testers` |
| **SD-Pfad** | `/ext/apps/GPIO/Testers/fn_test.fap` |
| **Autor** | Igor Danilov |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/fn_test) |

## Verwendung

- Öffne `Apps → GPIO → Testers → FN Tester` und folge dem Anschlussplan auf dem Display, um ein FN-/FN-M-Fiskalmodul über UART (`TX` 13 / `RX` 14) oder LPUART (`C0`/`C1`) anzuschließen.
- Prüfe Gerätekennung, Fiskalstatus und Lebensdauerzähler auf dem Display; Einstellungen werden in `/ext/apps_data/fn_test/settings.txt` gespeichert.

## Pack-Hinweise

Werkbank-Tester für Fiskalspeicher (FN/FN-M) russischer Registrierkassen über UART – Identität, Fiskalstatus, Lebensdauerzähler und Verkabelungsplan auf dem Bildschirm.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/polarikus/flipper-zero_fn_tester)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/fn_test)
- [← Alle Pack-Apps](/de/apps/pack/)
