---
title: "NRF24 Scanner"
description: "Сканирование каналов nRF24L01+ в диапазоне 2,4 ГГц для обнаружения активных беспроводных устройств и записи их адресов."
pack: extra
category: "GPIO"
appid: "nrf24_scanner"
lastUpdated: false
original: ["https://github.com/vad7/nrf24scan", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan"]
---
# NRF24 Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Сканирование каналов nRF24L01+ в диапазоне 2,4 ГГц для обнаружения активных беспроводных устройств и записи их адресов.

![Скриншот NRF24 Scanner на Flipper Zero](/pack/screens/nrf24_scanner.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `NRF24` |
| **Путь на SD** | `/ext/apps/GPIO/NRF24/nrf24_scanner.fap` |
| **Автор** | vad7 |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/vad7/nrf24scan" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите модуль nRF24L01+ к GPIO Flipper: `2/A7`→MOSI, `3/A6`→MISO, `4/A4`→CSN, `5/B3`→SCK, `6/B2`→CE, `8/GND`→GND, `9/3V3`→VCC (IRQ не подключайте; при нестабильности добавьте конденсатор 3.3–10 мкФ между VCC и GND).
- Откройте `Apps → GPIO → NRF24 → NRF24 Scanner`; приложение запускается в режиме `sniff`, отлавливая валидные пакеты Enhanced ShockBurst или сырые пакеты (макс. 23 байта RAW).
- Навигация: `Up`/`Down` по меню, `Left`/`Right` меняет настройки (CRC 1/2 байта, ESB, мин. длина) или вид списка, короткое `OK` выбирает режим, длинное `OK` открывает доп. действия.
- Найденные адреса и логи сохраняются в `.txt`-файлах в `/ext/nrf24scan` и доступны для повторной отправки.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/vad7/nrf24scan)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan)
- [← Все приложения паков](/ru/apps/pack/)
