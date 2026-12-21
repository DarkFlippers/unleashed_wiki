---
title: "FlipCrypt"
description: "Šifrirajte, dešifrirajte i izračunavajte sažetke (hash) teksta pomoću širokog spektra klasičnih i modernih kriptografskih alata."
pack: extra
category: "Tools"
appid: "flip_crypt"
lastUpdated: false
original: ["https://github.com/Tyl3rA/FlipCrypt", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipcrypt"]
---
# FlipCrypt

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flip_crypt.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Alati / Crypto</span>
</div>

Šifrirajte, dešifrirajte i izračunavajte sažetke (hash) teksta pomoću širokog spektra klasičnih i modernih kriptografskih alata.

![Snimka zaslona aplikacije FlipCrypt na Flipper Zero](/pack/screens/flip_crypt.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Alati |
| **Podmapa** | `Crypto` |
| **Putanja na SD kartici** | `/ext/apps/Tools/Crypto/flip_crypt.fap` |
| **Autor** | @Tyl3rA |
| **Verzija** | `0.7` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/Tyl3rA/FlipCrypt" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Tools → Crypto → FlipCrypt` i odaberite `Ciphers`, `Hashes`, `Other`, `Decode Text` ili `Learn`.
- Uključuje 20 šifri (AES-128, 3DES, Blowfish, Vigenère, Caesar, ROT-13 itd.), 10 sažetaka (SHA-1/224/256/384/512, BLAKE-2s, MurmurHash3) i kodiranja Base16/32/58/64.
- Na zaslonu rezultata spremite `.txt` izlaze u `/ext/apps_data/flip_crypt/saved/`, emulirajte putem NFC-a (`NTAG215`) ili prikažite QR kod (opcije ovise o duljini izlaza i slobodnom RAM-u).
- Odspojite `qFlipper` prije generiranja QR kodova kako biste izbjegli rušenje zbog manjka memorije i nemojte se oslanjati na izlaze za sigurnosno kritično šifriranje.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/Tyl3rA/FlipCrypt)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipcrypt)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
