---
title: "UHF Expansion"
description: "Считыватель инвентаризации UHF RFID через GPIO UART."
pack: extra
category: "GPIO"
appid: "uhf_expansion"
lastUpdated: false
original: ["https://github.com/mtoolstec/fz-uhf-expansion", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion"]
---
# UHF Expansion

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uhf_expansion.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Считыватель инвентаризации UHF RFID через GPIO UART.

![Скриншот UHF Expansion на Flipper Zero](/pack/screens/uhf_expansion.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `UHF` |
| **Путь на SD** | `/ext/apps/GPIO/UHF/uhf_expansion.fap` |
| **Автор** | MTools Tec |
| **Версия** | `1.9` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/uhf_expansion) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/mtoolstec/fz-uhf-expansion" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите модуль MTools UHF по USART (115200 бод): `pin 13` (`TX`)→`RX`, `pin 14` (`RX`)→`TX`, `pin 16` (`C0`)→активный-низкий `RST`, `3.3V`→`VCC`, `pin 18` (`GND`)→`GND`.
- Откройте `Apps → GPIO → UHF → UHF Expansion` для `Inventory Scan` (включая метки без EPC по TID), `TID Decoder`, `EPC Fuzzing` и `EPC ASCII` (редактор 12-символьного 96-битного EPC).
- Используйте `EPC Filter` для поиска ASCII-совпадений без учёта регистра со звуком (`Back` правит фильтр, `Right` переключает режим списка) и выборочно читайте/записывайте банки EPC, TID и User.
- Настройте пресеты регионов (`FCC`, `ETSI`, `CHN`, свой) и мощность RF `0`–`20 dBm`; сохранённые библиотеки меток хранятся в `/ext/apps_data/uhf_expansion/`.

## Заметки пака

Инвентаризация UHF RFID, чтение/запись памяти меток, фильтрация по EPC, региональные и частотные пресеты (FCC, ETSI, CHN, пользовательские) и библиотека сохранённых меток для платы расширения MTools UHF.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/mtoolstec/fz-uhf-expansion)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/uhf_expansion)
- [← Все приложения паков](/ru/apps/pack/)
