---
title: "NFC Apdu Spy"
description: "Emuliert einen ISO14443-4A-Ausweis und protokolliert alle APDUs eines Smartphones."
pack: extra
category: "NFC"
appid: "nfc_apdu_spy"
lastUpdated: false
original: ["https://github.com/Menrix/NFC_Apdu_Spy", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_apdu_spy"]
---
# NFC Apdu Spy

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_apdu_spy.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Emuliert einen ISO14443-4A-Ausweis und protokolliert alle APDUs eines Smartphones.

![NFC Apdu Spy-Screenshot auf dem Flipper Zero](/pack/screens/nfc_apdu_spy.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | NFC |
| **SD-Pfad** | `/ext/apps/NFC/nfc_apdu_spy.fap` |
| **Autor** | Menrix (Don_Key_Moustache) |
| **Version** | `1.0.2` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/Menrix/NFC_Apdu_Spy" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → NFC → NFC Apdu Spy`, wähle ein `.txt`-Profil in `/ext/apps_data/nfc_apdu_spy/profiles` (oder nutze `Scan` an einem echten Tag zum Erstellen) und starte das Mitschneiden.
- Halte ein Smartphone oder Lesegerät an den Flipper, um den ISO14443-4A-/ISO-DEP-Tag zu emulieren und bidirektionale APDUs samt Antworten live anzuzeigen; speichere beim Beenden Zeitstempel-Logs als `.txt` in `/ext/apps_data/nfc_apdu_spy`.
- Steuerung: `Left`/`Right` oder langes `OK` wechseln zwischen 1-Bit- und Graustufenansicht, `Back` stoppt (mit Speicherabfrage) und langes `OK` in der Tag-Liste benennt Profile um oder löscht sie.
- Bearbeite Profil-`.txt`-Dateien mit `# Name`, `UID`, `ATQA`, `SAK`, `ATS` sowie `<APDU> <reply>`-Regeln (nutze `*` als Wildcard-Standardantwort).

## Pack-Hinweise

Emuliert ein ISO14443-4A-/ISO-DEP-Tag mit bearbeitbaren Profilen und protokolliert alle APDUs und Antworten live sowie unter `apps_data/nfc_apdu_spy`.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Menrix/NFC_Apdu_Spy)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_apdu_spy)
- [← Alle Pack-Apps](/de/apps/pack/)
