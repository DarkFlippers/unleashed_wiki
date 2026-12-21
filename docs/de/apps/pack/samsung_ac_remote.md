---
title: "Samsung (Full)"
description: "Infrarot-Fernbedienung für Klimaanlagen mit Samsung-Protokoll."
pack: extra
category: "Infrared"
appid: "samsung_ac_remote"
lastUpdated: false
original: ["https://github.com/dappermint/samsung-ac-remote-flipper-app", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/samsung_ac_remote"]
---
# Samsung (Full)

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/samsung_ac_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Infrarot / ACs</span>
</div>

Infrarot-Fernbedienung für Klimaanlagen mit Samsung-Protokoll.

![Samsung (Full)-Screenshot auf dem Flipper Zero](/pack/screens/samsung_ac_remote.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Infrarot |
| **Unterordner** | `ACs` |
| **SD-Pfad** | `/ext/apps/Infrared/ACs/samsung_ac_remote.fap` |
| **Autor** | xMasterX |
| **Version** | `1.0` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/samsung_ac_remote) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/dappermint/samsung-ac-remote-flipper-app" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Infrared → ACs → Samsung (Full)` und richte die Flipper-IR-LED auf eine Samsung-Klimaanlage.
- Steuere mit Steuerkreuz und `OK` `Power` (Ein/Aus), `Mode` (`cool`/`heat`/`dry`/`fan`/`auto`), `Temp +/-` (`16`–`30 °C`, im Lüftermodus gesperrt), `Fan` (`auto`/`low`/`med`/`high`) und vertikales `Swing`.
- Jeder Tastendruck sendet den vollständigen zustandsbehafteten Samsung-Klimaanlagen-Frame; der Zustand wird automatisch in `/ext/apps_data/samsung_ac_remote/state.txt` gespeichert.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/dappermint/samsung-ac-remote-flipper-app)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/samsung_ac_remote)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/samsung_ac_remote)
- [← Alle Pack-Apps](/de/apps/pack/)
