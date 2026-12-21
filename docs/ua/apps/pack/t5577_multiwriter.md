---
title: "T5577 MultiWriter"
description: "Запис до трьох ключів EM4100 на одну мітку T5577, зворотне читання та блокування мітки."
pack: extra
category: "RFID"
appid: "t5577_multiwriter"
lastUpdated: false
original: ["https://github.com/Leptopt1los/t5577_multiwriter", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/t5577_multiwriter"]
---
# T5577 MultiWriter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/t5577_multiwriter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Запис до трьох ключів EM4100 на одну мітку T5577, зворотне читання та блокування мітки.

![Скриншот T5577 MultiWriter на Flipper Zero](/pack/screens/t5577_multiwriter.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | RFID |
| **Шлях на SD** | `/ext/apps/RFID/t5577_multiwriter.fap` |
| **Автор** | @Leptopt1los & (improved by @mishamyte) |
| **Версія** | `0.3` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/t5577_multiwriter) |

## Як користуватися

- Відкрийте `Apps → RFID → T5577 MultiWriter` і за допомогою `Write first key`, `Write second key` та `Write third key` запишіть до трьох ключів EM4100 `.rfid` на одну мітку T5577.
- Запустіть `Check tag` для перевірки записаних блоків і `Test tag`, щоб підрахувати 50 кадрів і переконатися в передачі всіх запрограмованих ключів.
- Керуйте паролем через `Password`, `Lock tag` і `Unlock tag` (зверніть увагу: зчитувачі, що вимагають послідовних однакових кадрів, відхилятимуть мультиключові мітки).

## Примітки пакету

Перевірка запису, тест мітки, тест зчитувача та пароль від mishamyte.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/Leptopt1los/t5577_multiwriter)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/t5577_multiwriter)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/t5577_multiwriter)
- [← Усі застосунки пакетів](/ua/apps/pack/)
