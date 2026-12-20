---
title: "Specter"
description: "Инструмент контрнаблюдения: пассивно обнаруживает активные поля NFC-считывателей и скиммеров 13,56 МГц поблизости (скрытые POS-скиммеры, поддельные дверные считыватели) с помощью встроенного NFC-чипа."
pack: extra
category: "NFC"
appid: "specter"
lastUpdated: false
original: ["https://github.com/at0m-b0mb/Specter-FlipperZero", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/specter"]
---
# Specter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/specter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Инструмент контрнаблюдения: пассивно обнаруживает активные поля NFC-считывателей и скиммеров 13,56 МГц поблизости (скрытые POS-скиммеры, поддельные дверные считыватели) с помощью встроенного NFC-чипа.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | NFC |
| **Путь на SD** | `/ext/apps/NFC/specter.fap` |
| **Автор** | at0m-b0mb |
| **Версия** | `3.1.1` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/specter) |

## Как пользоваться

- Откройте `Apps → NFC → Specter` и запустите `Sweep - find it` для пассивного поиска активных полей 13.56 МГц или `Fingerprint - type` для определения типа считывателя.
- Настройте `Sensitivity`, `Survey time`, `Meter scale` и режимы оповещения (`Sound`, `Vibrate`, `LED`, `Stealth`).
- Включите `Save findings` для записи находок в `/ext/apps_data/specter/logbook.csv` и `logbook.txt` или очистите журнал через `Clear logbook...`.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/at0m-b0mb/Specter-FlipperZero)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/specter)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/specter)
- [← Все приложения паков](/ru/apps/pack/)
