---
title: "FDX-B Maker"
description: "Створення файлів у форматі FDX-B для мікрочипів тварин."
pack: extra
category: "RFID"
appid: "fdxb_maker"
lastUpdated: false
original: ["https://github.com/snowsign/fdxb-maker", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fdxb-maker"]
---
# FDX-B Maker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fdxb_maker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Створення файлів у форматі FDX-B для мікрочипів тварин.

![Скриншот FDX-B Maker на Flipper Zero](/pack/screens/fdxb_maker.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | RFID |
| **Шлях на SD** | `/ext/apps/RFID/fdxb_maker.fap` |
| **Автор** | Skye Gibbs |
| **Версія** | `1.0` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/fdxb_maker) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/snowsign/fdxb-maker" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → RFID → FDX-B Maker` і виберіть `New` або `Edit`, щоб створити чи змінити сумісні з ISO файли FDX-B `.rfid` у `/ext/lfrfid` (готові до запису на чипи `T5577` або `EM4305`).
- Задайте `Country Code` (`0`–`999` ISO 3166; `900`–`998` виробник, `999` тест; `1000`–`1023` нестандартний) та 12-значний `National Identification Code` (`0`–`274877906943`).
- Налаштуйте `Animal bit`, `Retagging` (`0`–`7`), `User info` (`0`–`31`), `Visual start digit` (`0`–`7`) та `RUDI bit` (залишайте `No` для стандартного FDX-B).
- Використовуйте 3-байтний `Data block` для власних байтів, `Off` або режим `Temp` для кодування температури від `74°F` до `125°F`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/snowsign/fdxb-maker)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fdxb-maker)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/fdxb_maker)
- [← Усі застосунки пакетів](/ua/apps/pack/)
