---
title: "DTMF Dolphin"
description: "Compositore DTMF (Dual-Tone Multi-Frequency), Bluebox e Redbox."
pack: base
category: "Tools"
appid: "dtmf_dolphin"
lastUpdated: false
original: ["https://github.com/litui/dtmf_dolphin", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dtmf_dolphin"]
---
# DTMF Dolphin

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dtmf_dolphin.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">Strumenti</span>
</div>

Compositore DTMF (Dual-Tone Multi-Frequency), Bluebox e Redbox.

![Screenshot di DTMF Dolphin su Flipper Zero](/pack/screens/dtmf_dolphin.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | Strumenti |
| **Percorso SD** | `/ext/apps/Tools/dtmf_dolphin.fap` |
| **Autore** | @litui & @xMasterX |
| **Versione** | `1.4` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/dtmf_dolphin) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/litui/dtmf_dolphin" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Tools → DTMF Dolphin` e scegli `Dialer`, `Bluebox`, `Redbox (US)`/`(UK)`/`(CA)` o `Misc`.
- Usa il D-pad e `OK` per riprodurre sequenze di toni dallo speaker di Flipper o dal pin GPIO `A6` (pin 3).
- Nota hardware: il tono `2600 Hz` risulta crescente di ~`33 Hz` per limiti di frequenza di campionamento, e il buzzer PWM di Flipper degrada la purezza sinusoidale, quindi i decoder DTMF più severi potrebbero non riconoscere l'audio dallo speaker.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/litui/dtmf_dolphin)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dtmf_dolphin)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/dtmf_dolphin)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
