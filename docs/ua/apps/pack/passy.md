---
title: "Passport Reader"
description: "Зчитування електронних паспортів і проїзних документів eMRTD через NFC з використанням автентифікації BAC."
pack: extra
category: "NFC"
appid: "passy"
lastUpdated: false
original: ["https://github.com/bettse/passy", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/passy"]
---
# Passport Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/passy.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Зчитування електронних паспортів і проїзних документів eMRTD через NFC з використанням автентифікації BAC.

![Скриншот Passport Reader на Flipper Zero](/pack/screens/passy.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | NFC |
| **Шлях на SD** | `/ext/apps/NFC/passy.fap` |
| **Автор** | bettse |
| **Версія** | `1.6` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/passy) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/bettse/passy" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → NFC → Passport Reader` і введіть облікові дані MRZ BAC паспорта: номер паспорта, дату народження та дату закінчення дії.
- Прикладіть задню панель Flipper Zero рівно до NFC-чипа ePassport / eMRTD для автентифікації та зчитування даних.
- Увімкніть режим `Debug` на Flipper, щоб відкрити приховане меню `Advanced` для перегляду додаткових груп даних (DG).

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/bettse/passy)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/passy)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/passy)
- [← Усі застосунки пакетів](/ua/apps/pack/)
