---
title: "ServoTester"
description: "Тестер сервоприводов с выводом ШИМ на пин A7. Доступны режимы: Ручной (Manual), Центр (Center) и Авто (Auto)."
pack: extra
category: "GPIO"
appid: "servotester"
lastUpdated: false
original: ["https://github.com/spin7ion/flipper-servotester", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/servotester"]
---
# ServoTester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/servotester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Тестер сервоприводов с выводом ШИМ на пин A7. Доступны режимы: Ручной (Manual), Центр (Center) и Авто (Auto).

![Скриншот ServoTester на Flipper Zero](/pack/screens/servotester.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Testers` |
| **Путь на SD** | `/ext/apps/GPIO/Testers/servotester.fap` |
| **Автор** | Alexander Semion |
| **Версия** | `1.2` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/servotester) |

## Как пользоваться

- Подключите сигнальный провод ШИМ сервопривода к контакту `A7` Flipper (и 5V на контакте 1 / GND при питании маломощного сервопривода от Flipper).
- Откройте `Apps → GPIO → Testers → ServoTester` и переключайтесь между режимами `Manual`, `Center` и `Auto` для проверки сервопривода.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/spin7ion/flipper-servotester)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/servotester)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/servotester)
- [← Все приложения паков](/ru/apps/pack/)
