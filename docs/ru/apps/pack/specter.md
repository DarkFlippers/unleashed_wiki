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

![Скриншот Specter на Flipper Zero](/pack/screens/specter.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | NFC |
| **Путь на SD** | `/ext/apps/NFC/specter.fap` |
| **Автор** | at0m-b0mb |
| **Версия** | `3.1.1` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/specter) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/at0m-b0mb/Specter-FlipperZero" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → NFC → Specter` для пассивного обнаружения активных NFC-полей 13.56 МГц без излучения.
- Выберите `Sweep` для поиска считывателя, `Fingerprint` для классификации его поведения, `Site Survey` для проверки помещения или `Watch Mode` для автономного мониторинга.
- Настройте `Sensitivity`, `Survey time`, `Meter scale` и оповещения (`Sound`, `Vibrate`, `LED`, `Stealth`) под свои условия.
- Включите `Save findings` для записи обнаружений в `/ext/apps_data/specter/logbook.csv` и `logbook.txt` или очистите журнал через `Clear logbook...`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/at0m-b0mb/Specter-FlipperZero)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/specter)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/specter)
- [← Все приложения паков](/ru/apps/pack/)
