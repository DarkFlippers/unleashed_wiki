---
title: "Sub Duplicate Finder"
description: "Пошук та очищення дублікатів файлів .sub у сховищі."
pack: extra
category: "Sub-GHz"
appid: "sub_dup_finder"
lastUpdated: false
original: ["https://github.com/Endika/flipper-sub-dup", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_sub_dup"]
---
# Sub Duplicate Finder

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sub_dup_finder.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Files</span>
</div>

Пошук та очищення дублікатів файлів .sub у сховищі.

![Скриншот Sub Duplicate Finder на Flipper Zero](/pack/screens/sub_dup_finder.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Sub-GHz |
| **Підтека** | `Files` |
| **Шлях на SD** | `/ext/apps/Sub-GHz/Files/sub_dup_finder.fap` |
| **Автор** | Endika |
| **Версія** | `1.3.1` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/sub_dup_finder) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/Endika/flipper-sub-dup" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Sub-GHz → Files → Sub Duplicate Finder`, виберіть `Folder:` (`..` піднімає вище) і натисніть `[Use this folder]` (зберігається між запусками, типово `/ext/subghz`).
- Запустіть `Find Duplicates`, щоб просканувати файли `*.sub` на одному рівні у вибраній папці (підпапки не скануються; макс. 128 файлів за сканування).
- Кандидати зіставляються за CRC32 і розміром, після чого перевіряються побайтово, перш ніж `Delete` видалить вибраний `.sub`-файл із SD-карти.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/Endika/flipper-sub-dup)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_sub_dup)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/sub_dup_finder)
- [← Усі застосунки пакетів](/ua/apps/pack/)
