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

![Скриншот ISO 15693-3 NFC Writer на Flipper Zero](/pack/screens/iso15693_nfc_writer.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | NFC |
| **Путь на SD** | `/ext/apps/NFC/iso15693_nfc_writer.fap` |
| **Автор** | ch4istO |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → NFC → ISO 15693-3 NFC Writer` и приложите метку ISO 15693-3 / NFC-V (например, `ICODE SLIX`) к задней стороне Flipper.
- Задайте `Set Address` и `Set Data` (по умолчанию 4 байта) перед `Read/Write Single Block` или используйте `Read Dump`, `Write Dump` и `FF to All Block` (дампы `.txt` в `/ext/apps_data/ISO15693-3_Writer/`).
- Задавайте hex-значения через `Set AFI` / `Set DSFID` для записи системных идентификаторов или используйте `Lock Block`, `Lock All Blocks`, `Lock AFI` и `Lock DSFID` (все операции блокировки необратимы).

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iso15693_nfc_writer)
- [← Все приложения паков](/ru/apps/pack/)
