---
title: "[NRF24] Mouse Jacker"
description: "Работает в паре с приложением NRF24 Sniffer для проведения атак MouseJack."
pack: base
category: "GPIO"
appid: "nrf24_mouse_jacker"
lastUpdated: false
original: ["https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mousejacker"]
---
# [NRF24] Mouse Jacker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_mouse_jacker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Работает в паре с приложением NRF24 Sniffer для проведения атак MouseJack.

![Скриншот [NRF24] Mouse Jacker на Flipper Zero](/pack/screens/nrf24_mouse_jacker.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | GPIO |
| **Подпапка** | `NRF24` |
| **Путь на SD** | `/ext/apps/GPIO/NRF24/nrf24_mouse_jacker.fap` |
| **Автор** | @mothball187 & @xMasterX |
| **Версия** | `1.2` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Подключите модуль NRF24 по SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), а также к `B2` (контакт 6) и питанию.
- Сначала соберите адреса целей через `[NRF24] Sniffer` в файл `/ext/apps_data/nrf24_sniffer/addresses.txt`.
- Откройте `Apps → GPIO → NRF24 → [NRF24] Mouse Jacker`, выберите целевой адрес и укажите `.txt`-скрипт из `/ext/badusb`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mousejacker)
- [← Все приложения паков](/ru/apps/pack/)
