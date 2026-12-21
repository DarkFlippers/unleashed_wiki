---
title: "Longwave Clock"
description: "Декодирование и демонстрация длинноволновых сигналов точного времени."
pack: extra
category: "GPIO"
appid: "longwave_clock"
lastUpdated: false
original: ["https://github.com/flipper_longwave_clock", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_longwave_clock"]
---
# Longwave Clock

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/longwave_clock.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Декодирование и демонстрация длинноволновых сигналов точного времени.

![Скриншот Longwave Clock на Flipper Zero](/pack/screens/longwave_clock.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Путь на SD** | `/ext/apps/GPIO/longwave_clock.fap` |
| **Автор** | @m7i-org |
| **Версия** | `0.1` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/longwave_clock) |

## Как пользоваться

- Подключите выход длинноволнового приёмника сигналов точного времени к настраиваемому контакту данных GPIO (`A4`, `A7`, `B2`, `C0` или `C1`).
- Откройте `Apps → GPIO → Longwave Clock` и настройте `Data pin`, `GPIO data` и `Run mode` для декодирования или демонстрации сигналов.
- Конфигурации DCF77 и MSF хранятся в `/ext/apps_data/longwave_clock/`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/flipper_longwave_clock)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_longwave_clock)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/longwave_clock)
- [← Все приложения паков](/ru/apps/pack/)
