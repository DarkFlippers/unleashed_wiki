---
title: "SaFlip"
description: "Strumento SaFlip per il settore alberghiero (hospitality) su Flipper Zero."
pack: extra
category: "NFC"
appid: "saflip"
lastUpdated: false
original: ["https://github.com/aaronjamt/saflip", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/saflip"]
---
# SaFlip

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/saflip.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Strumento SaFlip per il settore alberghiero (hospitality) su Flipper Zero.

![Screenshot di SaFlip su Flipper Zero](/pack/screens/saflip.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | NFC |
| **Sottocartella** | `Access` |
| **Percorso SD** | `/ext/apps/NFC/Access/saflip.fap` |
| **Autore** | Aaronjamt |
| **Versione** | `0.1` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/aaronjamt/saflip" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → NFC → Access → SaFlip` per lavorare con credenziali e serrature MIFARE Classic (MFC) Saflok (`Read Card`, `Create` o file `.nfc` in `Saved`).
- Ispeziona o modifica dati Basic Access, chiavi variabili, UID (`Edit`, `Change UID`, `Info`) oppure leggi in tempo reale i log della serratura o della carta.
- Usa `Emulate`, `Write`, `Save` o `Save as NFC` (in `/ext/nfc`); nota che `Write` formatta automaticamente per la carta presentata (ignorando il tipo di carta in `Edit`/`Create`) e `Optional Function` delle chiavi variabili non è testata.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/aaronjamt/saflip)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/saflip)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
