---
title: "NRF24 Tool"
description: "Утиліта для роботи з nRF24L01."
pack: extra
category: "GPIO"
appid: "nrf24tool"
lastUpdated: false
original: ["https://github.com/OuinOuin74/nrf24tool", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24tool"]
---
# NRF24 Tool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24tool.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Утиліта для роботи з nRF24L01.

![Скриншот NRF24 Tool на Flipper Zero](/pack/screens/nrf24tool.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `NRF24` |
| **Шлях на SD** | `/ext/apps/GPIO/NRF24/nrf24tool.fap` |
| **Автор** | S. Terrier |
| **Версія** | `1.0` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/OuinOuin74/nrf24tool" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть модуль nRF24L01+ до SPI Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) і `B2` (пін 6), а потім відкрийте `Apps → GPIO → NRF24 → NRF24 Tool`.
- Використовуйте `Emission` (TX) для надсилання власних пакетів у hex, ASCII або пакетом із текстового файлу з логуванням, а `Reception` (RX) — для захоплення пакетів (`OK` перемикає відображення hex/ASCII).
- Використовуйте `Sniffer` для пасивного виявлення та збереження адрес приймачів Unifying, а потім запускайте `Bad Mouse` для ін'єкції клавіатурних скриптів.
- Списки адрес, налаштування та логи RX/TX зберігаються в `/ext/apps_data/nrf24tool/`; `Bad Mouse` використовує скрипти `.txt` і розкладки `.kl` із `/ext/badusb`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/OuinOuin74/nrf24tool)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24tool)
- [← Усі застосунки пакетів](/ua/apps/pack/)
