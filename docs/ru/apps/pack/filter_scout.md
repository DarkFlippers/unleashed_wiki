---
title: "Filter Scout"
description: "Эмулирует ключ из дампа .nfc и показывает, какие фильтры антиклонирования применяет считыватель и какие метки их проходят. Поддерживаются считыватели Vizit (Ultralight EV1) и Iron Logic (MIFARE Classic). Режим Test tag проверяет метку фильтрами считывателя Vizit или Iron Logic."
pack: base
category: "NFC"
appid: "filter_scout"
lastUpdated: false
original: ["https://github.com/DarkFlippers/filter-scout", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/filter-scout"]
---
# Filter Scout

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/filter_scout.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Эмулирует ключ из дампа .nfc и показывает, какие фильтры антиклонирования применяет считыватель и какие метки их проходят. Поддерживаются считыватели Vizit (Ultralight EV1) и Iron Logic (MIFARE Classic). Режим Test tag проверяет метку фильтрами считывателя Vizit или Iron Logic.

![Скриншот Filter Scout на Flipper Zero](/pack/screens/filter_scout.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | NFC |
| **Подпапка** | `Access` |
| **Путь на SD** | `/ext/apps/NFC/Access/filter_scout.fap` |
| **Автор** | mishamyte |
| **Версия** | `1.7` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Откройте `Apps → NFC → Access → Filter Scout` и выберите `Scan reader` (встроенный ключ) или `Advanced scan` (свой дамп `.nfc` из `/ext/nfc`).
- Поднесите Flipper к считывателю Vizit (Ultralight EV1) или Iron Logic (MIFARE Classic), чтобы узнать, какие фильтры антиклонирования активны.
- Нажмите `OK` для подробностей проверки или `Right` для списка совместимых заготовок; `Test tag` проверяет физическую метку фильтрами считывателя.

## Заметки пака

Эмулируйте ключ из дампа .nfc, чтобы узнать, какие антиклон-фильтры считывателя Vizit или Iron Logic на нём срабатывают и какие заготовки их проходят. Test tag прогоняет фильтры Vizit или Iron Logic на выбранной метке.

## Как установить

Предустановлено в стандартной сборке Unleashed и сборке e. Для отдельной установки скачайте Base-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/DarkFlippers/filter-scout)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/filter-scout)
- [← Все приложения паков](/ru/apps/pack/)
