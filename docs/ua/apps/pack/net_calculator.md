---
title: "Net Calculator"
description: "Офлайн-калькулятор підмереж IPv4 VLSM."
pack: extra
category: "Tools"
appid: "net_calculator"
lastUpdated: false
original: ["https://www.wolfror.com/products/netcalculator-for-flipper-zero", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/net_calculator"]
---
# Net Calculator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/net_calculator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Інструменти</span>
</div>

Офлайн-калькулятор підмереж IPv4 VLSM.

![Скриншот Net Calculator на Flipper Zero](/pack/screens/net_calculator.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Інструменти |
| **Шлях на SD** | `/ext/apps/Tools/net_calculator.fap` |
| **Автор** | WolfRor |
| **Версія** | `1.0` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/net_calculator) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/WolfRorDev/Net-Calculator-for-Flipper-Zero" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Tools → Net Calculator`, задайте базову мережу `IP` (4 десяткові октети, автонормалізація до адреси мережі) і `Prefix` (від `/8` до `/30`).
- Виберіть `Add host request`, щоб додати до 16 запитів на кількість хостів у підмережах (автоматично сортуються від найбільшого до найменшого з перевіркою переповнення).
- Відкрийте `Requests` (`Up`/`Down` для вибору, `OK` для видалення), щоб змінити список, або виберіть `Reset` для очищення всіх записів.
- Натисніть `Calculate` для офлайн-розрахунку адрес мережі IPv4 VLSM, першого й останнього доступного хоста та широкомовної адреси.

## Примітки пакету

Калькулятор IP-підмереж і мереж.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://www.wolfror.com/products/netcalculator-for-flipper-zero)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/net_calculator)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/net_calculator)
- [← Усі застосунки пакетів](/ua/apps/pack/)
