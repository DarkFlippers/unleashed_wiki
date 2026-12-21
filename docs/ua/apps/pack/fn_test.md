---
title: "FN Tester"
description: "Тестер фіскальних накопичувачів (ФН/ФН-М) російських касових апаратів."
pack: extra
category: "GPIO"
appid: "fn_test"
lastUpdated: false
original: ["https://github.com/polarikus/flipper-zero_fn_tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test"]
---
# FN Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fn_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Тестер фіскальних накопичувачів (ФН/ФН-М) російських касових апаратів.

![Скриншот FN Tester на Flipper Zero](/pack/screens/fn_test.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Testers` |
| **Шлях на SD** | `/ext/apps/GPIO/Testers/fn_test.fap` |
| **Автор** | Igor Danilov |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/fn_test) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/polarikus/flipper-zero_fn_tester" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть фіскальний накопичувач ФН/ФН-М до UART Flipper: `TX` (пін 13), `RX` (пін 14), `GND` і `+3.3V` (або LPUART `C0`/`C1`); визначення модулів розширення вимкнено під час роботи, а USB-логування залишається активним.
- Відкрийте `Apps → GPIO → Testers → FN Tester` (виберіть EN/RU при першому запуску або через `Language / Язык`; зберігається в `/ext/apps_data/fn_test/settings.txt`) та за потреби перегляньте вбудовану схему розпіновки.
- Зчитуйте серійний номер ФН, етап життєвого циклу, номери змін/чеків, статус ОФД, версії ФФД, тип МГМ чи серійний, залишок ресурсу пам'яті (5 років / 30 днів) та прапори попереджень.
- Навігація по результатах: `Up`/`Down` (рядки), `Left`/`Right` (сторінки або кнопки підтвердження), `OK` (відкрити/підтвердити), `Back` (назад); очищення тестового МГМ (`60 16`) потребує підтвердження і не скасовується (~30 с).

## Примітки пакету

Стендовий тестер фіскальних накопичувачів (ФН/ФН-М) через UART — ідентифікація, фіскальний статус, лічильники ресурсу та схема підключення на екрані.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/polarikus/flipper-zero_fn_tester)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/fn_test)
- [← Усі застосунки пакетів](/ua/apps/pack/)
