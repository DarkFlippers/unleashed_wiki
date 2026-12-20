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

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инфракрасный порт |
| **Путь на SD** | `/ext/apps/Infrared/lidar_emulator.fap` |
| **Автор** | regaly |
| **Версия** | `0.3` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/lidar_emulator) |

## Как пользоваться

- Откройте `Apps → Infrared → LIDAR Emulator` и выберите шаблон в разделе `Predefined GUNs`.
- Откройте `Settings`, чтобы выбрать `IR Output` (встроенный ИК-диод или внешний GPIO `A7`, контакт 2) и переключить `5V on GPIO`.
- Направьте ИК-передатчик на тестовую цель и нажмите `OK` для генерации импульсов.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/regaly/flipperzero-lidar_emulator)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/lidar_emulator)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/lidar_emulator)
- [← Все приложения паков](/ru/apps/pack/)
