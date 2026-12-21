---
title: "Flipper Share"
description: "Прямая передача файлов между Flipper Zero через Sub-GHz."
pack: base
category: "Sub-GHz"
appid: "flipper_share"
lastUpdated: false
original: ["https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share"]
---
# Flipper Share

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_share.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Прямая передача файлов между Flipper Zero через Sub-GHz.

![Скриншот Flipper Share на Flipper Zero](/pack/screens/flipper_share.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | Sub-GHz |
| **Путь на SD** | `/ext/apps/Sub-GHz/flipper_share.fap` |
| **Автор** | @lomalkin |
| **Версия** | `1.5` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/flipper_share) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- На принимающем Flipper откройте `Apps → Sub-GHz → Flipper Share` и выберите `Receive`; на отправляющем выберите `Send`, укажите файл и нажмите `OK`.
- Передаёт любые файлы без внешнего оборудования через встроенный CC1101 на скорости ~700 Б/с по возобновляемому протоколу с проверкой целостности; поддерживает широковещательную передачу сразу на несколько приёмников.
- Дождитесь завершения проверки MD5; принятые файлы сохраняются в `/ext/inbox/`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flipper_share)
- [← Все приложения паков](/ru/apps/pack/)
