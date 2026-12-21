---
title: "Mifare Fuzzer"
description: "Emula carte MIFARE Classic con vari UID per verificare come reagisce un lettore."
pack: extra
category: "NFC"
appid: "mifare_fuzzer"
lastUpdated: false
original: ["https://github.com/spheeere98/mifare_fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/mifare_fuzzer"]
---
# Mifare Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mifare_fuzzer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Emula carte MIFARE Classic con vari UID per verificare come reagisce un lettore.

![Screenshot di Mifare Fuzzer su Flipper Zero](/pack/screens/mifare_fuzzer.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | NFC |
| **Sottocartella** | `MIFARE` |
| **Percorso SD** | `/ext/apps/NFC/MIFARE/mifare_fuzzer.fap` |
| **Autore** | @spheeere98 @Sil333033 |
| **Versione** | `1.5` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/mifare_fuzzer) |

## Come usarla

- Apri `Apps → NFC → MIFARE → Mifare Fuzzer` e scegli `Classic 1k`, `Classic 4k`, `Ultralight` o `From file` (`.nfc` in `/ext/nfc`).
- Seleziona `Test Values`, `Random Values` o `Load UIDs from file` (elenchi `.txt` in `/ext/mifare_fuzzer`).
- Avvicina Flipper a un lettore per ciclare gli UID emulati e verificare come reagisce il lettore.

## Note del pacchetto

Corretto crash all'uscita. / Aggiornamento: porting alla nuova API NFC a cura di @Sil333033.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/spheeere98/mifare_fuzzer)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/mifare_fuzzer)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/mifare_fuzzer)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
