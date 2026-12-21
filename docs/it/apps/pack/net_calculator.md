---
title: "Net Calculator"
description: "Calcolatore offline di sottoreti IPv4 VLSM."
pack: extra
category: "Tools"
appid: "net_calculator"
lastUpdated: false
original: ["https://www.wolfror.com/products/netcalculator-for-flipper-zero", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/net_calculator"]
---
# Net Calculator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/net_calculator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Strumenti</span>
</div>

Calcolatore offline di sottoreti IPv4 VLSM.

![Screenshot di Net Calculator su Flipper Zero](/pack/screens/net_calculator.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Strumenti |
| **Percorso SD** | `/ext/apps/Tools/net_calculator.fap` |
| **Autore** | WolfRor |
| **Versione** | `1.0` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/net_calculator) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/WolfRorDev/Net-Calculator-for-Flipper-Zero" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Tools → Net Calculator`, imposta l'`IP` della rete padre (4 ottetti decimali, normalizzati automaticamente all'indirizzo di rete) e il `Prefix` (da `/8` a `/30`).
- Seleziona `Add host request` per aggiungere fino a 16 richieste di host per sottorete (ordinate automaticamente dalla più grande alla più piccola con rilevamento overflow).
- Apri `Requests` (`Up`/`Down` per selezionare, `OK` per rimuovere) per modificare l'elenco, oppure scegli `Reset` per svuotare tutto.
- Seleziona `Calculate` per calcolare offline rete VLSM IPv4, primo/ultimo host utilizzabile e indirizzo di broadcast.

## Note del pacchetto

Calcolatore di sottoreti / reti IP.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://www.wolfror.com/products/netcalculator-for-flipper-zero)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/net_calculator)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/net_calculator)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
