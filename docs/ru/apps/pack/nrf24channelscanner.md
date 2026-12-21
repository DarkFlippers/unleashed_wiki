---
title: "Channel Scanner"
description: "Сканирует диапазон 2,4 ГГц для анализа занятости каналов."
pack: extra
category: "GPIO"
appid: "nrf24channelscanner"
lastUpdated: false
original: ["https://github.com/htotoo/NRF24ChannelScanner", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24channelscanner"]
---
# Channel Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24channelscanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Сканирует диапазон 2,4 ГГц для анализа занятости каналов.

![Скриншот Channel Scanner на Flipper Zero](/pack/screens/nrf24channelscanner.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `NRF24` |
| **Путь на SD** | `/ext/apps/GPIO/NRF24/nrf24channelscanner.fap` |
| **Автор** | htotoo |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/nrf24channelscanner) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/htotoo/NRF24ChannelScanner" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите модуль nRF24L01+: `2/A7`→MOSI, `3/A6`→MISO, `4/A4`→CSN, `5/B3`→SCK, `6/B2`→CE, `8/GND`→GND, `9/3V3`→VCC (IRQ не подключайте; при сбоях добавьте конденсатор 3.3–10 мкФ на VCC/GND).
- Откройте `Apps → GPIO → NRF24 → Channel Scanner`, коротко нажмите `OK` для запуска/остановки прохода или удерживайте `OK` для бесконечного сканирования до остановки.
- На паузе нажимайте `Left`/`Right` для просмотра частот каналов (короткое — шаг 1, длинное — шаг 10); `Up`/`Down` меняет время задержки на канале (рекомендуется `150 us`).
- Удерживайте `Back` для выхода.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/htotoo/NRF24ChannelScanner)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24channelscanner)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/nrf24channelscanner)
- [← Все приложения паков](/ru/apps/pack/)
