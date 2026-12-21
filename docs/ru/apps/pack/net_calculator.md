---
title: "Net Calculator"
description: "Офлайн-калькулятор подсетей IPv4 VLSM."
pack: extra
category: "Tools"
appid: "net_calculator"
lastUpdated: false
original: ["https://www.wolfror.com/products/netcalculator-for-flipper-zero", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/net_calculator"]
---
# Net Calculator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/net_calculator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Инструменты</span>
</div>

Офлайн-калькулятор подсетей IPv4 VLSM.

![Скриншот Net Calculator на Flipper Zero](/pack/screens/net_calculator.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инструменты |
| **Путь на SD** | `/ext/apps/Tools/net_calculator.fap` |
| **Автор** | WolfRor |
| **Версия** | `1.0` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/net_calculator) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/WolfRorDev/Net-Calculator-for-Flipper-Zero" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Tools → Net Calculator`, задайте родительскую сеть `IP` (4 десятичных октета, автоматически нормализуется к адресу сети) и `Prefix` (от `/8` до `/30`).
- Выберите `Add host request`, чтобы добавить до 16 подсетей по числу хостов (автосортировка от большей к меньшей с контролем переполнения).
- Откройте `Requests` (`Up`/`Down` выбор, `OK` удаление) для правки списка или `Reset` для очистки всех записей.
- Нажмите `Calculate`, чтобы офлайн рассчитать IPv4 VLSM: адрес сети, первый/последний доступный хост и широковещательный адрес.

## Заметки пака

Калькулятор IP-подсетей и сетей.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://www.wolfror.com/products/netcalculator-for-flipper-zero)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/net_calculator)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/net_calculator)
- [← Все приложения паков](/ru/apps/pack/)
