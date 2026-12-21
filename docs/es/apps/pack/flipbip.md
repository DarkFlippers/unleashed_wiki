---
title: "FlipBIP Crypto Wallet"
description: "Monedero de criptomonedas para Flipper."
pack: extra
category: "Tools"
appid: "flipbip"
lastUpdated: false
original: ["https://github.com/xtruan/FlipBIP", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipBIP"]
---
# FlipBIP Crypto Wallet

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipbip.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">Herramientas / Crypto</span>
</div>

Monedero de criptomonedas para Flipper.

![Captura de pantalla de FlipBIP Crypto Wallet en Flipper Zero](/pack/screens/flipbip.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | Herramientas |
| **Subcarpeta** | `Crypto` |
| **Ruta en SD** | `/ext/apps/Tools/Crypto/flipbip.fap` |
| **Autor** | Struan Clark (xtruan) |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/flipbip) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/xtruan/FlipBIP" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Tools → Crypto → FlipBIP Crypto Wallet` para generar frases mnemotécnicas BIP39 de `12`, `18` o `24` palabras (configuradas en ajustes) usando el RNG por hardware del Flipper.
- Deriva carteras HD sin conexión para BTC (`m/44'/0'/0'/0` y SegWit BIP84 `m/84'/0'/0'/0` `bc1q...`), ETH (`m/44'/60'/0'/0`), DOGE (`m/44'/3'/0'/0`) y ZEC transparente (`m/44'/133'/0'/0`).
- También deriva XMR compatible con Ledger (`m/44'/128'/0'/0`), mostrando la semilla de 25 palabras, dirección principal, subdirecciones 1–5 y claves privadas de gasto/vista.
- Gestiona las entradas de cartera guardadas en `/ext/apps_data/flipbip`.
- Funciona cerca del límite de RAM del Flipper: si el inicio falla con `furi_check failed`, simplemente vuelve a abrir la aplicación.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/xtruan/FlipBIP)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipBIP)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/flipbip)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
