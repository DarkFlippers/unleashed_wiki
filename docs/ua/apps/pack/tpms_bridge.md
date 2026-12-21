---
title: "TPMS Bridge"
description: "Зчитує датчики тиску в шинах автомобілів: 39 протоколів, тиск, температура, рівень сигналу."
pack: extra
category: "Sub-GHz"
appid: "tpms_bridge"
lastUpdated: false
original: ["https://github.com/VishovVladimir/flipper-zero-tpms", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/tpms_bridge"]
---
# TPMS Bridge

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tpms_bridge.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Зчитує датчики тиску в шинах автомобілів: 39 протоколів, тиск, температура, рівень сигналу.

![Скриншот TPMS Bridge на Flipper Zero](/pack/screens/tpms_bridge.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Sub-GHz |
| **Підтека** | `Sensors` |
| **Шлях на SD** | `/ext/apps/Sub-GHz/Sensors/tpms_bridge.fap` |
| **Автор** | Vishov Vladimir |
| **Версія** | `1.1` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/tpms_bridge) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/VishovVladimir/flipper-zero-tpms" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Sub-GHz → Sensors → TPMS Bridge`, щоб одночасно сканувати 39 автомобільних протоколів TPMS через CC1101.
- Переглядайте виявлені датчики з рівнями сигналу на екрані та відкривайте будь-який запис для перегляду тиску, температури й деталей.
- Декодовані кадри також потоково надсилаються як JSON по рядках через USB CLI для побудови графіків на ПК та експорту в CSV.
- Примітка: Jeep/Citroen і Schrader 3039/Subaru SMD3MA4 мають схожі формати кадрів, що може масштабувати відображуваний тиск.

## Примітки пакету

Зчитує датчики тиску в шинах TPMS.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/VishovVladimir/flipper-zero-tpms)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/tpms_bridge)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/tpms_bridge)
- [← Усі застосунки пакетів](/ua/apps/pack/)
