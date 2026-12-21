---
title: "MQ-3 Alcometer"
description: "Алкотестер на базе датчика MQ-3 с динамической калибровкой нуля и шкалой степени опьянения."
pack: extra
category: "GPIO"
appid: "alcohol_sensor"
lastUpdated: false
original: ["https://github.com/serjantlk/MQ-3-Alcometer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer"]
---
# MQ-3 Alcometer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/alcohol_sensor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Алкотестер на базе датчика MQ-3 с динамической калибровкой нуля и шкалой степени опьянения.

![Скриншот MQ-3 Alcometer на Flipper Zero](/pack/screens/alcohol_sensor.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Sensors` |
| **Путь на SD** | `/ext/apps/GPIO/Sensors/alcohol_sensor.fap` |
| **Автор** | Serjantlk |
| **Версия** | `1.0.0` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/serjantlk/MQ-3-Alcometer" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите модуль MQ-3: `VCC` → контакт 1 (`5V`), `GND` → контакт 8 (`GND`), `HEATER` → `A7` (контакт 2), `AOUT` → `C3` (контакт 7, АЦП; используйте делитель напряжения, чтобы сигнал на `AOUT` не превышал `2.048V`).
- Откройте `Apps → GPIO → Sensors → MQ-3 Alcometer`, нажмите `OK` для 30-секундного прогрева с автокалибровкой нуля, затем снова нажмите `OK` и дуйте во время 10-секундного замера.
- На экране отображается пиковая концентрация, 5-уровневая шкала опьянения (от `Sober` до `Critical`) и расчётное время протрезвления; нагреватель отключается автоматически через 60 с простоя.
- Управление: `OK` запускает новый тест, `Back` возвращается/выходит, `Left` открывает журнал замеров (`Up`/`Down` прокрутка, `OK` очистка с подтверждением).
- Результаты дописываются в `/ext/apps_data/alcohol_sensor/measuring.log` в формате `DD.MM.YY HH:MM - X.XXX mg/l`.

## Заметки пака

Алкотестер, работает с внешним модулем датчика алкоголя MQ-3.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/serjantlk/MQ-3-Alcometer)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer)
- [← Все приложения паков](/ru/apps/pack/)
