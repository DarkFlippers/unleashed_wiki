---
title: "MagSpoof"
description: "Бездротова передача даних магнітної смуги."
pack: extra
category: "GPIO"
appid: "magspoof"
lastUpdated: false
original: ["https://github.com/zacharyweiss/magspoof_flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper"]
---
# MagSpoof

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/magspoof.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Бездротова передача даних магнітної смуги.

![Скриншот MagSpoof на Flipper Zero](/pack/screens/magspoof.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Шлях на SD** | `/ext/apps/GPIO/magspoof.fap` |
| **Автор** | Zachary Weiss |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/magspoof) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/zacharyweiss/magspoof_flipper" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть плату-передавач MagSpoof із H-мостом/котушкою (наприклад, Multi Pass, flipspoof, Electronic Cats Magspoof; лише емулює, не зчитує) до типових пінів GPIO `A7`, `A6`, `A4` (перепризначувані) та за потреби `5V` (пін 1).
- Перший запуск створює `/ext/apps_data/magspoof/` зі зразками шаблонів `.mag` (також читає `/ext/mag` або `/ext/magspoof`); відкрийте `Apps → GPIO → MagSpoof`.
- Налаштуйте `Input pin`, `Output pin`, `TX via` (GPIO або експериментальні внутрішні RFID/NFC/RF/Piezo), `Clock`, `Track`, `Reverse`, `Repeat` і `Interpacket`, а потім виберіть `Emulate`.
- Розмістіть кут котушки прямо над зчитувальною головкою термінала та поекспериментуйте з невеликими змінами кута й глибини на екранованих зчитувачах.

## Примітки пакету

Режим читання від hummusec + виправлення GPIO та живлення.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/zacharyweiss/magspoof_flipper)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/magspoof)
- [← Усі застосунки пакетів](/ua/apps/pack/)
