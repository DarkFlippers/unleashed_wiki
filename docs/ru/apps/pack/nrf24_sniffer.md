---
title: "[NRF24] Sniffer"
description: "Перехватывает адреса для использования с приложением NRF24 Mouse Jacker при проведении атак MouseJack."
pack: base
category: "GPIO"
appid: "nrf24_sniffer"
lastUpdated: false
original: ["https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nrfsniff"]
---
# [NRF24] Sniffer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_sniffer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Перехватывает адреса для использования с приложением NRF24 Mouse Jacker при проведении атак MouseJack.

![Скриншот [NRF24] Sniffer на Flipper Zero](/pack/screens/nrf24_sniffer.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | GPIO |
| **Подпапка** | `NRF24` |
| **Путь на SD** | `/ext/apps/GPIO/NRF24/nrf24_sniffer.fap` |
| **Автор** | @mothball187 & @xMasterX |
| **Версия** | `1.1` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Подключите модуль NRF24 по SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), а также к `B2` (контакт 6) и питанию.
- Откройте `Apps → GPIO → NRF24 → [NRF24] Sniffer`, чтобы перехватывать адреса ближайших беспроводных периферийных устройств для `[NRF24] Mouse Jacker`.
- Данные перехвата сохраняются на SD-карте в каталоге `/ext/nrfsniff`.

## Подробное руководство

- [Читать полную статью в вики об этом приложении](/ru/gpio/nrf24)

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nrfsniff)
- [← Все приложения паков](/ru/apps/pack/)
