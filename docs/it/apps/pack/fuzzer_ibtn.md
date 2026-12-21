---
title: "iButton Fuzzer"
description: "Fuzzer per lettori iButton."
pack: base
category: "iButton"
appid: "fuzzer_ibtn"
lastUpdated: false
original: ["https://github.com/DarkFlippers/Multi_Fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer"]
---
# iButton Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fuzzer_ibtn.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">iButton</span>
</div>

Fuzzer per lettori iButton.

![Screenshot di iButton Fuzzer su Flipper Zero](/pack/screens/fuzzer_ibtn.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | iButton |
| **Percorso SD** | `/ext/apps/iButton/fuzzer_ibtn.fap` |
| **Autore** | gid9798 xMasterX |
| **Versione** | `1.8` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/fuzzer_ibtn) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/DarkFlippers/Multi_Fuzzer" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → iButton → iButton Fuzzer` e scegli un protocollo (`DS1990` Dallas, `Metakom` o `Cyfral`).
- Seleziona la modalità di attacco: `Default Values` (lista integrata), `Load UIDs from file` (`.txt` personalizzato in `/ext/ibtnfuzzer`), `Load file` (iterazione byte chiave FlipperFormat) o `BFCustomer ID` (brute-force singolo byte).
- Regola Time Delay (`TD`) ed Emulation Time (`EmT`) da `0.00` a `8.00s` (pressione breve `±0.01s`, prolungata `±0.10s`; `0.00` usa il ritardo minimo non nullo) mantenendo i contatti sul lettore.

## Note del pacchetto

originale di xMasterX.

## Guida dettagliata

- [Leggi la guida wiki completa per questa app](/it/ibutton/fuzzer)

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/DarkFlippers/Multi_Fuzzer)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/fuzzer_ibtn)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
