---
title: "I2C BMS Reader"
description: "Зчитувач і сервісний інструмент SBS-акумуляторів із контролерами TI BQ30/BQ40."
pack: extra
category: "GPIO"
appid: "battery_reader"
lastUpdated: false
original: ["https://github.com/gazirov/battery_reader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader"]
---
# I2C BMS Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/battery_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Зчитувач і сервісний інструмент SBS-акумуляторів із контролерами TI BQ30/BQ40.

![Скриншот I2C BMS Reader на Flipper Zero](/pack/screens/battery_reader.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Шлях на SD** | `/ext/apps/GPIO/battery_reader.fap` |
| **Автор** | gazirov |
| **Версія** | `0.4.0` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/gazirov/battery_reader" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть інтерфейс SMBus/I2C смарт-батареї (лише 3.3V-логіка) до пінів Flipper `C0` (пін 16, `SCL`), `C1` (пін 15, `SDA`) і `GND`; живіть батарею від власного пакета, ніколи не від GPIO Flipper.
- Відкрийте `Apps → GPIO → I2C BMS Reader`, щоб сканувати шину, зчитувати показники SBS (напруга, струм, заряд, ємність, цикли, напруги по комірках) та експортувати звіти з датою на SD-карту.
- Автоматично визначає профілі DJI `BQ40z307`/`BQ9003` і `BQ30z55`/`BQ30z554` із пресетами DJI/TI `Unseal` і `Full Access`, підтвердженням утриманням для `Clear PF` та `Seal / Reset Access`.
- Безпека: усуньте фізичні несправності перед очищенням PF, завжди виконуйте повторне блокування (seal) після обслуговування й уникайте пошкоджених акумуляторів; запис у BQ30 блокується, якщо будь-яка комірка `< 3600 mV`, `> 4400 mV` або розбаланс `> 200 mV`.

## Примітки пакету

Зчитувач/сервісний інструмент SBS-акумуляторів для контролерів TI BQ30/BQ40 (через I2C).

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/gazirov/battery_reader)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader)
- [← Усі застосунки пакетів](/ua/apps/pack/)
