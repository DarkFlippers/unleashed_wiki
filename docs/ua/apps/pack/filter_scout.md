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

- Відкрийте `Apps → NFC → Access → Filter Scout` і виберіть `Scan reader` (вбудований ключ) або `Advanced scan` (ваш дамп `.nfc` із `/ext/nfc`).
- Прикладіть Flipper до зчитувача Vizit (Ultralight EV1) або Iron Logic (MIFARE Classic), щоб дізнатися, які фільтри проти клонування активні.
- Натисніть `OK` для деталей перевірки або `Right` для списку сумісних заготовок; використайте `Test tag`, щоб перевірити фізичну мітку на фільтрах зчитувача.

## Примітки пакету

Емулюйте ключ із .nfc-дампу, щоб побачити, які антиклон-фільтри застосовує зчитувач Vizit або Iron Logic і які мітки їх проходять. Режим Test tag запускає фільтри зчитувача Vizit або Iron Logic на мітці.

## Як отримати

Попередньо встановлено у стандартній збірці Unleashed та збірці e. Для окремого встановлення завантажте пакет Base із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/DarkFlippers/filter-scout)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/filter-scout)
- [← Усі застосунки пакетів](/ua/apps/pack/)
