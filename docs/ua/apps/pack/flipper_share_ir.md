---
title: "Flipper Share IR"
description: "Пряма передача файлів між пристроями Flipper через інфрачервоний порт."
pack: base
category: "Infrared"
appid: "flipper_share_ir"
lastUpdated: false
original: ["https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_ir"]
---
# Flipper Share IR

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_share_ir.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Інфрачервоний</span>
</div>

Пряма передача файлів між пристроями Flipper через інфрачервоний порт.

![Скриншот Flipper Share IR на Flipper Zero](/pack/screens/flipper_share_ir.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | Інфрачервоний |
| **Шлях на SD** | `/ext/apps/Infrared/flipper_share_ir.fap` |
| **Автор** | @lomalkin |
| **Версія** | `1.5` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/flipper_share_ir) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- На Flipper-приймачі відкрийте `Apps → Infrared → Flipper Share IR` і виберіть `Receive via IR`; на відправнику виберіть `Send via IR`, вкажіть файл і натисніть `OK`.
- Тримайте верхні ІЧ-вікна обох пристроїв спрямованими одне на одне; передача йде у напівдуплексі зі швидкістю ~130 Б/с на відстані до ~30 м у прямій видимості без фонових ІЧ-завад.
- Використовує протокол із докачуванням і таймінгами, підібраними так, щоб не спрацьовували телевізори чи кондиціонери; перевірені за MD5 файли зберігаються в `/ext/inbox/`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_ir)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flipper_share_ir)
- [← Усі застосунки пакетів](/ua/apps/pack/)
