---
title: "AmiTool"
description: "Інструментарій NTAG215 для Flipper Zero для роботи з мітками, що використовуються в ігрових консолях."
pack: extra
category: "NFC"
appid: "ami_tool"
lastUpdated: false
original: ["https://github.com/Firefox2100/ami-tool", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ami_tool"]
---
# AmiTool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ami_tool.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC / Gaming</span>
</div>

Інструментарій NTAG215 для Flipper Zero для роботи з мітками, що використовуються в ігрових консолях.

![Скриншот AmiTool на Flipper Zero](/pack/screens/ami_tool.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | NFC |
| **Підтека** | `Gaming` |
| **Шлях на SD** | `/ext/apps/NFC/Gaming/ami_tool.fap` |
| **Автор** | Firefox2100 |
| **Версія** | `0.3.0` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/Firefox2100/ami-tool" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → NFC → Gaming → AmiTool` і виберіть `Read`, `Generate` (`Select by Name` або `Select by Games`) чи `Blank Tag Emulation`.
- Покладіть власний файл `key_retail.bin` у `/ext/apps_data/ami_tool`, щоб увімкнути генерацію персонажів і рандомізацію `Change UID` (у комплект не входить).
- Для завантаженої мітки виберіть `Emulate`, `Write to Tag` (чиста `NTAG215`), `Change UID`, `Usage Info` або `Save to Storage` як `.nfc`; згенеровані мітки спочатку порожні без даних власника чи гри.
- Прикладайте задню панель Flipper до зчитувача консолі або фізичної мітки під час емуляції чи запису й спершу робіть резервні копії важливих міток.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/Firefox2100/ami-tool)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ami_tool)
- [← Усі застосунки пакетів](/ua/apps/pack/)
