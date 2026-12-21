---
title: "CFS Tag Writer+"
description: "Чтение, запись и клонирование NFC-меток катушек филамента CFS."
pack: extra
category: "NFC"
appid: "cfs_tag_writer_plus"
lastUpdated: false
original: ["https://github.com/BaniMun/cfs-tag-writer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cfs_tag_writer_plus"]
---
# CFS Tag Writer+

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/cfs_tag_writer_plus.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Чтение, запись и клонирование NFC-меток катушек филамента CFS.

![Скриншот CFS Tag Writer+ на Flipper Zero](/pack/screens/cfs_tag_writer_plus.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | NFC |
| **Путь на SD** | `/ext/apps/NFC/cfs_tag_writer_plus.fap` |
| **Автор** | BaniMun |
| **Версия** | `1.5` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/cfs_tag_writer_plus) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/BaniMun/cfs-tag-writer" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → NFC → CFS Tag Writer+` и поднесите метку катушки Creality CFS — или любую перезаписываемую метку `MIFARE Classic 1K` — к задней стороне Flipper.
- Используйте `Reading tags`, чтобы просмотреть бренд, материал, цвет, вес, длину, серийный номер, UID и 48-байтную полезную нагрузку ASCII+hex в `Raw / Details`.
- Используйте `Writing tags` (`brand → material → color → weight`, 240 именованных оттенков), `Clone & Edit`, `Dual tag (x2)` (с подсказкой смены обеих меток катушки) или `Erasing`.
- Управляйте сохранёнными стандартными `.nfc`-метками и шаблонами в разделах `Saved Tags` и `Template` в `/ext/apps_data/cfs_tag_writer_plus`.

## Заметки пака

Чтение, запись, клонирование и стирание NFC-меток катушек филамента CFS — выбор бренда/материала/цвета/веса, библиотека сохранённых меток и повторно используемые шаблоны катушек.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/BaniMun/cfs-tag-writer)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cfs_tag_writer_plus)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/cfs_tag_writer_plus)
- [← Все приложения паков](/ru/apps/pack/)
