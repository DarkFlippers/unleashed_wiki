---
title: "Filter Scout"
description: "Емулює ключ із .nfc-дампу та показує, які антиклон-фільтри запускає зчитувач і які мітки їх проходять. Підтримує зчитувачі Vizit (Ultralight EV1) та Iron Logic (MIFARE Classic). Режим Test tag перевіряє мітку фільтрами зчитувача Vizit або Iron Logic."
pack: base
category: "NFC"
appid: "filter_scout"
lastUpdated: false
original: ["https://github.com/DarkFlippers/filter-scout", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/filter-scout"]
---
# Filter Scout

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/filter_scout.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Емулює ключ із .nfc-дампу та показує, які антиклон-фільтри запускає зчитувач і які мітки їх проходять. Підтримує зчитувачі Vizit (Ultralight EV1) та Iron Logic (MIFARE Classic). Режим Test tag перевіряє мітку фільтрами зчитувача Vizit або Iron Logic.

![Скриншот Filter Scout на Flipper Zero](/pack/screens/filter_scout.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | NFC |
| **Підтека** | `Access` |
| **Шлях на SD** | `/ext/apps/NFC/Access/filter_scout.fap` |
| **Автор** | mishamyte |
| **Версія** | `1.7` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/DarkFlippers/filter-scout" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → NFC → Access → Filter Scout` і виберіть `Scan reader` (вбудований ключ) або `Advanced scan` (власний дамп `.nfc` із `/ext/nfc`; Ultralight автоматично вибирає Vizit, MIFARE Classic — Iron Logic).
- Прикладіть Flipper до зчитувача домофона Vizit (MIFARE Ultralight EV1) або Iron Logic (MIFARE Classic), щоб побачити, які перевірки проти клонів виконуються.
- Виявляє фільтри, як-от Vizit `Gen1 backdoor` (`40`), перевірки байта виробника `GET_VERSION` (`60`) (`34` Mikron проти `04` NXP) і тест запису сторінки 3 `OTP write test`; натисніть `OK` для деталей або `Right` для сумісних заготовок.
- Використовуйте `Test tag`, щоб вибрати Vizit або Iron Logic і перевірити фізичну мітку, прикладену до задньої панелі Flipper, фільтрами цього зчитувача.

## Примітки пакету

Емулюйте ключ із .nfc-дампу, щоб побачити, які антиклон-фільтри застосовує зчитувач Vizit або Iron Logic і які мітки їх проходять. Режим Test tag запускає фільтри зчитувача Vizit або Iron Logic на мітці.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/DarkFlippers/filter-scout)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/filter-scout)
- [← Усі застосунки пакетів](/ua/apps/pack/)
