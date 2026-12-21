---
title: "SH1106 Test"
description: "Диагностический инструмент для I2C OLED-дисплеев SH1106 128×64."
pack: extra
category: "GPIO"
appid: "gbhobbytech_sh1106_test"
lastUpdated: false
original: ["https://github.com/gbhobbytech/ssd1306_test", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_sh1106_test"]
---
# SH1106 Test

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gbhobbytech_sh1106_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Displays</span>
</div>

Диагностический инструмент для I2C OLED-дисплеев SH1106 128×64.

![Скриншот SH1106 Test на Flipper Zero](/pack/screens/gbhobbytech_sh1106_test.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Displays` |
| **Путь на SD** | `/ext/apps/GPIO/Displays/gbhobbytech_sh1106_test.fap` |
| **Автор** | gbhobbytech |
| **Версия** | `0.5` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/gbhobbytech_sh1106_test) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/gbhobbytech/ssd1306_test" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите I2C OLED-дисплей SH1106 128×64 к `GND` (контакт 18), `3.3V` (контакт 9), `SCL` `C0` (контакт 16) и `SDA` `C1` (контакт 15); линии данных I2C должны работать на логике `3.3V` (избегайте `5V`, если это не требуется только для VCC).
- Откройте `Apps → GPIO → Displays → SH1106 Test`, чтобы запустить I2C-сканер/автоопределение, тест FPS, экран часов и статуса (батарея/дата/имя устройства с учётом жёлтой полосы) и тесты битых пикселей/сетки/цветовых зон.
- Настраивайте контраст (`0`–`255`), инверсию, отражение по H/V, принудительное включение всех пикселей, питание, монохромный/двухцветный режим или 8-скоростную аппаратную прокрутку; состояние сохраняется в `/ext/apps_data/gbhobbytech_sh1106_test`.

## Заметки пака

Диагностика I2C OLED SH1106 128×64 — экран часов/статуса, тестовые шаблоны, сканер I2C, тест FPS и программная прокрутка (порт SSD1306 Test от martin bogomolni).

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/gbhobbytech/ssd1306_test)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_sh1106_test)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/gbhobbytech_sh1106_test)
- [← Все приложения паков](/ru/apps/pack/)
