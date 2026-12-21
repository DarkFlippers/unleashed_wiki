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

![Скриншот Coffee EEPROM на Flipper Zero](/pack/screens/coffee_eeprom.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Programmers` |
| **Путь на SD** | `/ext/apps/GPIO/Programmers/coffee_eeprom.fap` |
| **Автор** | wh00hw |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/wh00hw/Coffee-EEPROM-FAP" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите EEPROM кофемашины к GPIO Flipper: `SDA` → контакт 15 (`C1`), `SCL` → контакт 16 (`C0`), `VCC` (`3.3V`) → контакт 9, `GND` → контакт 18, добавив два подтягивающих резистора `4.7kΩ` (`SDA`→`VCC` и `SCL`→`VCC`).
- Откройте `Apps → GPIO → Programmers → Coffee EEPROM`, чтобы сразу считать текущий баланс кредитов.
- Управление: нажмите `Left` для загрузки дампа `.bin` с карты, `Right` для сохранения дампа EEPROM `.bin` в `/ext/apps_data/coffee_eeprom/Dump` и удерживайте `OK` для входа в редактор кредитов.
- В редакторе кредитов перемещайте курсор по разрядам кнопками `Left`/`Right` и задавайте значение (`0.01`–`655.35`) кнопками `Up`/`Down`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/wh00hw/Coffee-EEPROM-FAP)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/coffee_eeprom)
- [← Все приложения паков](/ru/apps/pack/)
