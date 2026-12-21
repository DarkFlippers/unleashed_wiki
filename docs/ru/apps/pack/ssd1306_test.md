---
title: "SSD1306 Test"
description: "Диагностический инструмент для I2C OLED-дисплеев SSD1306 (128×64, монохромных и с жёлтой полосой)."
pack: extra
category: "GPIO"
appid: "ssd1306_test"
lastUpdated: false
original: ["https://github.com/martinbogo/ssd1306_test", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssd1306_test"]
---
# SSD1306 Test

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ssd1306_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Displays</span>
</div>

Диагностический инструмент для I2C OLED-дисплеев SSD1306 (128×64, монохромных и с жёлтой полосой).

![Скриншот SSD1306 Test на Flipper Zero](/pack/screens/ssd1306_test.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Displays` |
| **Путь на SD** | `/ext/apps/GPIO/Displays/ssd1306_test.fap` |
| **Автор** | martin bogomolni |
| **Версия** | `1.1` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/ssd1306_test) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/martinbogo/ssd1306_test" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите OLED-дисплей SSD1306: `VCC` → `3.3V` (`pin 9`), `GND` → `pin 18`, `SCL` → `C0` (`pin 16`), `SDA` → `C1` (`pin 15`) (линии I2C должны быть рассчитаны на 3.3V).
- Откройте `Apps → GPIO → Displays → SSD1306 Test` для автоопределения адреса I2C и запуска диагностики или экрана часов и статуса.
- Проверяйте пиксели и разметку тестовыми шаблонами (белый/чёрный, шахматная доска, линии, рамка, цветовые зоны, заливка страниц, градиент, фигуры/текст) и 8-скоростной аппаратной прокруткой.
- Настраивайте контраст (`0`–`255`), команды инверсии/отражения/питания или переключайте монохромный и двухцветный режим; состояние сохраняется в `/ext/apps_data/ssd1306_test`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/martinbogo/ssd1306_test)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssd1306_test)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/ssd1306_test)
- [← Все приложения паков](/ru/apps/pack/)
