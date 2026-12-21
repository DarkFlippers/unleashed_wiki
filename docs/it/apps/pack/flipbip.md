---
title: "FlipBIP Crypto Wallet"
description: "Portafoglio hardware crypto per Flipper Zero."
pack: extra
category: "Tools"
appid: "flipbip"
lastUpdated: false
original: ["https://github.com/xtruan/FlipBIP", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipBIP"]
---
# FlipBIP Crypto Wallet

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipbip.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Strumenti / Crypto</span>
</div>

Portafoglio hardware crypto per Flipper Zero.

![Screenshot di FlipBIP Crypto Wallet su Flipper Zero](/pack/screens/flipbip.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Strumenti |
| **Sottocartella** | `Crypto` |
| **Percorso SD** | `/ext/apps/Tools/Crypto/flipbip.fap` |
| **Autore** | Struan Clark (xtruan) |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/flipbip) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/xtruan/FlipBIP" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Tools → Crypto → FlipBIP Crypto Wallet` per generare mnemonici BIP39 da `12`, `18` o `24` parole (configurabili nelle impostazioni) usando l'RNG hardware di Flipper.
- Deriva wallet HD offline per BTC (`m/44'/0'/0'/0` e SegWit BIP84 `m/84'/0'/0'/0` `bc1q...`), ETH (`m/44'/60'/0'/0`), DOGE (`m/44'/3'/0'/0`) e ZEC trasparente (`m/44'/133'/0'/0`).
- Deriva anche XMR compatibile Ledger (`m/44'/128'/0'/0`), mostrando seed da 25 parole, indirizzo primario, sub-indirizzi 1–5 e chiavi private spend/view.
- Gestisci i wallet salvati in `/ext/apps_data/flipbip`.
- Funziona al limite della RAM di Flipper: se l'avvio fallisce con `furi_check failed`, riprova semplicemente ad avviare l'app.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/xtruan/FlipBIP)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipBIP)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/flipbip)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
