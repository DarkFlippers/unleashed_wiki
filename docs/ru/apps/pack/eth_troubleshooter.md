---
title: "[W5500] Ethernet"
description: "Проверка Ethernet-подключения с помощью модуля W5500 и Flipper Zero."
pack: extra
category: "GPIO"
appid: "eth_troubleshooter"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/eth_troubleshooter"]
---
# [W5500] Ethernet

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/eth_troubleshooter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Проверка Ethernet-подключения с помощью модуля W5500 и Flipper Zero.

![Скриншот [W5500] Ethernet на Flipper Zero](/pack/screens/eth_troubleshooter.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Testers` |
| **Путь на SD** | `/ext/apps/GPIO/Testers/eth_troubleshooter.fap` |
| **Автор** | @karasevia & @arag0re & @xMasterX |
| **Версия** | `1.2` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/eth_troubleshooter) |

## Как пользоваться

- Подключите модуль W5500 Lite к GPIO: MOSI→`A7`(2), MISO→`A6`(3), CS→`A4`(4), SCK→`B3`(5), RST→`C3`(7), 3V3→контакт 9, GND→контакт 8/11.
- Подключите кабель RJ45 и откройте `Apps → GPIO → Testers → [W5500] Ethernet`, чтобы задать MAC, получить IP по DHCP и пинговать хосты.
- Конфигурация и логи сохраняются в виде `.txt`-файлов в `/ext/apps_data/eth_troubleshooter/`.

## Заметки пака

С исправлениями от arag0re (подробности в ReadMe) + исправления SPI и интерфейса от @xMasterX.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/xMasterX/all-the-plugins)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/eth_troubleshooter)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/eth_troubleshooter)
- [← Все приложения паков](/ru/apps/pack/)
