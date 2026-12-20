---
title: "MagSpoof"
description: "Permette la trasmissione wireless dei dati di bande magnetiche."
pack: extra
category: "GPIO"
appid: "magspoof"
lastUpdated: false
original: ["https://github.com/zacharyweiss/magspoof_flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper"]
---
# MagSpoof

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/magspoof.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Permette la trasmissione wireless dei dati di bande magnetiche.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Percorso SD** | `/ext/apps/GPIO/magspoof.fap` |
| **Autore** | Zachary Weiss |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/magspoof) |

## Come usarla

- Collega la bobina/driver di trasmissione MagSpoof (o un lettore) ai pin GPIO configurabili di Flipper e a 5V (pin 1) secondo necessità.
- Posiziona i file delle tracce magnetiche in `/ext/mag` o `/ext/magspoof`, poi apri `Apps → GPIO → MagSpoof`.
- Configura `Input pin`, `Output pin`, `TX via`, `Clock`, `Track`, `Reverse`, `Repeat` e `Interpacket`, quindi scegli `Emulate`.

## Note del pacchetto

Modalità lettura di hummusec + correzioni GPIO e alimentazione.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/zacharyweiss/magspoof_flipper)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/magspoof)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
