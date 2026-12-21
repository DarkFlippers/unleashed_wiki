---
title: "LIDAR Emulator"
description: "Генерация серий ИК-импульсов, эмулирующих сигналы лидаров (LIDAR) / лазерных измерителей скорости через ИК-передатчик."
pack: extra
category: "Infrared"
appid: "lidar_emulator"
lastUpdated: false
original: ["https://github.com/regaly/flipperzero-lidar_emulator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/lidar_emulator"]
---
# LIDAR Emulator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lidar_emulator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Инфракрасный порт</span>
</div>

Генерация серий ИК-импульсов, эмулирующих сигналы лидаров (LIDAR) / лазерных измерителей скорости через ИК-передатчик.

![Скриншот LIDAR Emulator на Flipper Zero](/pack/screens/lidar_emulator.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инфракрасный порт |
| **Путь на SD** | `/ext/apps/Infrared/lidar_emulator.fap` |
| **Автор** | regaly |
| **Версия** | `0.3` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/lidar_emulator) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/regaly/flipperzero-lidar_emulator" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Infrared → LIDAR Emulator`, выберите шаблон в `Predefined GUNs` или откройте `Settings`, чтобы задать `IR Output` (встроенный ИК-светодиод или внешний GPIO `A7`, контакт 2) и `5V on GPIO`.
- Наведите на тестовую цель и удерживайте `OK` для непрерывной передачи (во время работы горит синий светодиод); нажмите `Back` для выхода.
- Предназначено для проверки срабатывания лидар-джаммеров (не способно глушить полицейские лидары; минимальный импульс встроенного ИК составляет ~`2 µs` против `10–30 ns` у настоящих лидаров).

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/regaly/flipperzero-lidar_emulator)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/lidar_emulator)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/lidar_emulator)
- [← Все приложения паков](/ru/apps/pack/)
