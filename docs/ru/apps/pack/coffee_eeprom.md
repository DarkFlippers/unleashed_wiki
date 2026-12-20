---
title: "Coffee EEPROM"
description: "Чтение и редактирование микросхем EEPROM совместимых кофемашин через GPIO."
pack: extra
category: "GPIO"
appid: "coffee_eeprom"
lastUpdated: false
original: ["https://github.com/wh00hw/Coffee-EEPROM-FAP", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/coffee_eeprom"]
---
# Coffee EEPROM

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/coffee_eeprom.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Чтение и редактирование микросхем EEPROM совместимых кофемашин через GPIO.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Programmers` |
| **Путь на SD** | `/ext/apps/GPIO/Programmers/coffee_eeprom.fap` |
| **Автор** | wh00hw |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Подключите целевую микросхему EEPROM кофемашины к контактам I2C Flipper (`C0` SCL / `C1` SDA).
- Откройте `Apps → GPIO → Programmers → Coffee EEPROM`, чтобы считывать, изменять и записывать содержимое микросхемы.
- Дампы EEPROM `.bin` хранятся в `/ext/apps_data/coffee_eeprom/Dump`.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/wh00hw/Coffee-EEPROM-FAP)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/coffee_eeprom)
- [← Все приложения паков](/ru/apps/pack/)
