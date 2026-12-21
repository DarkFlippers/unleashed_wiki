---
title: "NFC Canary"
description: "Пассивный детектор NFC-скимминга: подаёт сигнал тревоги, когда считыватель опрашивает устройство."
pack: extra
category: "NFC"
appid: "nfc_canary"
lastUpdated: false
original: ["https://github.com/antitree/nfc_canary", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_canary"]
---
# NFC Canary

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_canary.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Пассивный детектор NFC-скимминга: подаёт сигнал тревоги, когда считыватель опрашивает устройство.

![Скриншот NFC Canary на Flipper Zero](/pack/screens/nfc_canary.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | NFC |
| **Путь на SD** | `/ext/apps/NFC/nfc_canary.fap` |
| **Автор** | antitree |
| **Версия** | `0.2` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/antitree/nfc_canary" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → NFC → NFC Canary` для пассивного обнаружения активных считывателей NFC 13.56 МГц (ничего не излучает; пассивные карты и метки не вызывают срабатывания).
- После запуска нажмите `OK` → `OK`, чтобы проверить сигнал тревоги, затем нажмите `Back` для постановки на охрану и уберите Flipper в карман или сумку.
- Проверьте работу, поднеся разблокированный телефон с включённым NFC к задней стороне Flipper.
- Обнаруженные события считывателей автоматически записываются в `/ext/apps_data/nfc_canary/events.csv`.

## Заметки пака

Пассивный детектор NFC-скимминга — срабатывает при обращении считывателя к устройству.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/antitree/nfc_canary)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_canary)
- [← Все приложения паков](/ru/apps/pack/)
