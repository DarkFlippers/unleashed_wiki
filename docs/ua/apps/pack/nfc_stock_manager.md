---
title: "NFC Stock Manager"
description: "Облік та інвентаризація товарів за допомогою NFC-міток."
pack: extra
category: "NFC"
appid: "nfc_stock_manager"
lastUpdated: false
original: ["https://github.com/Endika/flipper-nfc-stock", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_stock"]
---
# NFC Stock Manager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_stock_manager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Облік та інвентаризація товарів за допомогою NFC-міток.

![Скриншот NFC Stock Manager на Flipper Zero](/pack/screens/nfc_stock_manager.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | NFC |
| **Шлях на SD** | `/ext/apps/NFC/nfc_stock_manager.fap` |
| **Автор** | Endika |
| **Версія** | `0.1.7` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/nfc_stock_manager) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/Endika/flipper-nfc-stock" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → NFC → NFC Stock Manager` і виберіть `Scan tag`, щоб відкрити наявну позицію за UID (редагування залишку, мінімального запасу й розташування) або створити нову.
- Переглядайте `Inventory`, щоб відкривати список, `Edit` або `Delete` позиції, або скористайтеся `Reset stock to 0` / `Clear all inventory`, щоб почати з чистого аркуша.
- У `Settings → Select warehouse` запускайте `New database`, `Switch existing` або `Rename current` для файлів `.bin` у `/ext/apps_data/nfc_stock_manager` (`default.bin`, `active_db.txt`).
- Виконайте `Settings → Export CSV`, щоб експортувати активну базу складу у `.csv`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/Endika/flipper-nfc-stock)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_stock)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/nfc_stock_manager)
- [← Усі застосунки пакетів](/ua/apps/pack/)
