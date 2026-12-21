---
title: "FlipCrypt"
description: "Cifra, decifra e calcola hash di testi con un'ampia raccolta di strumenti crittografici classici e moderni."
pack: extra
category: "Tools"
appid: "flip_crypt"
lastUpdated: false
original: ["https://github.com/Tyl3rA/FlipCrypt", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipcrypt"]
---
# FlipCrypt

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flip_crypt.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Strumenti / Crypto</span>
</div>

Cifra, decifra e calcola hash di testi con un'ampia raccolta di strumenti crittografici classici e moderni.

![Screenshot di FlipCrypt su Flipper Zero](/pack/screens/flip_crypt.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Strumenti |
| **Sottocartella** | `Crypto` |
| **Percorso SD** | `/ext/apps/Tools/Crypto/flip_crypt.fap` |
| **Autore** | @Tyl3rA |
| **Versione** | `0.7` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/Tyl3rA/FlipCrypt" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Tools → Crypto → FlipCrypt` e scegli `Ciphers`, `Hashes`, `Other`, `Decode Text` o `Learn`.
- Include 20 cifrari (AES-128, 3DES, Blowfish, Vigenère, Cesare, ROT-13, ecc.), 10 hash (SHA-1/224/256/384/512, BLAKE-2s, MurmurHash3) e codifiche Base16/32/58/64.
- Nella schermata di output salva i risultati `.txt` in `/ext/apps_data/flip_crypt/saved/`, emula via NFC (`NTAG215`) o mostra un codice QR (opzioni in base alla lunghezza dell'output e alla RAM libera).
- Scollega `qFlipper` prima di generare codici QR per evitare crash per esaurimento RAM e non affidarti agli output per cifratura critica per la sicurezza.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/Tyl3rA/FlipCrypt)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipcrypt)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
