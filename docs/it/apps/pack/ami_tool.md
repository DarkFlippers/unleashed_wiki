---
title: "AmiTool"
description: "Toolkit NTAG215 per Flipper Zero pensato per lavorare con tag usati sulle console da gioco."
pack: extra
category: "NFC"
appid: "ami_tool"
lastUpdated: false
original: ["https://github.com/Firefox2100/ami-tool", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ami_tool"]
---
# AmiTool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ami_tool.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">NFC / Gaming</span>
</div>

Toolkit NTAG215 per Flipper Zero pensato per lavorare con tag usati sulle console da gioco.

![Screenshot di AmiTool su Flipper Zero](/pack/screens/ami_tool.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | NFC |
| **Sottocartella** | `Gaming` |
| **Percorso SD** | `/ext/apps/NFC/Gaming/ami_tool.fap` |
| **Autore** | Firefox2100 |
| **Versione** | `0.3.0` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/Firefox2100/ami-tool" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → NFC → Gaming → AmiTool` e scegli `Read`, `Generate` (`Select by Name` o `Select by Games`) oppure `Blank Tag Emulation`.
- Copia il tuo file `key_retail.bin` in `/ext/apps_data/ami_tool` per abilitare la generazione di personaggi e la randomizzazione `Change UID` (non incluso).
- Da un tag caricato scegli `Emulate`, `Write to Tag` (`NTAG215` vergine), `Change UID`, `Usage Info` o `Save to Storage` come `.nfc`; i tag generati sono inizialmente vuoti senza dati proprietario/gioco.
- Tieni il retro di Flipper appoggiato al lettore della console o al tag fisico durante emulazione e scrittura, ed esegui prima il backup dei tag importanti.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/Firefox2100/ami-tool)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ami_tool)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
