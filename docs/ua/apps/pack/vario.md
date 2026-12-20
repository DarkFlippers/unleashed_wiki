---
title: "[BME280] Vario"
description: "Варіометр для парапланеризму та походів на основі датчика тиску BME280."
pack: extra
category: "GPIO"
appid: "vario"
lastUpdated: false
original: ["https://github.com/xumbax/flipper-vario", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario"]
---
# [BME280] Vario

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/vario.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Варіометр для парапланеризму та походів на основі датчика тиску BME280.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Sensors` |
| **Шлях на SD** | `/ext/apps/GPIO/Sensors/vario.fap` |
| **Автор** | xumbax |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

- Підключіть барометричний датчик BME280 через I2C (`C0` SCL, `C1` SDA, `3.3V`, `GND`).
- Відкрийте `Apps → GPIO → Sensors → [BME280] Vario`, щоб відстежувати вертикальну швидкість і висоту; логи сесій зберігаються в `/ext/VarioLog.csv`.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/xumbax/flipper-vario)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario)
- [← Усі застосунки пакетів](/ua/apps/pack/)
