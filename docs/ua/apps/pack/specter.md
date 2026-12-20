---
title: "Specter"
description: "Засіб контрспостереження: пасивно виявляє активні поля NFC-зчитувачів/скімерів 13,56 МГц поблизу (приховані POS-скімери, несанкціоновані дверні зчитувачі) за допомогою вбудованого NFC-чипа."
pack: extra
category: "NFC"
appid: "specter"
lastUpdated: false
original: ["https://github.com/at0m-b0mb/Specter-FlipperZero", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/specter"]
---
# Specter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/specter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Засіб контрспостереження: пасивно виявляє активні поля NFC-зчитувачів/скімерів 13,56 МГц поблизу (приховані POS-скімери, несанкціоновані дверні зчитувачі) за допомогою вбудованого NFC-чипа.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | NFC |
| **Шлях на SD** | `/ext/apps/NFC/specter.fap` |
| **Автор** | at0m-b0mb |
| **Версія** | `3.1.1` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/specter) |

## Як користуватися

- Відкрийте `Apps → NFC → Specter` і запустіть `Sweep - find it` для пасивного виявлення активних полів 13.56 MHz або `Fingerprint - type` для визначення типу зчитувача.
- Налаштуйте `Sensitivity`, `Survey time`, `Meter scale` і режими сповіщень (`Sound`, `Vibrate`, `LED`, `Stealth`) для сканування.
- Увімкніть `Save findings`, щоб записувати виявлення в `/ext/apps_data/specter/logbook.csv` і `logbook.txt`, або очистіть історію через `Clear logbook...`.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/at0m-b0mb/Specter-FlipperZero)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/specter)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/specter)
- [← Усі застосунки пакетів](/ua/apps/pack/)
