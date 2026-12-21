---
title: "MagSpoof"
description: "Ermöglicht die drahtlose Übertragung von Magnetstreifendaten."
pack: extra
category: "GPIO"
appid: "magspoof"
lastUpdated: false
original: ["https://github.com/zacharyweiss/magspoof_flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper"]
---
# MagSpoof

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/magspoof.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Ermöglicht die drahtlose Übertragung von Magnetstreifendaten.

![MagSpoof-Screenshot auf dem Flipper Zero](/pack/screens/magspoof.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **SD-Pfad** | `/ext/apps/GPIO/magspoof.fap` |
| **Autor** | Zachary Weiss |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/magspoof) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/zacharyweiss/magspoof_flipper" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein MagSpoof-H-Brücken-/Spulen-TX-Board (z. B. Multi Pass, flipspoof, Electronic Cats Magspoof; nur Emulation, kein Lesen) mit den Standard-GPIOs `A7`, `A6`, `A4` (umbelegbar) und bei Bedarf `5V` (Pin 1).
- Der erste Start legt `/ext/apps_data/magspoof/` mit `.mag`-Beispielvorlagen an (liest auch `/ext/mag` oder `/ext/magspoof`); öffne `Apps → GPIO → MagSpoof`.
- Konfiguriere `Input pin`, `Output pin`, `TX via` (GPIO oder experimentelles internes RFID/NFC/RF/Piezo), `Clock`, `Track`, `Reverse`, `Repeat` und `Interpacket` und wähle anschließend `Emulate`.
- Positioniere die Ecke der Spule direkt über dem Lesekopf des Kartenlesers und probiere bei abgeschirmten Lesern leichte Winkel-/Tiefenänderungen aus.

## Pack-Hinweise

Lesemodus von hummusec – + GPIO- & Stromversorgungs-Fixes.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/zacharyweiss/magspoof_flipper)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/magspoof)
- [← Alle Pack-Apps](/de/apps/pack/)
