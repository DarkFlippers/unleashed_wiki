---
title: "RFID Fuzzer"
description: "Fuzzer per lettori RFID LF (125 kHz)."
pack: base
category: "RFID"
appid: "fuzzer_rfid"
lastUpdated: false
original: ["https://github.com/DarkFlippers/Multi_Fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer"]
---
# RFID Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fuzzer_rfid.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Fuzzer per lettori RFID LF (125 kHz).

![Screenshot di RFID Fuzzer su Flipper Zero](/pack/screens/fuzzer_rfid.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | RFID |
| **Percorso SD** | `/ext/apps/RFID/fuzzer_rfid.fap` |
| **Autore** | gid9798 xMasterX |
| **Versione** | `1.8` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/fuzzer_rfid) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/DarkFlippers/Multi_Fuzzer" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → RFID → RFID Fuzzer`; scegli un protocollo `125 kHz` (EM4100, HIDProx, PAC/Stanley, H10301, IoProxXSF, Paradox, Indala26, Viking, Pyramid, Keri, Jablotron, Electra, Idteck, Gallagher, Nexwatch).
- Scegli `Default Values`, `Load UIDs from file` (`.txt` in `/ext/rfidfuzzer`), `Load file` (iterazione byte chiave FlipperFormat) o `BFCustomer ID` (brute-force singolo byte).
- Regola Time Delay (`TD`) ed Emulation Time (`EmT`) tra `0.00`–`8.00s` (pressione breve `±0.01s`, prolungata `±0.10s`); pilota direttamente l'hardware RFID, quindi tempi troppo bassi possono impedire al lettore di rilevare il campo.

## Note del pacchetto

originale di Ganapati & xMasterX.

## Guida dettagliata

- [Leggi la guida wiki completa per questa app](/it/rfid/fuzzer)

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/DarkFlippers/Multi_Fuzzer)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/fuzzer_rfid)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
