---
title: "Subghz Rolling Flaws"
description: "Ricevitore rolling code (versione 1.5), pensato per studiare le vulnerabilità dei sistemi rolling code."
pack: base
category: "Sub-GHz"
appid: "rolling_flaws"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/apps/rolling-flaws", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/rolling_flaws"]
---
# Subghz Rolling Flaws

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/rolling_flaws.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Ricevitore rolling code (versione 1.5), pensato per studiare le vulnerabilità dei sistemi rolling code.

![Screenshot di Subghz Rolling Flaws su Flipper Zero](/pack/screens/rolling_flaws.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | Sub-GHz |
| **Percorso SD** | `/ext/apps/Sub-GHz/rolling_flaws.fap` |
| **Autore** | CodeAllNight & jamisonderek |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/apps/rolling-flaws" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Sub-GHz → Subghz Rolling Flaws` (simulatore didattico di rolling-code) e apri `Config` per impostare `Frequency`, `Protocol`, `Replay attack`, `Window [next]` e `Window [future]`.
- Seleziona `Sync Remote` per associare un telecomando di test, poi usa `Receive Signals` per provare vulnerabilità Replay, Cloning, Window-Next, Future (2 codici adiacenti), Rollback, KGB ed ENC00 KeeLoq.
- Usa `Transmit Signal` o `Reset count to 0` tra uno scenario di studio e l'altro.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/apps/rolling-flaws)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/rolling_flaws)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
