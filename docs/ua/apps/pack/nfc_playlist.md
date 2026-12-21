---
title: "NFC Playlist"
description: "Інструмент для послідовної емуляції списку NFC-карток."
pack: extra
category: "NFC"
appid: "nfc_playlist"
lastUpdated: false
original: ["https://github.com/acegoal07/FlipperZero_NFC_Playlist/tree/main", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_playlist"]
---
# NFC Playlist

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_playlist.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Інструмент для послідовної емуляції списку NFC-карток.

![Скриншот NFC Playlist на Flipper Zero](/pack/screens/nfc_playlist.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | NFC |
| **Шлях на SD** | `/ext/apps/NFC/nfc_playlist.fap` |
| **Автор** | @acegoal07 |
| **Версія** | `3.4` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/acegoal07/FlipperZero_NFC_Playlist/tree/main" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → NFC → NFC Playlist` і використовуйте `Create Playlist`, `Edit playlist`, `Rename` або `Delete` (`Add`/`Remove`/`Move` елементів) для керування списками.
- Файли плейлистів `.txt` містять по одному шляху `.nfc` на рядок (наприклад, `/ext/nfc/link.nfc`) у `/ext/apps_data/nfc_playlist/playlists` (або іншій папці на SD-карті).
- Виберіть `Select playlist`, щоб автоматично перебирати й емулювати кожну карту `.nfc`.
- Налаштуйте `Emulate time`, `Delay time`, `LED indicator`, `Skip errors`, `Loop`, `Time controls` і `User controls` (ручний пропуск/перемотування) у `Settings`, а потім виконайте `Save settings`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/acegoal07/FlipperZero_NFC_Playlist/tree/main)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_playlist)
- [← Усі застосунки пакетів](/ua/apps/pack/)
