---
title: "Pokemon Trade Tool"
description: "Scambio Pokémon da Flipper Zero a Game Boy; supporta i giochi non giapponesi di Generazione I e II."
pack: extra
category: "GPIO"
appid: "pokemon"
lastUpdated: false
original: ["https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gb-pokemon-trading"]
---
# Pokemon Trade Tool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pokemon.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Scambio Pokémon da Flipper Zero a Game Boy; supporta i giochi non giapponesi di Generazione I e II.

![Screenshot di Pokemon Trade Tool su Flipper Zero](/pack/screens/pokemon.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Percorso SD** | `/ext/apps/GPIO/pokemon.fap` |
| **Autore** | Kris Bahnsen, Esteban Fuentealba, ProteanReverie, Darryn Cull |
| **Versione** | `[2, 3]` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/pokemon) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un cavo link Game Boy Color (o un modulo GB Link) ai GPIO di Flipper e assegna `SI`/`SO` in `Select EXT Pinout`.
- Apri `Apps → GPIO → Pokemon Trade Tool` e seleziona `Gen I (R/B/Y non-JPN)` o `Gen II (G/S/C non-JPN)`: NON scambiare con cartucce giapponesi, perché rischia di corrompere o cancellare i salvataggi.
- Personalizza Pokémon, soprannome, livello, mosse, EV/IV, nome/ID allenatore, tipi Gen I oppure strumento tenuto, cromatico, genere, Pokérus e forma Unown di Gen II.
- Avvia `Trade PKMN` (i Pokémon scambiati restano nella memoria di Flipper così puoi uscire, modificarli e riscambiarli) oppure usa `Reset Connection` per riavviare il collegamento.

## Note del pacchetto

Aggiornamenti di R4g3D.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gb-pokemon-trading)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/pokemon)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
