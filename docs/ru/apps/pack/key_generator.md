---
title: "EM4100 Key generator"
description: "Генерирует списки ключей EM4100 из выбранного файла RFID-ключа для приложения RFID Fuzzer."
pack: extra
category: "RFID"
appid: "key_generator"
lastUpdated: false
original: ["https://github.com/Milk-Cool/fz-em4100-generator", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/fz-em4100-generator"]
---
# EM4100 Key generator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/key_generator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Генерирует списки ключей EM4100 из выбранного файла RFID-ключа для приложения RFID Fuzzer.

![Скриншот EM4100 Key generator на Flipper Zero](/pack/screens/key_generator.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | RFID |
| **Путь на SD** | `/ext/apps/RFID/key_generator.fap` |
| **Автор** | @Milk-Cool |
| **Версия** | `1.1` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/key_generator) |

## Как пользоваться

- Откройте `Apps → RFID → EM4100 Key generator` и выберите существующий файл ключа EM4100 `.rfid` из `/ext/lfrfid`.
- Сгенерируйте список производных ключей — он сохранится в `/ext/rfidfuzzer/generated.txt` для использования в приложении RFID Fuzzer.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Milk-Cool/fz-em4100-generator)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/fz-em4100-generator)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/key_generator)
- [← Все приложения паков](/ru/apps/pack/)
