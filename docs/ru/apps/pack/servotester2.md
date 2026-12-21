---
title: "Servo Tester 2"
description: "Тестер сервоприводов с выводом ШИМ-сигнала через пин A7."
pack: extra
category: "GPIO"
appid: "servotester2"
lastUpdated: false
original: ["https://github.com/mhasbini/ServoTesterApp/tree/master", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ServoTesterApp"]
---
# Servo Tester 2

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/servotester2.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Тестер сервоприводов с выводом ШИМ-сигнала через пин A7.

![Скриншот Servo Tester 2 на Flipper Zero](/pack/screens/servotester2.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Testers` |
| **Путь на SD** | `/ext/apps/GPIO/Testers/servotester2.fap` |
| **Автор** | @mhasbini |
| **Версия** | `1.0` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/mhasbini/ServoTesterApp/tree/master" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите сигнальный провод ШИМ сервопривода к `A7` Flipper, а питание сервопривода — с общей землёй `GND` с Flipper.
- Откройте `Apps → GPIO → Testers → Servo Tester 2` и переключайтесь кнопками `Up`/`Down` между режимами `Manual`, `Center` и `Sweep`.
- В режиме `Manual` (0°–180°) нажмите `Left` для увеличения угла на 10° и `Right` для уменьшения на 10°.
- `Center` устанавливает сервопривод в 90°; `Sweep` попеременно переводит его между 0° и 180° каждую секунду.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/mhasbini/ServoTesterApp/tree/master)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ServoTesterApp)
- [← Все приложения паков](/ru/apps/pack/)
