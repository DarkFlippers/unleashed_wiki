---
title: "[YRM100] UHF RFID"
description: "Використовує модуль YRM100 для роботи з UHF RFID."
pack: extra
category: "GPIO"
appid: "uhf_rfid"
lastUpdated: false
original: ["https://github.com/frux-c/uhf_rfid", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/uhf_rfid"]
---
# [YRM100] UHF RFID

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uhf_rfid.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Використовує модуль YRM100 для роботи з UHF RFID.

![Скриншот [YRM100] UHF RFID на Flipper Zero](/pack/screens/uhf_rfid.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `UHF` |
| **Шлях на SD** | `/ext/apps/GPIO/UHF/uhf_rfid.fap` |
| **Автор** | @frux-c |
| **Версія** | `1.0` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/uhf_rfid) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/frux-c/uhf_rfid" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть UHF-модуль YRM100 до UART Flipper (`TX` пін 13 / `RX` пін 14), `5V` (`pin 1`) і `A7` (`pin 2`).
- Відкрийте `Apps → GPIO → UHF → [YRM100] UHF RFID` і запускайте одиночне або множинне зчитування (режим списку), щоб переглянути пам'ять EPC, TID, USER та незаблоковану RFU (банк 00).
- Переглядайте `Saved` дампи, записуйте банки EPC, USER або опціонально RFU (TID не можна записати, якщо він заблокований) і налаштовуйте `Baudrate`, `Power(DBM)`, `Region` та Frequency Hopping.

## Примітки пакету

В розробці (WIP) -> (+додано іконку від @xMasterX).

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/frux-c/uhf_rfid)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/uhf_rfid)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/uhf_rfid)
- [← Усі застосунки пакетів](/ua/apps/pack/)
