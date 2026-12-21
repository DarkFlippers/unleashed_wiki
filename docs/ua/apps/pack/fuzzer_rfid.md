---
title: "RFID Fuzzer"
description: "Фаззер для зчитувачів LF RFID (125 кГц)."
pack: base
category: "RFID"
appid: "fuzzer_rfid"
lastUpdated: false
original: ["https://github.com/DarkFlippers/Multi_Fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer"]
---
# RFID Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fuzzer_rfid.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Фаззер для зчитувачів LF RFID (125 кГц).

![Скриншот RFID Fuzzer на Flipper Zero](/pack/screens/fuzzer_rfid.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | RFID |
| **Шлях на SD** | `/ext/apps/RFID/fuzzer_rfid.fap` |
| **Автор** | gid9798 xMasterX |
| **Версія** | `1.8` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/fuzzer_rfid) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/DarkFlippers/Multi_Fuzzer" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → RFID → RFID Fuzzer`; виберіть протокол `125 kHz` (EM4100, HIDProx, PAC/Stanley, H10301, IoProxXSF, Paradox, Indala26, Viking, Pyramid, Keri, Jablotron, Electra, Idteck, Gallagher, Nexwatch).
- Виберіть `Default Values`, `Load UIDs from file` (`.txt` у `/ext/rfidfuzzer`), `Load file` (перебір байтів ключа FlipperFormat) або `BFCustomer ID` (однобайтовий перебір).
- Налаштуйте Time Delay (`TD`) та Emulation Time (`EmT`) в межах `0.00`–`8.00s` (коротке натискання `±0.01s`, довге `±0.10s`); керує RFID-апаратурою напряму, тому занадто малі таймінги можуть заважати зчитувачам виявляти поле.

## Примітки пакету

оригінал від Ganapati & xMasterX.

## Детальний посібник

- [Читати повний посібник у вікі для цього застосунку](/ua/rfid/fuzzer)

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/DarkFlippers/Multi_Fuzzer)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/fuzzer_rfid)
- [← Усі застосунки пакетів](/ua/apps/pack/)
