---
title: "Xiaomi Filter Reset"
description: "Azzera o controlla il contatore della durata residua sui filtri NFC dei purificatori d'aria Xiaomi."
pack: extra
category: "NFC"
appid: "xiaomi_filter_reset"
lastUpdated: false
original: ["https://github.com/khmm12/flipper-xiaomi-filter-reset", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/xiaomi_filter_reset"]
---
# Xiaomi Filter Reset

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/xiaomi_filter_reset.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Azzera o controlla il contatore della durata residua sui filtri NFC dei purificatori d'aria Xiaomi.

![Screenshot di Xiaomi Filter Reset su Flipper Zero](/pack/screens/xiaomi_filter_reset.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | NFC |
| **Percorso SD** | `/ext/apps/NFC/xiaomi_filter_reset.fap` |
| **Autore** | khmm12 |
| **Versione** | `1.0` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/xiaomi_filter_reset) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/khmm12/flipper-xiaomi-filter-reset" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → NFC → Xiaomi Filter Reset` e scegli `Check filter life` o `Reset filter life`.
- Appoggia l'adesivo/dischetto NTAG213 del filtro (di solito sul bordo in cartone) ben piatto contro il retro di Flipper finché non compare `Done! Filter life restored to 100%`.
- L'app ricava automaticamente la password dall'UID del tag e azzera solo il contatore d'uso: pulisci o sostituisci il filtro fisico quando necessario.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/khmm12/flipper-xiaomi-filter-reset)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/xiaomi_filter_reset)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/xiaomi_filter_reset)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
