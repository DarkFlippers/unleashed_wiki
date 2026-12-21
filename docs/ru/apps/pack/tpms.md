---
title: "TPMS Reader"
description: "Использование Sub-GHz и RFID для чтения и активации датчиков TPMS."
pack: extra
category: "Sub-GHz"
appid: "tpms"
lastUpdated: false
original: ["https://github.com/wosk/flipperzero-tpms", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/tpms_receiver"]
---
# TPMS Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tpms.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Использование Sub-GHz и RFID для чтения и активации датчиков TPMS.

![Скриншот TPMS Reader на Flipper Zero](/pack/screens/tpms.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Sub-GHz |
| **Подпапка** | `Sensors` |
| **Путь на SD** | `/ext/apps/Sub-GHz/Sensors/tpms.fap` |
| **Автор** | @wosk |
| **Версия** | `2.0` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/tpms) |

## Как пользоваться

- Откройте `Apps → Sub-GHz → Sensors → TPMS Reader`, выберите `Read TPMS` и задайте `Frequency:`, `Hopping:` или `Modulation:` (FSK/OOK) для приёма пакетов датчиков.
- Для неподвижных датчиков выберите `Relearn` (или `Relearn 125kHz`), поднесите заднюю сторону Flipper Zero к ниппелю и нажмите `Right` для 1-секундного пробуждающего импульса 125 кГц.
- Используйте `Lock Keyboard` во время мониторинга (поддерживается `5V GPIO (pin 1)` для внешних Sub-GHz модулей).

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/wosk/flipperzero-tpms)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/tpms_receiver)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/tpms)
- [← Все приложения паков](/ru/apps/pack/)
