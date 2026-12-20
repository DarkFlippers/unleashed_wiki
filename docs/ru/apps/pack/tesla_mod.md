---
title: "Tesla Mod"
description: "Набор инструментов CAN-шины для Tesla — обход региональных ограничений FSD, отключение предупреждений (nag killer), панель BMS и многое другое. Требуется CAN-модуль."
pack: extra
category: "GPIO"
appid: "tesla_mod"
lastUpdated: false
original: ["https://github.com/hypery11/flipper-tesla-fsd", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod"]
---
# Tesla Mod

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tesla_mod.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Набор инструментов CAN-шины для Tesla — обход региональных ограничений FSD, отключение предупреждений (nag killer), панель BMS и многое другое. Требуется CAN-модуль.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Путь на SD** | `/ext/apps/GPIO/tesla_mod.fap` |
| **Автор** | hypery11 |
| **Версия** | `2.16.1` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Подключите плату расширения CAN к GPIO Flipper (`A4`, `A6`, `A7`, `B3`) и подсоедините её к шине CAN автомобиля.
- Откройте `Apps → GPIO → Tesla Mod`, выберите `HW3` или `HW4 (FSD V14)` и используйте панель BMS или переключатели автомобиля (`Hazard Lights`, `Auto Wipers Off` и др.).
- Захваты (`.bin`, `.json`) сохраняются в `/ext/apps_data/tesla_mod/captures`.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/hypery11/flipper-tesla-fsd)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod)
- [← Все приложения паков](/ru/apps/pack/)
