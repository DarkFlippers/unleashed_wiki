---
title: "SD SPI"
description: "Керування блокуванням SD-карт через SPI."
pack: extra
category: "GPIO"
appid: "sd_spi_app"
lastUpdated: false
original: ["https://github.com/Gl1tchub/Flipperzero-SD-SPI", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi"]
---
# SD SPI

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sd_spi_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Керування блокуванням SD-карт через SPI.

![Скриншот SD SPI на Flipper Zero](/pack/screens/sd_spi_app.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Шлях на SD** | `/ext/apps/GPIO/sd_spi_app.fap` |
| **Автор** | Gl1tchub |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/Gl1tchub/Flipperzero-SD-SPI" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть зовнішній модуль SD-карти до SPI Flipper: `9/3.3V`→`+3.3V`, `8/GND`→`GND`, `2/A7`→MOSI, `3/A6`→MISO, `4/A4`→CS, `5/B3`→SCK.
- Відкрийте `Apps → GPIO → SD SPI` і запускайте `SD Init` щоразу при підключенні карти; переконайтеся, що `R1` показує `NO ERROR` у `SD Status` перед виконанням команд CMD42.
- Задайте `Password` і виконайте `SD Lock` або `SD Unlock`; `SD Force Erase` скидає невідомий пароль, але безповоротно стирає всі дані на карті.
- Після першого збереження пароль записується в `/ext/apps_data/sdspi/pwd.txt`, який можна редагувати зовні для використання символів, недоступних на клавіатурі Flipper.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/Gl1tchub/Flipperzero-SD-SPI)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi)
- [← Усі застосунки пакетів](/ua/apps/pack/)
