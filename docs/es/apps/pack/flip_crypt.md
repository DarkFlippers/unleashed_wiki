---
title: "FlipCrypt"
description: "Cifra, descifra y calcula hashes de texto con una amplia variedad de herramientas criptográficas clásicas y modernas."
pack: extra
category: "Tools"
appid: "flip_crypt"
lastUpdated: false
original: ["https://github.com/Tyl3rA/FlipCrypt", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipcrypt"]
---
# FlipCrypt

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flip_crypt.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Herramientas / Crypto</span>
</div>

Cifra, descifra y calcula hashes de texto con una amplia variedad de herramientas criptográficas clásicas y modernas.

![Captura de pantalla de FlipCrypt en Flipper Zero](/pack/screens/flip_crypt.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Herramientas |
| **Subcarpeta** | `Crypto` |
| **Ruta en SD** | `/ext/apps/Tools/Crypto/flip_crypt.fap` |
| **Autor** | @Tyl3rA |
| **Versión** | `0.7` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/Tyl3rA/FlipCrypt" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Tools → Crypto → FlipCrypt` y elige `Ciphers`, `Hashes`, `Other`, `Decode Text` o `Learn`.
- Incluye 20 cifrados (AES-128, 3DES, Blowfish, Vigenère, César, ROT-13, etc.), 10 hashes (SHA-1/224/256/384/512, BLAKE-2s, MurmurHash3) y codificaciones Base16/32/58/64.
- En la pantalla de salida, guarda resultados `.txt` en `/ext/apps_data/flip_crypt/saved/`, emula por NFC (`NTAG215`) o muestra un código QR (las opciones dependen de la longitud de salida y la RAM libre).
- Desconecta `qFlipper` antes de generar códigos QR para evitar cierres por falta de memoria y no dependas de sus salidas para cifrado crítico de seguridad.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Tyl3rA/FlipCrypt)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipcrypt)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
