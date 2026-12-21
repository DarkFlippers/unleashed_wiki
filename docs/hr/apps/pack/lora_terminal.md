---
title: "LoRA_Terminal"
description: "Šaljite i primajte poruke putem vanjskog LoRa UART primopredajnika izravno s Flipper Zero."
pack: extra
category: "GPIO"
appid: "lora_terminal"
lastUpdated: false
original: ["https://github.com/aafksab/LORA-Term", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/LORA_term"]
---
# LoRA_Terminal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lora_terminal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UART</span>
</div>

Šaljite i primajte poruke putem vanjskog LoRa UART primopredajnika izravno s Flipper Zero.

![Snimka zaslona aplikacije LoRA_Terminal na Flipper Zero](/pack/screens/lora_terminal.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `UART` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/UART/lora_terminal.fap` |
| **Autor** | aafksab |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/aafksab/LORA-Term" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite LoRa UART modul na Flipper GPIO: `TX` (pin 13) → `RX` modula, `RX` (pin 14) → `TX` modula i `GND` (pin 8 ili 18); izbjegavajte napajanje modula s `3.3V` (pin 9) jer ne podržava spajanje pod naponom.
- Otvorite `Apps → GPIO → UART → LoRA_Terminal` za postavljanje brzine prijenosa, čitanje UART zapisa/izlaza naredbi te slanje tekstualnih ili brzih naredbi.
- Koristite prilagođenu konzolnu tipkovnicu za unos naredbi; držite tipke za pristup dodatnim simbolima.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/aafksab/LORA-Term)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/LORA_term)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
