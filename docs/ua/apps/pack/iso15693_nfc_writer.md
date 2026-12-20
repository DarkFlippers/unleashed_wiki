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

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | NFC |
| **Шлях на SD** | `/ext/apps/NFC/iso15693_nfc_writer.fap` |
| **Автор** | ch4istO |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

- Відкрийте `Apps → NFC → ISO 15693-3 NFC Writer` і прикладіть мітку ISO 15693-3 (NFC-V) до задньої частини Flipper.
- Використовуйте `Read Single Block`, `Read Dump`, `Write Single Block`, `Write Dump` або `FF to All Block` (`.txt`-файли в `/ext/apps_data/ISO15693-3_Writer`).
- Налаштовуйте `AFI`/`DSFID` або блокуйте блоки через `Lock Block`, `Lock All Blocks` і `Lock AFI` (блокування незворотне).

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iso15693_nfc_writer)
- [← Усі застосунки пакетів](/ua/apps/pack/)
