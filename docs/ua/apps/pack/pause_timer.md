---
title: "Pause Timer"
description: "Ставить телепередачу на паузу, коли закінчується рекламна пауза."
pack: extra
category: "Infrared"
appid: "pause_timer"
lastUpdated: false
original: ["https://github.com/Matt-London/pause_timer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pause_timer"]
---
# Pause Timer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pause_timer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Інфрачервоний</span>
</div>

Ставить телепередачу на паузу, коли закінчується рекламна пауза.

![Скриншот Pause Timer на Flipper Zero](/pack/screens/pause_timer.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Інфрачервоний |
| **Шлях на SD** | `/ext/apps/Infrared/pause_timer.fap` |
| **Автор** | Matt-London |
| **Версія** | `1.0` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/pause_timer) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/Matt-London/pause_timer" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Infrared → Pause Timer` і натисніть `LEARN`, щоб записати ІЧ-команду (наприклад, паузу або вимкнення) з вашого пульта (не зберігається між запусками).
- Задайте час зворотного відліку й натисніть `START`; тримайте ІЧ-світлодіод Flipper спрямованим на телевізор чи медіапристрій, щоб команда надіслалася після завершення таймера.
- Підтримує живлення `5V` GPIO (пін 1) при використанні зовнішнього ІЧ-передавача.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/Matt-London/pause_timer)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pause_timer)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/pause_timer)
- [← Усі застосунки пакетів](/ua/apps/pack/)
