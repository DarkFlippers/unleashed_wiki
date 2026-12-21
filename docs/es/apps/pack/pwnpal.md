---
title: "Pwnpal"
description: "Un pwnagotchi completo en tu Flipper + ESP32: entabla amistad con otros pwnagotchis por pwngrid, captura handshakes WPA/WPA2 y PMKIDs, descubre SSIDs ocultos, realiza wardriving con GPS y desarrolla su propia personalidad. Solo para uso autorizado; captura y deauth vienen desactivados tras una confirmación de consentimiento."
pack: extra
category: "GPIO"
appid: "pwnpal"
lastUpdated: false
original: ["https://github.com/mrq1911/pwnpal", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pwnpal"]
---
# Pwnpal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pwnpal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Un pwnagotchi completo en tu Flipper + ESP32: entabla amistad con otros pwnagotchis por pwngrid, captura handshakes WPA/WPA2 y PMKIDs, descubre SSIDs ocultos, realiza wardriving con GPS y desarrolla su propia personalidad. Solo para uso autorizado; captura y deauth vienen desactivados tras una confirmación de consentimiento.

![Captura de pantalla de Pwnpal en Flipper Zero](/pack/screens/pwnpal.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `ESP32` |
| **Ruta en SD** | `/ext/apps/GPIO/ESP32/pwnpal.fap` |
| **Autor** | mrq1911 |
| **Versión** | `3.0.1` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/mrq1911/pwnpal" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta una placa Wi-Fi ESP32 flasheada con el fork Marauder de pwnpal (p. ej. Feberis Pro o ESP32/S2/S3 compatible) por UART (`TX` 13 / `RX` 14) y `5V` (pin 1).
- Abre `Apps → GPIO → ESP32 → Pwnpal` para emitir/rastrear pares pwngrid, explorar APs con barras de señal y QR de mapa, y elegir los modos `Wardrive` (solo PMKID), `Roam`, `Siege` o `Auto`.
- La asociación voluntaria (PMKID), deauth dirigido (handshakes) y revelado de ESSID ocultos requieren confirmación previa (solo uso autorizado); activa el ciclo de trabajo de ahorro de batería si hace falta.
- Las capturas se guardan en `/ext/apps_data/pwnpal/` como archivos `.pcap` por BSSID (listos para hashcat `-m 22000`) y registros GPS `wardrive.csv` compatibles con WiGLE.

## Notas del paquete

Un pwnagotchi completo en Flipper + ESP32: entabla amistad con otros pwnagotchis por pwngrid, captura handshakes WPA/WPA2 y PMKIDs, descubre SSIDs ocultos y hace wardriving con GPS.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/mrq1911/pwnpal)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pwnpal)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
