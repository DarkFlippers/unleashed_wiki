---
title: "Flashlight"
description: "Подаёт 3,3 В на пин 7/C3 при нажатии OK и оставляет питание включённым после выхода из приложения."
pack: extra
category: "GPIO"
appid: "flashlight"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper-flashlight", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-flashlight"]
---
# Flashlight

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flashlight.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Подаёт 3,3 В на пин 7/C3 при нажатии OK и оставляет питание включённым после выхода из приложения.

![Скриншот Flashlight на Flipper Zero](/pack/screens/flashlight.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Путь на SD** | `/ext/apps/GPIO/flashlight.fap` |
| **Автор** | @xMasterX |
| **Версия** | `1.3` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/flashlight) |

## Как пользоваться

- Подключите внешний светодиод между контактом 7 Flipper (`C3`) на `+` и контактом `GND`.
- Откройте `Apps → GPIO → Flashlight` и нажмите `OK`, чтобы подать 3.3V на контакт 7 (`C3`); питание остаётся включённым после выхода из приложения.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/xMasterX/flipper-flashlight)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-flashlight)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flashlight)
- [← Все приложения паков](/ru/apps/pack/)
