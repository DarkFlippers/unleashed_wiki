---
title: "AC Detector"
description: "Визначає інфрачервоний протокол пульта кондиціонера."
pack: extra
category: "Infrared"
appid: "ac_detector"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper_ac", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ac_detector"]
---
# AC Detector

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ac_detector.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Інфрачервоний / ACs</span>
</div>

Визначає інфрачервоний протокол пульта кондиціонера.

![Скриншот AC Detector на Flipper Zero](/pack/screens/ac_detector.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Інфрачервоний |
| **Підтека** | `ACs` |
| **Шлях на SD** | `/ext/apps/Infrared/ACs/ac_detector.fap` |
| **Автор** | xMasterX |
| **Версія** | `1.1` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/xMasterX/flipper_ac" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Infrared → ACs → AC Detector`, щоб визначити, який пульт кондиціонера підходить до вашої моделі.
- Спрямуйте оригінальний пульт кондиціонера на ІЧ-вікно Flipper і натисніть `Power`, щоб захопити та декодувати кадр.
- Детектор повідомить фактичний ІЧ-протокол, популярні бренди, які його використовують, і потрібний пульт у розділі `Apps → Infrared → ACs`.
- Завжди визначайте протокол замість вгадування за назвою на корпусі — OEM-моделі часто мають спільні протоколи між брендами (наприклад, Mitsubishi Electric проти Heavy Industries або пульти Sharp/Gree на протоколі Kelvinator).

## Примітки пакету

Визначає, за яким протоколом працює пульт кондиціонера.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/xMasterX/flipper_ac)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ac_detector)
- [← Усі застосунки пакетів](/ua/apps/pack/)
