---
title: "NFC Playlist"
description: "Инструмент для последовательного воспроизведения списка NFC-карт."
pack: extra
category: "NFC"
appid: "nfc_playlist"
lastUpdated: false
original: ["https://github.com/acegoal07/FlipperZero_NFC_Playlist/tree/main", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_playlist"]
---
# NFC Playlist

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_playlist.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Инструмент для последовательного воспроизведения списка NFC-карт.

![Скриншот NFC Playlist на Flipper Zero](/pack/screens/nfc_playlist.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | NFC |
| **Путь на SD** | `/ext/apps/NFC/nfc_playlist.fap` |
| **Автор** | @acegoal07 |
| **Версия** | `3.4` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/acegoal07/FlipperZero_NFC_Playlist/tree/main" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → NFC → NFC Playlist` и используйте `Create Playlist`, `Edit playlist`, `Rename` или `Delete` (`Add`/`Remove`/`Move`) для управления списками.
- Файлы плейлистов `.txt` содержат по одному пути `.nfc` на строку (например, `/ext/nfc/link.nfc`) в `/ext/apps_data/nfc_playlist/playlists` (или другой папке SD).
- Выберите `Select playlist`, чтобы автоматически по очереди эмулировать каждую карту `.nfc`.
- Настройте `Emulate time`, `Delay time`, `LED indicator`, `Skip errors`, `Loop`, `Time controls` и `User controls` (ручной пропуск/возврат) в `Settings`, затем выполните `Save settings`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/acegoal07/FlipperZero_NFC_Playlist/tree/main)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_playlist)
- [← Все приложения паков](/ru/apps/pack/)
