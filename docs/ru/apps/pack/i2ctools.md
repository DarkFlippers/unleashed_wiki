---
title: "[GPIO] i2c Tools"
description: "Набор инструментов для работы с шиной I2C на Flipper Zero."
pack: base
category: "GPIO"
appid: "i2ctools"
lastUpdated: false
original: ["https://github.com/NaejEL/flipperzero-i2ctools", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_i2ctools"]
---
# [GPIO] i2c Tools

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/i2ctools.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Набор инструментов для работы с шиной I2C на Flipper Zero.

![Скриншот [GPIO] i2c Tools на Flipper Zero](/pack/screens/i2ctools.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | GPIO |
| **Путь на SD** | `/ext/apps/GPIO/i2ctools.fap` |
| **Автор** | @NaejEL |
| **Версия** | `1.1` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/i2ctools) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/NaejEL/flipperzero-i2ctools" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите целевое устройство I2C на `3.3V` к `C0` (`SCL`, контакт 16), `C1` (`SDA`, контакт 15) и `GND`; используйте I2C-изолятор вроде `ISO1541`, если не уверены в уровне напряжения шины.
- Откройте `Apps → GPIO → [GPIO] i2c Tools`, чтобы запустить `Scanner` (поиск адресов устройств), `Sender` (отправка команд и чтение ответов) или сниффер трафика шины.

## Заметки пака

C0 -> SCL / C1 -> SDA / GND -> GND.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/NaejEL/flipperzero-i2ctools)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_i2ctools)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/i2ctools)
- [← Все приложения паков](/ru/apps/pack/)
