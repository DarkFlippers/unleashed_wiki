---
title: "Fake Chip Detector"
description: "Проверка, действительно ли I2C-датчик является заявленной микросхемой, ещё до пайки."
pack: extra
category: "GPIO"
appid: "fake_chip_detector"
lastUpdated: false
original: ["https://github.com/hleserg/flipper-fake-chip-detector", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector"]
---
# Fake Chip Detector

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fake_chip_detector.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Проверка, действительно ли I2C-датчик является заявленной микросхемой, ещё до пайки.

![Скриншот Fake Chip Detector на Flipper Zero](/pack/screens/fake_chip_detector.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Programmers` |
| **Путь на SD** | `/ext/apps/GPIO/Programmers/fake_chip_detector.fap` |
| **Автор** | hleserg |
| **Версия** | `0.13` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/hleserg/flipper-fake-chip-detector" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите I2C-датчик (только `3.3V`, сначала землю): контакт 8 → `GND`, контакт 9 → `3V3`, контакт 15 → `SDA`, контакт 16 → `SCL`; экран `How to wire` показывает активные линии и определяет ошибочно подключённые подтяжки `SDA` на других контактах.
- Откройте `Apps → GPIO → Programmers → Fake Chip Detector` и запустите `Scan I2C bus` или `Scan 1-Wire`, чтобы распознать 82 поддерживаемых чипа по регистру ID и назначению (например, BMP280 против BME280, MPU6500 против MPU9250).
- Запустите `Live tests` (включая пользовательские тесты с SD-карты), чтобы проверить реальную работу датчика и получить отчёт проверки на экране.
- Используйте `UART self-test` и `Settings` для настройки скорости опроса, уведомлений и автосохранения логов.

## Заметки пака

Читает заводской регистр ID датчика по I2C, чтобы определить его подлинность.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/hleserg/flipper-fake-chip-detector)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector)
- [← Все приложения паков](/ru/apps/pack/)
