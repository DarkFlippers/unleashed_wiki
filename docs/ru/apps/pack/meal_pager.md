---
title: "Restaurant Pager Trigger"
description: "Перебор кодов для вызова ресторанных пейджеров — полезно для проверки их работоспособности."
pack: extra
category: "Sub-GHz"
appid: "meal_pager"
lastUpdated: false
original: ["https://github.com/leedave/flipper-zero-meal-pager", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/meal_pager"]
---
# Restaurant Pager Trigger

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/meal_pager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Перебор кодов для вызова ресторанных пейджеров — полезно для проверки их работоспособности.

![Скриншот Restaurant Pager Trigger на Flipper Zero](/pack/screens/meal_pager.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Sub-GHz |
| **Путь на SD** | `/ext/apps/Sub-GHz/meal_pager.fap` |
| **Автор** | leedave |
| **Версия** | `1.3` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/leedave/flipper-zero-meal-pager" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Sub-GHz → Restaurant Pager Trigger`; в `Settings` выберите `Pager Type:`, `Signal Repeat` (`1`–`10`; `0` ничего не отправляет), `First/Last Station` (рекомендуется ≤10) и `First/Last Pager` (обычно `0`–`31`).
- Выберите `Send Data`, чтобы отправить вызовы по диапазону (поддерживается `5V` на контакте 1 GPIO для внешних RF-плат); мигающий жёлтый светодиод — генерация кодов, мигающий фиолетовый — передача.
- Задавайте небольшие диапазоны станций и пейджеров, чтобы сгенерированные сигналы не исчерпали ОЗУ; данные приложения и `.sub`-файлы хранятся в `/ext/apps_data/meal_pager` и `/ext/subghz`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/leedave/flipper-zero-meal-pager)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/meal_pager)
- [← Все приложения паков](/ru/apps/pack/)
