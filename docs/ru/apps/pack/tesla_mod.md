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

![Скриншот Tesla Mod на Flipper Zero](/pack/screens/tesla_mod.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Путь на SD** | `/ext/apps/GPIO/tesla_mod.fap` |
| **Автор** | hypery11 |
| **Версия** | `2.16.1` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/hypery11/flipper-tesla-fsd" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите CAN-модуль к GPIO Flipper (`A4`, `A6`, `A7`, `B3`) и подсоедините его к CAN-шине автомобиля Tesla (Model 3/Y/S/X).
- Откройте `Apps → GPIO → Tesla Mod` и выберите `HW3`, `HW4 (FSD V14)` или Legacy (`HW1`/`HW2`), либо используйте автоопределение оборудования по `0x398`.
- Пользуйтесь панелью BMS в реальном времени, диагностикой, отключением напоминаний руля, переключателями автомобиля (`Hazard Lights`, `Auto Wipers Off`) или `TLSSC Restore` (`0x331`).
- Примечание: функции FSD требуют активной лицензии Tesla FSD (остальные инструменты — нет), а модификации по CAN несут риск бана по VIN; захваты сохраняются в `/ext/apps_data/tesla_mod/captures`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/hypery11/flipper-tesla-fsd)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod)
- [← Все приложения паков](/ru/apps/pack/)
