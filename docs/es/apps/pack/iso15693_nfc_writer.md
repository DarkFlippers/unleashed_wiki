---
title: "ISO 15693-3 NFC Writer"
description: "Lee y escribe bloques de datos en etiquetas RFID/NFC de alta frecuencia ISO 15693-3 (NFC-V)."
pack: extra
category: "NFC"
appid: "iso15693_nfc_writer"
lastUpdated: false
original: ["https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iso15693_nfc_writer"]
---
# ISO 15693-3 NFC Writer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/iso15693_nfc_writer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Lee y escribe bloques de datos en etiquetas RFID/NFC de alta frecuencia ISO 15693-3 (NFC-V).

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | NFC |
| **Ruta en SD** | `/ext/apps/NFC/iso15693_nfc_writer.fap` |
| **Autor** | ch4istO |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

- Abre `Apps → NFC → ISO 15693-3 NFC Writer` y acerca una etiqueta ISO 15693-3 (NFC-V) a la parte trasera del Flipper.
- Usa `Read Single Block`, `Read Dump`, `Write Single Block`, `Write Dump` o `FF to All Block` (archivos `.txt` en `/ext/apps_data/ISO15693-3_Writer`).
- Configura `AFI`/`DSFID` o bloquea bloques mediante `Lock Block`, `Lock All Blocks` y `Lock AFI` (el bloqueo es irreversible).

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iso15693_nfc_writer)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
