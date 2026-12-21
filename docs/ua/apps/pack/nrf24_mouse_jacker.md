---
title: "[NRF24] Mouse Jacker"
description: "Працює разом із застосунком NRF24 Sniffer для проведення атак MouseJack."
pack: base
category: "GPIO"
appid: "nrf24_mouse_jacker"
lastUpdated: false
original: ["https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mousejacker"]
---
# [NRF24] Mouse Jacker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_mouse_jacker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Працює разом із застосунком NRF24 Sniffer для проведення атак MouseJack.

![Скриншот [NRF24] Mouse Jacker на Flipper Zero](/pack/screens/nrf24_mouse_jacker.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | GPIO |
| **Підтека** | `NRF24` |
| **Шлях на SD** | `/ext/apps/GPIO/NRF24/nrf24_mouse_jacker.fap` |
| **Автор** | @mothball187 & @xMasterX |
| **Версія** | `1.2` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

- Підключіть модуль NRF24 через SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), пін `B2` (пін 6) та живлення.
- Спочатку захопіть адреси цілей у `[NRF24] Sniffer`, щоб зберегти їх у `/ext/apps_data/nrf24_sniffer/addresses.txt`.
- Відкрийте `Apps → GPIO → NRF24 → [NRF24] Mouse Jacker`, виберіть адресу цілі та `.txt` скрипт із `/ext/badusb`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mousejacker)
- [← Усі застосунки пакетів](/ua/apps/pack/)
