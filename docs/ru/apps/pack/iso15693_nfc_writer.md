---
title: "ISO 15693-3 NFC Writer"
description: "Чтение и запись блоков данных на высокочастотные RFID/NFC-метки ISO 15693-3 (NFC-V)."
pack: extra
category: "NFC"
appid: "iso15693_nfc_writer"
lastUpdated: false
original: ["https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iso15693_nfc_writer"]
---
# ISO 15693-3 NFC Writer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/iso15693_nfc_writer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Чтение и запись блоков данных на высокочастотные RFID/NFC-метки ISO 15693-3 (NFC-V).

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | NFC |
| **Путь на SD** | `/ext/apps/NFC/iso15693_nfc_writer.fap` |
| **Автор** | ch4istO |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Откройте `Apps → NFC → ISO 15693-3 NFC Writer` и приложите метку ISO 15693-3 (NFC-V) к задней стороне Flipper.
- Используйте `Read Single Block`, `Read Dump`, `Write Single Block`, `Write Dump` или `FF to All Block` (`.txt`-файлы в `/ext/apps_data/ISO15693-3_Writer`).
- Настройте `AFI`/`DSFID` или заблокируйте блоки через `Lock Block`, `Lock All Blocks` и `Lock AFI` (блокировка необратима).

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iso15693_nfc_writer)
- [← Все приложения паков](/ru/apps/pack/)
