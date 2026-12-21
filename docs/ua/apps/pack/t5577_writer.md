---
title: "T5577 Raw Writer"
description: "Прямий запис сирих блоків конфігурації та даних на RFID-мітки T5577 (125 кГц)."
pack: extra
category: "RFID"
appid: "t5577_writer"
lastUpdated: false
original: ["https://github.com/zinongli/T5577_Raw_Writer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/t5577_raw_writer"]
---
# T5577 Raw Writer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/t5577_writer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Прямий запис сирих блоків конфігурації та даних на RFID-мітки T5577 (125 кГц).

![Скриншот T5577 Raw Writer на Flipper Zero](/pack/screens/t5577_writer.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | RFID |
| **Шлях на SD** | `/ext/apps/RFID/t5577_writer.fap` |
| **Автор** | Torron |
| **Версія** | `1.2` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/t5577_writer) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/zinongli/T5577_Raw_Writer" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → RFID → T5577 Raw Writer` і виберіть `Config`, щоб задати модуляцію, тактову частоту RF, кількість блоків і дані блоків, або `Load` для завантаження файлу `.t5577`.
- Прикладіть 125 кГц мітку T5577 до задньої панелі Flipper і виберіть `Write`, або виберіть `Save`, щоб зберегти структуру.
- Примітка: конфігурація `.t5577` зчитується виключно з даних Block 0 — редагування текстових підписів (`Modulation`, `RF Clock`, `Number of User Blocks`) у файлі не має жодного ефекту.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/zinongli/T5577_Raw_Writer)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/t5577_raw_writer)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/t5577_writer)
- [← Усі застосунки пакетів](/ua/apps/pack/)
