---
title: "Lightmeter"
description: "Экспонометр для фотографии."
pack: base
category: "GPIO"
appid: "lightmeter"
lastUpdated: false
original: ["https://github.com/oleksiikutuzov/flipperzero-lightmeter", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/lightmeter"]
---
# Lightmeter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lightmeter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Экспонометр для фотографии.

![Скриншот Lightmeter на Flipper Zero](/pack/screens/lightmeter.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | GPIO |
| **Подпапка** | `Sensors` |
| **Путь на SD** | `/ext/apps/GPIO/Sensors/lightmeter.fap` |
| **Автор** | Oleksii Kutuzov |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/lightmeter) |

## Как пользоваться

- Подключите I2C-датчик освещённости BH1750 или MAX44009 к `3.3V`, `GND`, `C0` (`SCL`) и `C1` (`SDA`) (сверьтесь с `Help and Pinout`).
- Откройте `Apps → GPIO → Sensors → Lightmeter` и выберите параметры `Sensor`, `I2C address` и `Resolution`.
- Настройте `ISO`, `ND factor` и `Diffusion dome` для расчёта экспозиции или включите `Lux meter only` для вывода чистых значений в люксах.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/oleksiikutuzov/flipperzero-lightmeter)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/lightmeter)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/lightmeter)
- [← Все приложения паков](/ru/apps/pack/)
