---
title: "NFC Comparator"
description: "Strumento per verificare se una carta NFC fisica corrisponde a una copia digitale salvata."
pack: extra
category: "NFC"
appid: "nfc_comparator"
lastUpdated: false
original: ["https://github.com/acegoal07/FlipperZero_NFC_Comparator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_comparator"]
---
# NFC Comparator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_comparator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Strumento per verificare se una carta NFC fisica corrisponde a una copia digitale salvata.

![Screenshot di NFC Comparator su Flipper Zero](/pack/screens/nfc_comparator.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | NFC |
| **Percorso SD** | `/ext/apps/NFC/nfc_comparator.fap` |
| **Autore** | acegoal07 |
| **Versione** | `2.3` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/acegoal07/FlipperZero_NFC_Comparator" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → NFC → NFC Comparator` e scegli `Compare Tools` o `Finder Tools`.
- Usa `Select NFC Card` per scegliere un file `.nfc` da `/ext/nfc`, poi avvia `Start Physical` (verifica UID, lunghezza UID, protocollo) o `Start Digital` (confronta anche i dati NFC).
- Usa `Finder Tools` per trovare i file `.nfc` salvati corrispondenti a una carta fisica scansionata oppure individuare duplicati digitali (incluse corrispondenze parziali con stesso UID e >80% dei dati uguali).
- Apri `Settings` per attivare/disattivare `Recursive Search` (attiva di default) per scansionare le sottocartelle di `/ext/nfc`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/acegoal07/FlipperZero_NFC_Comparator)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_comparator)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
