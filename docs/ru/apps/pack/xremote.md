---
title: "Cross Remote"
description: "Отправка серии команд в одно нажатие."
pack: extra
category: "Infrared"
appid: "xremote"
lastUpdated: false
original: ["https://github.com/leedave/flipper-zero-cross-remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote"]
---
# Cross Remote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/xremote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Инфракрасный порт</span>
</div>

Отправка серии команд в одно нажатие.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инфракрасный порт |
| **Путь на SD** | `/ext/apps/Infrared/xremote.fap` |
| **Автор** | Leedave |
| **Версия** | `3.5` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Откройте `Apps → Infrared → Cross Remote` и выберите `New Command Chain`, чтобы создать многошаговый макрос.
- Добавьте шаги `Infrared` (`.ir` из `/ext/infrared`), `SubGhz` (`.sub`) и `Pause`, настройте `Set Timing` и нажмите `Save`.
- Используйте `Run Saved Command` или `Edit / Delete Command` для запуска и управления макросами в `/ext/apps_data/xremote`.
- Поддерживается питание 5V GPIO (`pin 1`) при передаче через внешние ИК- или Sub-GHz-модули.

## Заметки пака

Макро-пульт в одно нажатие: отправляет несколько команд ИК и Sub-GHz.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/leedave/flipper-zero-cross-remote)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote)
- [← Все приложения паков](/ru/apps/pack/)
