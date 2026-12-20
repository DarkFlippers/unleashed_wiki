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

- Conecta una placa ESP32 compatible por UART (`TX` 13 / `RX` 14) y 5V (pin 1).
- Abre `Apps → GPIO → ESP32 → Pwnpal` para escanear puntos de acceso, interactuar con nodos pwngrid y registrar sesiones de wardriving con GPS.
- La captura de handshakes/PMKID y el deauth permanecen desactivados tras un aviso de consentimiento (solo uso autorizado); los `.pcap` y registros CSV se guardan en `/ext/apps_data/pwnpal/`.

## Notas del paquete

Un pwnagotchi completo en Flipper + ESP32: entabla amistad con otros pwnagotchis por pwngrid, captura handshakes WPA/WPA2 y PMKIDs, descubre SSIDs ocultos y hace wardriving con GPS.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/mrq1911/pwnpal)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pwnpal)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
