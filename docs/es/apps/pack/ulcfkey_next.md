---
title: "ULCFKey (Next)"
description: "Descifra tarjetas ULC falsificadas."
pack: extra
category: "NFC"
appid: "ulcfkey_next"
lastUpdated: false
original: ["https://github.com/noproto", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ulcfkey_next"]
---
# ULCFKey (Next)

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ulcfkey_next.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Descifra tarjetas ULC falsificadas.

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | NFC |
| **Subcarpeta** | `MIFARE` |
| **Ruta en SD** | `/ext/apps/NFC/MIFARE/ulcfkey_next.fap` |
| **Autor** | noproto |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

- Abre `Apps → NFC → MIFARE → ULCFKey (Next)` y acerca una etiqueta MIFARE Ultralight C falsificada a la antena NFC del Flipper Zero.
- Usa archivos `.nfc` en `/ext/nfc`; las claves recuperadas y los registros se guardan en `/ext/nfc/assets/mf_ultralight_c_dict_user.nfc` y `/ext/nfc/.ulcfkey.log`.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/noproto)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ulcfkey_next)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
