---
title: "[W5500] Ethernet"
description: "Testa la connessione Ethernet con un modulo W5500 e Flipper Zero."
pack: extra
category: "GPIO"
appid: "eth_troubleshooter"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/eth_troubleshooter"]
---
# [W5500] Ethernet

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/eth_troubleshooter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Testa la connessione Ethernet con un modulo W5500 e Flipper Zero.

![Screenshot di [W5500] Ethernet su Flipper Zero](/pack/screens/eth_troubleshooter.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Testers` |
| **Percorso SD** | `/ext/apps/GPIO/Testers/eth_troubleshooter.fap` |
| **Autore** | @karasevia & @arag0re & @xMasterX |
| **Versione** | `1.2` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/eth_troubleshooter) |

## Come usarla

- Collega un modulo W5500 Lite ai GPIO: MOSI→`A7`(2), MISO→`A6`(3), CS→`A4`(4), SCK→`B3`(5), RST→`C3`(7), 3V3→pin 9, GND→pin 8/11.
- Collega un cavo RJ45 e apri `Apps → GPIO → Testers → [W5500] Ethernet` per impostare il MAC, richiedere un IP DHCP ed eseguire ping sugli host.
- Configurazione e log vengono salvati come file `.txt` in `/ext/apps_data/eth_troubleshooter/`.

## Note del pacchetto

con correzioni di arag0re (ulteriori dettagli nel ReadMe) + correzioni SPI e UI di @xMasterX.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/xMasterX/all-the-plugins)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/eth_troubleshooter)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/eth_troubleshooter)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
