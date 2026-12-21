---
title: "Sub-GHz Editor"
description: "Sub-GHz Editor: modifica preset di frequenza, frequenze personalizzate e codici chiave nei file Sub-GHz salvati."
pack: extra
category: "Sub-GHz"
appid: "subghz_editor"
lastUpdated: false
original: ["https://github.com/vazgen3201/flipper-subghz-editor", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/subghz_editor"]
---
# Sub-GHz Editor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_editor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Files</span>
</div>

Sub-GHz Editor: modifica preset di frequenza, frequenze personalizzate e codici chiave nei file Sub-GHz salvati.

![Screenshot di Sub-GHz Editor su Flipper Zero](/pack/screens/subghz_editor.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Sub-GHz |
| **Sottocartella** | `Files` |
| **Percorso SD** | `/ext/apps/Sub-GHz/Files/subghz_editor.fap` |
| **Autore** | Vazgen Grigoryan |
| **Versione** | `1.1` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/subghz_editor) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/vazgen3201/flipper-subghz-editor" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Sub-GHz → Files → Sub-GHz Editor` e seleziona `Open .sub File` da `/ext/subghz` (oppure apri un `.sub` direttamente dal File Manager).
- Ispeziona `Proto:`, scorri i preset di frequenza standard (`315`–`915 MHz`) o inserisci un valore personalizzato in Hz/MHz validato per le bande CC1101 (`300–348`, `387–464`, `779–928 MHz`).
- Modifica sul dispositivo il payload esadecimale `Key:` con validazione esadecimale in tempo reale.
- Seleziona `Save (Overwrite)` per aggiornare il file sul posto o `Save As Copy` per scrivere una copia separata `_edit.sub`.

## Note del pacchetto

Modifica preset di frequenza, frequenza personalizzata e codice esadecimale dei file .sub salvati, sovrascrivendoli o salvando una copia.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/vazgen3201/flipper-subghz-editor)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/subghz_editor)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/subghz_editor)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
