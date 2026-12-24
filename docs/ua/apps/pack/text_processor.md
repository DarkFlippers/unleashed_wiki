---
title: "Text processor"
description: "Створення, перегляд і редагування файлів до 2 ГБ прямо на Flipper Zero у вигляді тексту UTF-8 (латиниця та кирилиця) або HEX із вбудованою екранною клавіатурою."
pack: base
category: "Tools"
appid: "text_processor"
lastUpdated: false
original: ["https://github.com/Rodov/FlipperZero-Text_Processor", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/text_processor"]
---
# Text processor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/text_processor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Інструменти / Editors</span>
</div>

Створення, перегляд і редагування файлів до 2 ГБ прямо на Flipper Zero у вигляді тексту UTF-8 (латиниця та кирилиця) або HEX із вбудованою екранною клавіатурою.

![Скриншот Text processor на Flipper Zero](/pack/screens/text_processor.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | Інструменти |
| **Підтека** | `Editors` |
| **Шлях на SD** | `/ext/apps/Tools/Editors/text_processor.fap` |
| **Автор** | @Fortunate |
| **Версія** | `2.5` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/Rodov/FlipperZero-Text_Processor" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Tools → Editors → Text processor`: на стартовому екрані `Left` відкриває довідку, `OK` — список файлів, `Right` — створення нового файлу (остання відкрита тека запам’ятовується між запусками).
- Новий файл: виберіть теку (`Up`/`Down` — вибір, `Right` — увійти, `Left` — на рівень вище), натисніть `OK`, введіть ім’я (`.txt` уже стоїть після курсора; зітріть через `DEL` для іншого розширення) і натисніть `OK` на клавіатурі.
- Перегляд і редагування: `Up`/`Down` — по рядках, `Left`/`Right` — по сторінках (утримання прискорює), `OK` — перехід до редагування/введення, `Back` — крок назад, утримання `OK` перемикає Текст/HEX, утримання `Back` виходить із запитом збереження.
- Введення: коротке `OK` — мала літера, утримання `OK` — велика; `DEL` видаляє символ після курсора (утримання — перед курсором); верхня права клавіша перемикає `ABC` (латиниця), `123` (цифри/символи) та `АБВ` (кирилиця). У HEX `Up`/`Down` змінює цифру, `Left`/`Right` вибирає розряд, а `++` у кінці файлу додає байт.
- Обмеження: файли до `2 ГБ` читаються частинами; до `8 КБ` нового тексту між збереженнями; кирилиця підтримується в тексті UTF-8 (не в іменах нових файлів); при зміні розміру файлу потрібне вільне місце на SD не менше його розміру.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/Rodov/FlipperZero-Text_Processor)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/text_processor)
- [← Усі застосунки пакетів](/ua/apps/pack/)
