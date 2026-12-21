---
title: "DTMF Dolphin"
description: "DTMF-генератор (двотональний багаточастотний набір), Bluebox і Redbox."
pack: base
category: "Tools"
appid: "dtmf_dolphin"
lastUpdated: false
original: ["https://github.com/litui/dtmf_dolphin", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dtmf_dolphin"]
---
# DTMF Dolphin

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dtmf_dolphin.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Інструменти</span>
</div>

DTMF-генератор (двотональний багаточастотний набір), Bluebox і Redbox.

![Скриншот DTMF Dolphin на Flipper Zero](/pack/screens/dtmf_dolphin.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | Інструменти |
| **Шлях на SD** | `/ext/apps/Tools/dtmf_dolphin.fap` |
| **Автор** | @litui & @xMasterX |
| **Версія** | `1.4` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/dtmf_dolphin) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/litui/dtmf_dolphin" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Tools → DTMF Dolphin` і виберіть `Dialer`, `Bluebox`, `Redbox (US)`/`(UK)`/`(CA)` або `Misc`.
- Використовуйте хрестовину й `OK`, щоб відтворювати послідовності тонів через динамік Flipper або GPIO `A6` (пін 3).
- Примітка щодо заліза: тон `2600 Hz` звучить приблизно на `33 Hz` вище через обмеження частоти дискретизації, а ШІМ-зумер Flipper погіршує чистоту синусоїди, тому суворі DTMF-декодери можуть не розпізнавати звук із динаміка.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/litui/dtmf_dolphin)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dtmf_dolphin)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/dtmf_dolphin)
- [← Усі застосунки пакетів](/ua/apps/pack/)
