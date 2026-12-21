---
title: "RC2014 ColecoVision"
description: "Взаємодія з ретрокомп’ютером RC2014 ColecoVision через роз’єм GPIO Flipper Zero."
pack: extra
category: "GPIO"
appid: "coleco"
lastUpdated: false
original: ["https://github.com/ezod/flipperzero-rc2014-coleco", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/rc2014_coleco"]
---
# RC2014 ColecoVision

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/coleco.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Взаємодія з ретрокомп’ютером RC2014 ColecoVision через роз’єм GPIO Flipper Zero.

![Скриншот RC2014 ColecoVision на Flipper Zero](/pack/screens/coleco.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Шлях на SD** | `/ext/apps/GPIO/coleco.fap` |
| **Автор** | ezod |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/ezod/flipperzero-rc2014-coleco" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Потрібен RC2014 із відеокартою `TMS9918A`, звуковою картою `SN76489`, модулем порту контролера ColecoVision для RC2014 (8 ліній даних + вибір режиму) та платою мультиплексування GPIO Flipper.
- Підключіть інтерфейс мультиплексування GPIO до роз'єму GPIO Flipper Zero (використовує налаштовувані піни GPIO та `5V` на піні 1); стандартні модулі ПЗП із перемиканням сторінок потрібно модифікувати під адреси портів ColecoVision.
- Відкрийте `Apps → GPIO → RC2014 ColecoVision`, щоб використовувати Flipper Zero як ігровий контролер ColecoVision для RC2014.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/ezod/flipperzero-rc2014-coleco)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/rc2014_coleco)
- [← Усі застосунки пакетів](/ua/apps/pack/)
