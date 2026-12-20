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

- Відкрийте `Apps → Tools → Clocks → DCF77 Transmitter`, виберіть сигнал часу (`DCF77`, `WWVB`, `MSF`, `JJY`, `BPC`, `BSF` або `HBG`) у `Signal & LF` і натисніть `Start`.
- У `Advanced` налаштуйте `Time warp` (пауза, зворотний хід або масштабування швидкості часу), `Tx Ratio` чи власну НЧ-частоту (`20–200 kHz`).
- Увімкніть виходи `SubGHz` або `Debug` (налаштовуваний GPIO baseband/RF, LED, зумер); налаштування зберігаються у `/ext/apps_data/dcf77`.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/arha/flipper-dcf77)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/dcf77)
- [← Усі застосунки пакетів](/ua/apps/pack/)
