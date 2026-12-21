---
title: "[BMI/LSM] Air Mouse"
description: "Управление курсором компьютерной мыши наклонами Flipper Zero с помощью внешнего IMU-датчика BMI160 или LSM6DS3 через GPIO."
pack: extra
category: "GPIO"
appid: "air_mouse"
lastUpdated: false
original: ["https://github.com/ginkage/FlippAirMouse/", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse"]
---
# [BMI/LSM] Air Mouse

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/air_mouse.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / VGM</span>
</div>

Управление курсором компьютерной мыши наклонами Flipper Zero с помощью внешнего IMU-датчика BMI160 или LSM6DS3 через GPIO.

![Скриншот [BMI/LSM] Air Mouse на Flipper Zero](/pack/screens/air_mouse.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `VGM` |
| **Путь на SD** | `/ext/apps/GPIO/VGM/air_mouse.fap` |
| **Автор** | ginkage |
| **Версия** | `1.4` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/air_mouse) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/ginkage/FlippAirMouse" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите поддерживаемый I2C IMU-датчик (`BMI160` на `0x69`, `LSM6DS3` на `0x6A` или `LSM6DSO` на `0x6B`) к `C0` (`SCL`), `C1` (`SDA`), `3.3V` и `GND`, затем откройте `Apps → GPIO → VGM → [BMI/LSM] Air Mouse`.
- Положите Flipper ровно и неподвижно, запустите `Calibration` (2 секунды, сохраняется в `/ext/apps_data/air_mouse/calibration.data`), затем выберите `USB` или `Bluetooth` (`Clear Bluetooth Pairings` для повторного сопряжения).
- Держите Flipper кнопками к экрану и двигайте им в воздухе для перемещения курсора.
- Управление: `Up` — левый клик, `Down` — правый клик, `OK` — средний клик, `Left`/`Right` — прокрутка.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/ginkage/FlippAirMouse/)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/air_mouse)
- [← Все приложения паков](/ru/apps/pack/)
