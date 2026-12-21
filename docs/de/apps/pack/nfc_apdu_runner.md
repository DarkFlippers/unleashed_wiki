---
title: "NFC APDU Runner"
description: "Führt APDU-Befehle aus Skriptdateien aus."
pack: extra
category: "NFC"
appid: "nfc_apdu_runner"
lastUpdated: false
original: ["https://github.com/SpenserCai/nfc_apdu_runner", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/nfc_apdu_runner"]
---
# NFC APDU Runner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_apdu_runner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Führt APDU-Befehle aus Skriptdateien aus.

![NFC APDU Runner-Screenshot auf dem Flipper Zero](/pack/screens/nfc_apdu_runner.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | NFC |
| **SD-Pfad** | `/ext/apps/NFC/nfc_apdu_runner.fap` |
| **Autor** | SpenserCai |
| **Version** | `0.3` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/nfc_apdu_runner) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/SpenserCai/nfc_apdu_runner" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Speichere `.apduscr`-Skriptdateien in `/ext/apps_data/nfc_apdu_runner` mit `Filetype: APDU Script`, `Version: 1`, `CardType: iso14443_4a` (oder `iso14443_4b`) und `Data: ["<HEX>", ...]`.
- Öffne `Apps → NFC → NFC APDU Runner`, wähle `Load Script` und halte die Ziel-ISO14443-4A/4B-Karte an die Rückseite des Flippers, um die Befehle auszuführen.
- Betrachte Live-APDU-Antworten auf dem Display und speichere Ergebnisse in `.apdures`-Dateien zur Template-/TLV-Dekodierung in der zugehörigen NARD-Web-Analyseplattform.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/SpenserCai/nfc_apdu_runner)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/nfc_apdu_runner)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/nfc_apdu_runner)
- [← Alle Pack-Apps](/de/apps/pack/)
