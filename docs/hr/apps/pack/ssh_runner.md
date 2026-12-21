---
title: "SSH Runner"
description: "Pokreće SSH naredbe i skripte sa SD kartice putem dodatne ploče ESP32-S3 + W5500 (LAN/Wi-Fi)."
pack: extra
category: "GPIO"
appid: "ssh_runner"
lastUpdated: false
original: ["https://scx.tw/links", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner"]
---
# SSH Runner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ssh_runner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Pokreće SSH naredbe i skripte sa SD kartice putem dodatne ploče ESP32-S3 + W5500 (LAN/Wi-Fi).

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `ESP32` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/ESP32/ssh_runner.fap` |
| **Autor** | SeanChangX |
| **Verzija** | `0.3` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/SeanChangX/flipper-ssh-runner" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite ESP32-S3 + W5500 dodatak (ili Waveshare ESP32-S3-ETH) s firmverom SSH Runner putem UART-a (`TX` pin 13 / `RX` pin 14).
- Otvorite `Apps → GPIO → ESP32 → SSH Runner` i postavite Ethernet ili 2.4 GHz Wi-Fi (`Transport`, DHCP/statički), `Auth` i provjeru `Host Key` (`prompt`/`strict`/`off`).
- Autentificirajte se lozinkom ili Ed25519/ECDSA/RSA ključevima (generiranim na uređaju ili sa SD kartice) te pokrećite jednokratne naredbe, spremljene naredbe ili skripte sa SD kartice.
- Pohranite `.conf` profile domaćina i skripte u `/ext/apps_data/ssh_runner` (ili ih uredite putem USB pratećeg alata `sshrunner`); pokrenite `Link Test 1 MiB` za provjeru propusnosti.

## Napomene paketa

SSH klijent putem LAN-a ili 2,4 GHz Wi-Fi veze preko dodatne ploče ESP32-S3 + W5500 — spremljeni poslužitelji, autentifikacija ključem/lozinkom, prikvačivanje ključa poslužitelja i skripte sa SD kartice.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://scx.tw/links)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
