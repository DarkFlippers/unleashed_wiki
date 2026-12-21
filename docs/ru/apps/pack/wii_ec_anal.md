---
title: "Wii EC Analyser"
description: "Приложение для тестирования контроллеров расширения Wii (Wii Extension Controllers)."
pack: extra
category: "GPIO"
appid: "wii_ec_anal"
lastUpdated: false
original: ["https://github.com/csBlueChip/FlipperZero_WiiEC", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wii_ec_anal"]
---
# Wii EC Analyser

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wii_ec_anal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Приложение для тестирования контроллеров расширения Wii (Wii Extension Controllers).

![Скриншот Wii EC Analyser на Flipper Zero](/pack/screens/wii_ec_anal.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Testers` |
| **Путь на SD** | `/ext/apps/GPIO/Testers/wii_ec_anal.fap` |
| **Автор** | @csBlueChip |
| **Версия** | `1.0` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/csBlueChip/FlipperZero_WiiEC" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите контроллер расширения Wii (через переходник WiiChuck/Nunchucky) к I2C Flipper: `+3V3`→`pin 9`, `SCL`→`C0` (`pin 16`), `SDA`→`C1` (`pin 15`), `GND`→`pin 18`.
- Внимание: у адаптеров WiiChuck/Nunchucky нет ключа от переполюсовки — дважды проверьте ориентацию контактов перед подключением.
- Откройте `Apps → GPIO → Testers → Wii EC Analyser` (заставка убирается любой кнопкой или через 3.5 с) для тестирования и калибровки оригинальных Nunchuck и Classic Controller.
- Работают только контроллеры с поддержкой инициализации без шифрования; на экране ожидания `Left` показывает заставку, `Back` выходит.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/csBlueChip/FlipperZero_WiiEC)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wii_ec_anal)
- [← Все приложения паков](/ru/apps/pack/)
