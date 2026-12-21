---
title: "Tesla Mod"
description: "Tesla-CAN-Bus-Toolkit — FSD-Regionssperre umgehen, Nag-Killer, BMS-Dashboard und mehr. Erfordert CAN-Add-on."
pack: extra
category: "GPIO"
appid: "tesla_mod"
lastUpdated: false
original: ["https://github.com/hypery11/flipper-tesla-fsd", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod"]
---
# Tesla Mod

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tesla_mod.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Tesla-CAN-Bus-Toolkit — FSD-Regionssperre umgehen, Nag-Killer, BMS-Dashboard und mehr. Erfordert CAN-Add-on.

![Tesla Mod-Screenshot auf dem Flipper Zero](/pack/screens/tesla_mod.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **SD-Pfad** | `/ext/apps/GPIO/tesla_mod.fap` |
| **Autor** | hypery11 |
| **Version** | `2.16.1` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/hypery11/flipper-tesla-fsd" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Stecke ein CAN-Add-on-Board auf Flipper-GPIO (`A4`, `A6`, `A7`, `B3`) und verbinde es mit dem Tesla-Fahrzeug-CAN-Bus (Model 3/Y/S/X).
- Öffne `Apps → GPIO → Tesla Mod` und wähle `HW3`, `HW4 (FSD V14)` oder Legacy (`HW1`/`HW2`) oder lass `0x398` die Hardware automatisch erkennen.
- Nutze das Live-BMS-Dashboard, Diagnosen, Nag-Killer, Fahrzeugschalter (`Hazard Lights`, `Auto Wipers Off`) oder `TLSSC Restore` (`0x331`).
- Hinweis: FSD-Funktionen erfordern eine aktive Tesla-FSD-Berechtigung (Nicht-FSD-Tools nicht), und CAN-Modifikationen bergen VIN-Sperrrisiken; Mitschnitte landen in `/ext/apps_data/tesla_mod/captures`.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/hypery11/flipper-tesla-fsd)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod)
- [← Alle Pack-Apps](/de/apps/pack/)
