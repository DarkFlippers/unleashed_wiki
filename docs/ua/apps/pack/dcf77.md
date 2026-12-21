---
title: "DCF77 Transmitter"
description: "Лабораторія емуляції радіогодинників із підтримкою DCF77, MSF, WWVB, JJY та інших стандартів, а також розширеним налагодженням."
pack: extra
category: "Tools"
appid: "dcf77"
lastUpdated: false
original: ["https://github.com/arha/flipper-dcf77", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77"]
---
# DCF77 Transmitter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dcf77.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Інструменти / Clocks</span>
</div>

Лабораторія емуляції радіогодинників із підтримкою DCF77, MSF, WWVB, JJY та інших стандартів, а також розширеним налагодженням.

![Скриншот DCF77 Transmitter на Flipper Zero](/pack/screens/dcf77.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Інструменти |
| **Підтека** | `Clocks` |
| **Шлях на SD** | `/ext/apps/Tools/Clocks/dcf77.fap` |
| **Автор** | @arha |
| **Версія** | `2.0` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/dcf77) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/arha/flipper-dcf77" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Tools → Clocks → DCF77 Transmitter`, виберіть протокол (`DCF77`, `WWVB`, `MSF`, `JJY`, `BPC`, `BSF` або `HBG`) у `Signal & LF` і натисніть `Start`.
- Використовуйте `Advanced` для `Time warp` (пауза, реверс або масштабування хвилин за реальну секунду), `Tx Ratio` (`x/y` кадрів для імітації слабкого прийому) або власної LF-частоти (`20–200 kHz`).
- Внутрішня дальність LF на `77.5 kHz` дуже мала; спробуйте `125 kHz` (резонансна частота Flipper) впритул до годинника або підключіть налаштований феритовий стрижень/транзисторний драйвер до RF-виходу GPIO.
- Увімкніть виходи `SubGHz` (чутно на портативному радіо) або `Debug` (налаштовуваний GPIO baseband/RF, світлодіод, зумер); параметри зберігаються у `/ext/apps_data/dcf77`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/arha/flipper-dcf77)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/dcf77)
- [← Усі застосунки пакетів](/ua/apps/pack/)
