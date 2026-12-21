---
title: "CAN Commander"
description: "Інструмент діагностики та аналізу шини CAN для зовнішніх модулів MCP2515/CAN: перехоплення фреймів, надсилання повідомлень і перегляд трафіку шини."
pack: extra
category: "GPIO"
appid: "can_commander"
lastUpdated: false
original: ["https://github.com/MatthewKuKanich/CAN_Commander", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander"]
---
# CAN Commander

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/can_commander.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Інструмент діагностики та аналізу шини CAN для зовнішніх модулів MCP2515/CAN: перехоплення фреймів, надсилання повідомлень і перегляд трафіку шини.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Шлях на SD** | `/ext/apps/GPIO/can_commander.fap` |
| **Автор** | MatthewKuKanich |
| **Версія** | `2.3` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/MatthewKuKanich/CAN_Commander" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть плату ESP32 CAN Commander (двошинну Rabbit Labs або саморобну ESP32-S3 + `SN65HVD230` для `CAN0` та опціонально `MCP2517FD`/`MCP2518FD`/`MCP2515` для `CAN1`) через UART (`TX` 13 / `RX` 14) і `5V` (пін 1).
- Відкрийте `Apps → GPIO → CAN Commander`, щоб налаштувати шини й фільтри `CAN0`/`CAN1`, переглядати живі панелі приладів, надсилати OBD-II-запити або відтворювати/ін'єктувати CAN-кадри (одночасно працює один інструмент).
- Зберігайте параметри `.cfg`, профілі декодування DBC (`.dbcprof`) і профілі Smart Injection (`.injprof`) у `/ext/apps_data/can_commander/`.
- Прошивка ESP32 також надає ті самі інструменти через USB serial або опціональний Wi-Fi TCP CLI (типово вимкнений).

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/MatthewKuKanich/CAN_Commander)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander)
- [← Усі застосунки пакетів](/ua/apps/pack/)
