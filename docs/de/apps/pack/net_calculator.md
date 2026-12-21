---
title: "Net Calculator"
description: "Offline-Subnetzrechner für IPv4-VLSM."
pack: extra
category: "Tools"
appid: "net_calculator"
lastUpdated: false
original: ["https://www.wolfror.com/products/netcalculator-for-flipper-zero", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/net_calculator"]
---
# Net Calculator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/net_calculator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Werkzeuge</span>
</div>

Offline-Subnetzrechner für IPv4-VLSM.

![Net Calculator-Screenshot auf dem Flipper Zero](/pack/screens/net_calculator.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Werkzeuge |
| **SD-Pfad** | `/ext/apps/Tools/net_calculator.fap` |
| **Autor** | WolfRor |
| **Version** | `1.0` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/net_calculator) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/WolfRorDev/Net-Calculator-for-Flipper-Zero" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Tools → Net Calculator` und lege die übergeordnete Netzwerk-`IP` (4 Dezimaloktette, automatisch auf Netzadresse normalisiert) und `Prefix` (`/8` bis `/30`) fest.
- Wähle `Add host request`, um bis zu 16 Subnetz-Hostanzahlen hinzuzufügen (automatisch absteigend sortiert mit Überlauferkennung).
- Öffne `Requests` (`Up`/`Down` zum Auswählen, `OK` zum Entfernen), um die Liste zu bearbeiten, oder lösche mit `Reset` alle Einträge.
- Wähle `Calculate`, um offline IPv4-VLSM-Netz-, erste/letzte nutzbare Host- und Broadcast-Adressen zu berechnen.

## Pack-Hinweise

IP-Subnetz-/Netzwerkrechner.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://www.wolfror.com/products/netcalculator-for-flipper-zero)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/net_calculator)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/net_calculator)
- [← Alle Pack-Apps](/de/apps/pack/)
