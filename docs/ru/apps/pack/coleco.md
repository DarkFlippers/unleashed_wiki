---
title: "RC2014 ColecoVision"
description: "Взаимодействие с ретрокомпьютером RC2014 ColecoVision через гребёнку GPIO Flipper Zero."
pack: extra
category: "GPIO"
appid: "coleco"
lastUpdated: false
original: ["https://github.com/ezod/flipperzero-rc2014-coleco", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/rc2014_coleco"]
---
# RC2014 ColecoVision

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/coleco.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Взаимодействие с ретрокомпьютером RC2014 ColecoVision через гребёнку GPIO Flipper Zero.

![Скриншот RC2014 ColecoVision на Flipper Zero](/pack/screens/coleco.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Путь на SD** | `/ext/apps/GPIO/coleco.fap` |
| **Автор** | ezod |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/ezod/flipperzero-rc2014-coleco" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Требуется система RC2014 с видеокартой `TMS9918A`, звуковой картой `SN76489`, модулем порта контроллера ColecoVision для RC2014 (8 линий данных + выбор режима) и платой мультиплексирования GPIO для Flipper.
- Подключите плату мультиплексирования к разъёму GPIO Flipper Zero (используются настраиваемые контакты GPIO и `5V` на контакте 1); штатные модули страничного ПЗУ должны быть модифицированы под адреса портов ColecoVision.
- Откройте `Apps → GPIO → RC2014 ColecoVision`, чтобы использовать Flipper Zero как игровой контроллер ColecoVision для RC2014.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/ezod/flipperzero-rc2014-coleco)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/rc2014_coleco)
- [← Все приложения паков](/ru/apps/pack/)
