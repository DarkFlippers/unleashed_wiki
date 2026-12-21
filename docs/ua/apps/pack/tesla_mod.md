---
title: "Tesla Mod"
description: "Інструментарій для шини CAN автомобілів Tesla — обхід регіонального обмеження FSD, вимкнення нагадувань, панель BMS та інше. Потребує CAN-модуля."
pack: extra
category: "GPIO"
appid: "tesla_mod"
lastUpdated: false
original: ["https://github.com/hypery11/flipper-tesla-fsd", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod"]
---
# Tesla Mod

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tesla_mod.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Інструментарій для шини CAN автомобілів Tesla — обхід регіонального обмеження FSD, вимкнення нагадувань, панель BMS та інше. Потребує CAN-модуля.

![Скриншот Tesla Mod на Flipper Zero](/pack/screens/tesla_mod.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Шлях на SD** | `/ext/apps/GPIO/tesla_mod.fap` |
| **Автор** | hypery11 |
| **Версія** | `2.16.1` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/hypery11/flipper-tesla-fsd" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть плату розширення CAN до GPIO Flipper (`A4`, `A6`, `A7`, `B3`) та приєднайтеся до шини CAN автомобіля Tesla (Model 3/Y/S/X).
- Відкрийте `Apps → GPIO → Tesla Mod` і виберіть `HW3`, `HW4 (FSD V14)` або Legacy (`HW1`/`HW2`), або дозвольте `0x398` автовизначити апаратну версію.
- Користуйтеся живою панеллю BMS, діагностикою, вимкненням нагадувань керма (nag killer), перемикачами авто (`Hazard Lights`, `Auto Wipers Off`) або `TLSSC Restore` (`0x331`).
- Примітка: функції FSD потребують активної ліцензії Tesla FSD (інструменти без FSD — ні), а CAN-модифікації несуть ризик блокування за VIN; захоплення зберігаються у `/ext/apps_data/tesla_mod/captures`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/hypery11/flipper-tesla-fsd)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod)
- [← Усі застосунки пакетів](/ua/apps/pack/)
