---
title: "ProtoView"
description: "Інструмент для виявлення, візуалізації, редагування та відтворення цифрових сигналів."
pack: base
category: "Sub-GHz"
appid: "protoview"
lastUpdated: false
original: ["https://github.com/antirez/protoview", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protoview"]
---
# ProtoView

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/protoview.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Analyzers</span>
</div>

Інструмент для виявлення, візуалізації, редагування та відтворення цифрових сигналів.

![Скриншот ProtoView на Flipper Zero](/pack/screens/protoview.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | Sub-GHz |
| **Підтека** | `Analyzers` |
| **Шлях на SD** | `/ext/apps/Sub-GHz/Analyzers/protoview.fap` |
| **Автор** | @antirez & (fixes by @xMasterX) |
| **Версія** | `1.3` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/protoview) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/antirez/protoview" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Sub-GHz → Analyzers → ProtoView`, щоб захоплювати й візуалізувати сирі імпульсні послідовності Sub-GHz.
- Натискайте `Left` і `Right` для перемикання між переглядом форми сигналу, параметрами частоти/модуляції, декодерами протоколів і екранами редагування/відтворення; натисніть `Back`, щоб повернутися до найдовшого зв'язного сигналу.
- Вбудовані декодери розпізнають датчики TPMS (Renault, Toyota, Schrader, Citroen, Ford), Microchip HCS200/300/301 KeeLoq, термометр Oregon v2 та пульти PT2262/SC5262.
- Декодовані сигнали можна передискретизувати в чисті теоретичні тривалості імпульсів і передати повторно.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/antirez/protoview)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protoview)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/protoview)
- [← Усі застосунки пакетів](/ua/apps/pack/)
