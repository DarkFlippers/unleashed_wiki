---
title: "KyberWrite"
description: "Программирование капсул EM4x05 под кайбер-кристаллы Disney Galaxy's Edge."
pack: extra
category: "RFID"
appid: "kyberwrite"
lastUpdated: false
original: ["https://github.com/spandox2/KyberWrite", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/kyberwrite"]
---
# KyberWrite

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/kyberwrite.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Программирование капсул EM4x05 под кайбер-кристаллы Disney Galaxy's Edge.

![Скриншот KyberWrite на Flipper Zero](/pack/screens/kyberwrite.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | RFID |
| **Путь на SD** | `/ext/apps/RFID/kyberwrite.fap` |
| **Автор** | Spandox |
| **Версия** | `0.1.0` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/spandox2/KyberWrite" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → RFID → KyberWrite`, чтобы программировать чистые RFID-капсулы `EM4x05` (включая метки для животных `FDX-B`) как кайбер-кристаллы Disney Galaxy's Edge.
- Приложите капсулу плашмя к задней стороне Flipper по центру верхней каплевидной антенны RFID `125 kHz` и держите полностью неподвижно при записи во избежание сбоев записи блоков.
- Выберите `Full Init (new chip)` для чистых чипов (записывает все 13 блоков), `Quick Change (color)` для уже отформатированных кристаллов (меняет только адрес 6) или `Read Crystal` для чтения.

## Заметки пака

Чтение и запись кайбер-кристаллов световых мечей Disney Galaxy's Edge (EM4x05).

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/spandox2/KyberWrite)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/kyberwrite)
- [← Все приложения паков](/ru/apps/pack/)
