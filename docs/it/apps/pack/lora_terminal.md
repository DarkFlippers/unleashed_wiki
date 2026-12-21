---
title: "LoRA_Terminal"
description: "Invia e riceve messaggi tramite un modulo ricetrasmettitore LoRa UART esterno direttamente da Flipper Zero."
pack: extra
category: "GPIO"
appid: "lora_terminal"
lastUpdated: false
original: ["https://github.com/aafksab/LORA-Term", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/LORA_term"]
---
# LoRA_Terminal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lora_terminal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UART</span>
</div>

Invia e riceve messaggi tramite un modulo ricetrasmettitore LoRa UART esterno direttamente da Flipper Zero.

![Screenshot di LoRA_Terminal su Flipper Zero](/pack/screens/lora_terminal.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `UART` |
| **Percorso SD** | `/ext/apps/GPIO/UART/lora_terminal.fap` |
| **Autore** | aafksab |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/aafksab/LORA-Term" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega il modulo breakout UART LoRa ai GPIO di Flipper: `TX` (pin 13) → `RX` del modulo, `RX` (pin 14) → `TX` del modulo e `GND` (pin 8 o 18); evita di alimentare moduli da `3.3V` (pin 9) perché non supporta l'hot-plug.
- Apri `Apps → GPIO → UART → LoRA_Terminal` per impostare il baud rate, leggere log/output UART e inviare comandi di testo o rapidi.
- Usa la tastiera console dedicata per digitare i comandi; tieni premuti i tasti per accedere ai simboli extra.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/aafksab/LORA-Term)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/LORA_term)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
