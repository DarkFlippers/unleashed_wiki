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

![Captura de pantalla de ISO 15693-3 NFC Writer en Flipper Zero](/pack/screens/iso15693_nfc_writer.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | NFC |
| **Ruta en SD** | `/ext/apps/NFC/iso15693_nfc_writer.fap` |
| **Autor** | ch4istO |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → NFC → ISO 15693-3 NFC Writer` y apoya una etiqueta ISO 15693-3 / NFC-V (p. ej., `ICODE SLIX`) en la parte trasera del Flipper.
- Ajusta `Set Address` y `Set Data` (4 bytes por defecto) antes de `Read/Write Single Block`, o usa `Read Dump`, `Write Dump` y `FF to All Block` (volcados `.txt` en `/ext/apps_data/ISO15693-3_Writer/`).
- Configura valores hexadecimales mediante `Set AFI` / `Set DSFID` para escribir identificadores del sistema, o usa `Lock Block`, `Lock All Blocks`, `Lock AFI` y `Lock DSFID` (todas las operaciones de bloqueo son permanentes e irreversibles).

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iso15693_nfc_writer)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
