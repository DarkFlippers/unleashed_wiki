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

- Підключіть зовнішній IMU-датчик BMI160 або LSM6DS3 через I2C (`C0` SCL, `C1` SDA, `3.3V`, `GND`), а потім відкрийте `Apps → GPIO → VGM → [BMI/LSM] Air Mouse`.
- Спочатку виконайте `Calibration` (зберігається в `/ext/apps_data/air_mouse/calibration.data`), потім виберіть `Bluetooth` або `USB` для керування курсором нахилами.
- Скористайтеся `Clear Bluetooth Pairings` під час сполучення з новим хостом.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/ginkage/FlippAirMouse/)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/air_mouse)
- [← Усі застосунки пакетів](/ua/apps/pack/)
