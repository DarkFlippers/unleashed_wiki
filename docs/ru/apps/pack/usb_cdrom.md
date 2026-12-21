---
title: "USB CD-ROM"
description: "Эмулирует USB-привод CD/DVD-ROM из образов .iso на SD-карте."
pack: extra
category: "USB"
appid: "usb_cdrom"
lastUpdated: false
original: ["https://github.com/piersroberts/flippercd", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_cdrom"]
---
# USB CD-ROM

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/usb_cdrom.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Эмулирует USB-привод CD/DVD-ROM из образов .iso на SD-карте.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | USB |
| **Путь на SD** | `/ext/apps/USB/usb_cdrom.fap` |
| **Автор** | piersroberts |
| **Версия** | `0.1.2` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/piersroberts/flippercd" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Поместите стандартные образы `.iso` с сектором 2048 байт размером до 4 ГБ на SD-карту (`.bin`/`.cue`, `.nrg`, `.mdf` и Audio CD не поддерживаются).
- Откройте `Apps → USB → USB CD-ROM`, при желании смените `Disc type` (образы >912 МБ по умолчанию определяются как DVD-ROM), выберите `Insert disc` и подключитесь по USB.
- Нажмите `OK` для извлечения (или удерживайте `OK` для принудительного извлечения при статусе `Locked` от BIOS/DOS), снова `OK` для смены `.iso` на лету и `Back` для отключения.
- Для загрузки ПК сначала выберите `.iso`, подключите Flipper напрямую к заднему USB-порту (без хабов) и выберите `USB CDROM` или `USB CD/DVD` в меню загрузки.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/piersroberts/flippercd)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_cdrom)
- [← Все приложения паков](/ru/apps/pack/)
