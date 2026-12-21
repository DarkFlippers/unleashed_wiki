---
title: "USB Floppy"
description: "Эмулирует USB-дисковод (UFI) из образа дискеты 720 КБ или 1,44 МБ."
pack: extra
category: "USB"
appid: "usb_floppy"
lastUpdated: false
original: ["https://github.com/piersroberts/flipperfloppy", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_floppy"]
---
# USB Floppy

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/usb_floppy.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Эмулирует USB-дисковод (UFI) из образа дискеты 720 КБ или 1,44 МБ.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | USB |
| **Путь на SD** | `/ext/apps/USB/usb_floppy.fap` |
| **Автор** | piersroberts |
| **Версия** | `0.1.3` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/piersroberts/flipperfloppy" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Поместите образы дискет `.img` точного размера (`1,474,560` байт для 1.44M или `737,280` байт для 720K) на SD-карту.
- Откройте `Apps → USB → USB Floppy`, выберите `Transport` (сначала `CBI`, либо `Bulk-Only`, если BIOS не видит диск) и `Write protect` (только чтение), затем нажмите `Select disk image`.
- Для загрузки старого ПК сначала выберите образ, подключитесь напрямую к заднему USB-порту (без хабов), включите поддержку USB Legacy и загрузитесь с `USB-FDD` или `USB Floppy`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/piersroberts/flipperfloppy)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_floppy)
- [← Все приложения паков](/ru/apps/pack/)
