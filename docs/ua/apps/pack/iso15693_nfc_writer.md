---
title: "ISO 15693-3 NFC Writer"
description: "Читання та запис блоків даних на високочастотні RFID/NFC-мітки стандарту ISO 15693-3 (NFC-V)."
pack: extra
category: "NFC"
appid: "iso15693_nfc_writer"
lastUpdated: false
original: ["https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iso15693_nfc_writer"]
---
# ISO 15693-3 NFC Writer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/iso15693_nfc_writer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Читання та запис блоків даних на високочастотні RFID/NFC-мітки стандарту ISO 15693-3 (NFC-V).

![Скриншот ISO 15693-3 NFC Writer на Flipper Zero](/pack/screens/iso15693_nfc_writer.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | NFC |
| **Шлях на SD** | `/ext/apps/NFC/iso15693_nfc_writer.fap` |
| **Автор** | ch4istO |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → NFC → ISO 15693-3 NFC Writer` і прикладіть мітку ISO 15693-3 / NFC-V (наприклад, `ICODE SLIX`) до задньої панелі Flipper.
- Задайте `Set Address` і `Set Data` (типово 4 байти) перед `Read/Write Single Block`, або використовуйте `Read Dump`, `Write Dump` і `FF to All Block` (дампи `.txt` зберігаються в `/ext/apps_data/ISO15693-3_Writer/`).
- Налаштуйте hex-значення через `Set AFI` / `Set DSFID` для запису системних ідентифікаторів або використовуйте `Lock Block`, `Lock All Blocks`, `Lock AFI` і `Lock DSFID` (усі операції блокування постійні й незворотні).

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iso15693_nfc_writer)
- [← Усі застосунки пакетів](/ua/apps/pack/)
