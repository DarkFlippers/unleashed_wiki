---
title: "Sub-GHz Editor"
description: "Редактор Sub-GHz: зміна частотних пресетів, власних частот і кодів ключів у збережених файлах Sub-GHz."
pack: extra
category: "Sub-GHz"
appid: "subghz_editor"
lastUpdated: false
original: ["https://github.com/vazgen3201/flipper-subghz-editor", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/subghz_editor"]
---
# Sub-GHz Editor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_editor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Files</span>
</div>

Редактор Sub-GHz: зміна частотних пресетів, власних частот і кодів ключів у збережених файлах Sub-GHz.

![Скриншот Sub-GHz Editor на Flipper Zero](/pack/screens/subghz_editor.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Sub-GHz |
| **Підтека** | `Files` |
| **Шлях на SD** | `/ext/apps/Sub-GHz/Files/subghz_editor.fap` |
| **Автор** | Vazgen Grigoryan |
| **Версія** | `1.1` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/subghz_editor) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/vazgen3201/flipper-subghz-editor" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Sub-GHz → Files → Sub-GHz Editor` і виберіть `Open .sub File` із `/ext/subghz` (або відкрийте `.sub` напряму через File Manager).
- Переглядайте `Proto:`, перебирайте стандартні пресети частот (`315`–`915 MHz`) або вводьте власне значення в Гц/МГц із перевіркою діапазонів CC1101 (`300–348`, `387–464`, `779–928 MHz`).
- Редагуйте шістнадцяткове поле `Key:` прямо на пристрої з миттєвою валідацією hex.
- Виберіть `Save (Overwrite)`, щоб оновити поточний файл, або `Save As Copy`, щоб записати окрему копію `_edit.sub`.

## Примітки пакету

Редагування пресету частоти, власної частоти та HEX-коду ключа у збережених файлах .sub із перезаписом або збереженням копії.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/vazgen3201/flipper-subghz-editor)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/subghz_editor)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/subghz_editor)
- [← Усі застосунки пакетів](/ua/apps/pack/)
