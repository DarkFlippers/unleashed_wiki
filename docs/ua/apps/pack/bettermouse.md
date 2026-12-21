---
title: "Better Mouse"
description: "USB-пульт миші зі справжнім рушієм руху: плавне прискорення, точні діагоналі, режим прокрутки та опціональна інерція."
pack: extra
category: "USB"
appid: "bettermouse"
lastUpdated: false
original: ["https://github.com/Timon-sys/Bettermouse", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/bettermouse"]
---
# Better Mouse

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/bettermouse.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

USB-пульт миші зі справжнім рушієм руху: плавне прискорення, точні діагоналі, режим прокрутки та опціональна інерція.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | USB |
| **Шлях на SD** | `/ext/apps/USB/bettermouse.fap` |
| **Автор** | timon |
| **Версія** | `1.2` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/bettermouse) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/Timon-sys/Bettermouse" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть Flipper через USB і відкрийте `Apps → USB → Better Mouse`; застосунок одразу запускається в режимі плавної миші з фіксованою частотою руху.
- Керування: хрестовина рухає курсор (векторно масштабовані діагоналі), `OK` — лівий клік, утримання `OK` перемикає захоплення перетягування (повторне `OK` відпускає), натискання `Back` — правий клік, утримання `Back` + `OK` перемикає режим прокрутки, утримання `Back` `0.8s` відкриває меню.
- Налаштуйте швидкість, криву прискорення, швидкість прокрутки, частоту опитування (типово `50 Hz`; підвищте, щоб обійти обмеження int8 HID ~`6350 px/s`), режим ковзання (ice mode/glide), інверсію Y/прокрутки та вібровідгук кліків у `Settings`.
- Налаштування зберігаються у `/ext/apps_data/bettermouse/bettermouse.settings`; натисніть `Back` у меню для виходу.

## Примітки пакету

USB-пульт миші з прискоренням, діагоналями, прокруткою та інерцією.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/Timon-sys/Bettermouse)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/bettermouse)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/bettermouse)
- [← Усі застосунки пакетів](/ua/apps/pack/)
