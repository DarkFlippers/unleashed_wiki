---
title: "TagTinker"
description: "Учебный инструмент для исследования электронных ценников (ESL) на собственном оборудовании."
pack: extra
category: "Infrared"
appid: "tagtinker"
lastUpdated: false
original: ["https://github.com/i12bp8/TagTinker", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/TagTinker"]
---
# TagTinker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tagtinker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Инфракрасный порт</span>
</div>

Учебный инструмент для исследования электронных ценников (ESL) на собственном оборудовании.

![Скриншот TagTinker на Flipper Zero](/pack/screens/tagtinker.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инфракрасный порт |
| **Путь на SD** | `/ext/apps/Infrared/tagtinker.fap` |
| **Автор** | i12bp8 |
| **Версия** | `2.1` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/i12bp8/TagTinker" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Infrared → TagTinker` для отправки ИК-команд (`Change Page`, `Diagnostic Page`) или изображений `.bmp` с дизерингом (подготовленных через веб-инструмент) на ваши ИК-ценники ESL.
- Задайте `Page`, `Duration`/`Forever` и `Repeats`, затем выберите `>> Transmit <<`; настройте `Width`, `Height` и `Color` (`>> Save <<`, хранится в `/ext/apps_data/tagtinker`).
- Работают только инфракрасные ESL, соответствующие цифрам 13–16 в 17-значном штрихкоде (радиометки 2.4 ГГц вроде VUSION/Hanshow не поддерживаются; `+ Scan NFC` не отличает ИК от RF).
- Внимание: многие ИК-ценники хранят прошивку и адрес в энергозависимой ОЗУ — извлечение или разряд батарейки может навсегда стереть ценник.
- При желании подключите UART-компаньон к `TX` (`pin 13`) / `RX` (`pin 14`).

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/i12bp8/TagTinker)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/TagTinker)
- [← Все приложения паков](/ru/apps/pack/)
