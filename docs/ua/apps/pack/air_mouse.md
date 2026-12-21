---
title: "[BMI/LSM] Air Mouse"
description: "Керуйте курсором миші ПК нахилом Flipper Zero за допомогою зовнішнього IMU-датчика BMI160 або LSM6DS3 через GPIO."
pack: extra
category: "GPIO"
appid: "air_mouse"
lastUpdated: false
original: ["https://github.com/ginkage/FlippAirMouse/", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse"]
---
# [BMI/LSM] Air Mouse

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/air_mouse.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / VGM</span>
</div>

Керуйте курсором миші ПК нахилом Flipper Zero за допомогою зовнішнього IMU-датчика BMI160 або LSM6DS3 через GPIO.

![Скриншот [BMI/LSM] Air Mouse на Flipper Zero](/pack/screens/air_mouse.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `VGM` |
| **Шлях на SD** | `/ext/apps/GPIO/VGM/air_mouse.fap` |
| **Автор** | ginkage |
| **Версія** | `1.4` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/air_mouse) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/ginkage/FlippAirMouse" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть підтримуваний I2C IMU (`BMI160` за адресою `0x69`, `LSM6DS3` за `0x6A` або `LSM6DSO` за `0x6B`) до `C0` (`SCL`), `C1` (`SDA`), `3.3V` і `GND`, а потім відкрийте `Apps → GPIO → VGM → [BMI/LSM] Air Mouse`.
- Покладіть Flipper рівно й нерухомо, виконайте `Calibration` (2 секунди, зберігається в `/ext/apps_data/air_mouse/calibration.data`), потім виберіть `USB` або `Bluetooth` (`Clear Bluetooth Pairings` для повторного сполучення).
- Тримайте Flipper кнопками до екрана та рухайте ним у повітрі для переміщення курсора.
- Керування: `Up` — лівий клік, `Down` — правий клік, `OK` — середній клік, а `Left`/`Right` — прокручування.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/ginkage/FlippAirMouse/)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/air_mouse)
- [← Усі застосунки пакетів](/ua/apps/pack/)
