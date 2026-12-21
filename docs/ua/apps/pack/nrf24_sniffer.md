---
title: "[NRF24] Sniffer"
description: "Захоплює адреси для використання із застосунком NRF24 Mouse Jacker під час атак MouseJack."
pack: base
category: "GPIO"
appid: "nrf24_sniffer"
lastUpdated: false
original: ["https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nrfsniff"]
---
# [NRF24] Sniffer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_sniffer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Захоплює адреси для використання із застосунком NRF24 Mouse Jacker під час атак MouseJack.

![Скриншот [NRF24] Sniffer на Flipper Zero](/pack/screens/nrf24_sniffer.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | GPIO |
| **Підтека** | `NRF24` |
| **Шлях на SD** | `/ext/apps/GPIO/NRF24/nrf24_sniffer.fap` |
| **Автор** | @mothball187 & @xMasterX |
| **Версія** | `1.1` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

- Підключіть модуль NRF24 через SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), пін `B2` (пін 6) та живлення.
- Відкрийте `Apps → GPIO → NRF24 → [NRF24] Sniffer`, щоб перехопити адреси бездротової периферії поблизу для `[NRF24] Mouse Jacker`.
- Перевірте `/ext/nrfsniff` на SD-карті, щоб переглянути збережені захоплення.

## Детальний посібник

- [Читати повний посібник у вікі для цього застосунку](/ua/gpio/nrf24)

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nrfsniff)
- [← Усі застосунки пакетів](/ua/apps/pack/)
