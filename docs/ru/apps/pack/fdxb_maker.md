---
title: "FDX-B Maker"
description: "Генератор файлов формата FDX-B для микрочипов животных."
pack: extra
category: "RFID"
appid: "fdxb_maker"
lastUpdated: false
original: ["https://github.com/snowsign/fdxb-maker", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fdxb-maker"]
---
# FDX-B Maker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fdxb_maker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Генератор файлов формата FDX-B для микрочипов животных.

![Скриншот FDX-B Maker на Flipper Zero](/pack/screens/fdxb_maker.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | RFID |
| **Путь на SD** | `/ext/apps/RFID/fdxb_maker.fap` |
| **Автор** | Skye Gibbs |
| **Версия** | `1.0` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/fdxb_maker) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/snowsign/fdxb-maker" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → RFID → FDX-B Maker` и выберите `New` или `Edit` для создания или правки стандартных файлов FDX-B `.rfid` в `/ext/lfrfid` (готовых к записи на чипы `T5577` или `EM4305`).
- Задайте `Country Code` (`0`–`999` ISO 3166; `900`–`998` — производитель, `999` — тест; `1000`–`1023` — нестандартный) и 12-значный `National Identification Code` (`0`–`274877906943`).
- Настройте `Animal bit`, `Retagging` (`0`–`7`), `User info` (`0`–`31`), `Visual start digit` (`0`–`7`) и `RUDI bit` (оставьте `No` для стандартного FDX-B).
- Используйте 3-байтный `Data block` для своих байтов, `Off` или режим `Temp` для кодирования температуры от `74°F` до `125°F`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/snowsign/fdxb-maker)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fdxb-maker)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/fdxb_maker)
- [← Все приложения паков](/ru/apps/pack/)
