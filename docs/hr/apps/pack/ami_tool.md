---
title: "AmiTool"
description: "Skup alata za NTAG215 oznake na Flipper Zero namijenjen oznakama za igraće konzole."
pack: extra
category: "NFC"
appid: "ami_tool"
lastUpdated: false
original: ["https://github.com/Firefox2100/ami-tool", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ami_tool"]
---
# AmiTool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ami_tool.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">NFC / Gaming</span>
</div>

Skup alata za NTAG215 oznake na Flipper Zero namijenjen oznakama za igraće konzole.

![Snimka zaslona aplikacije AmiTool na Flipper Zero](/pack/screens/ami_tool.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | NFC |
| **Podmapa** | `Gaming` |
| **Putanja na SD kartici** | `/ext/apps/NFC/Gaming/ami_tool.fap` |
| **Autor** | Firefox2100 |
| **Verzija** | `0.3.0` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/Firefox2100/ami-tool" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → NFC → Gaming → AmiTool` i odaberite `Read`, `Generate` (`Select by Name` ili `Select by Games`) ili `Blank Tag Emulation`.
- Postavite vlastitu datoteku `key_retail.bin` u `/ext/apps_data/ami_tool` kako biste omogućili generiranje likova i nasumičnu promjenu UID-a putem `Change UID` (nije uključena u paket).
- Iz učitane oznake odaberite `Emulate`, `Write to Tag` (prazan `NTAG215`), `Change UID`, `Usage Info` ili `Save to Storage` kao `.nfc`; generirane oznake počinju prazne bez podataka o vlasniku ili igri.
- Držite stražnju stranu Flippera uz čitač konzole ili fizičku oznaku tijekom emulacije ili pisanja te prethodno napravite sigurnosnu kopiju važnih oznaka.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/Firefox2100/ami-tool)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ami_tool)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
