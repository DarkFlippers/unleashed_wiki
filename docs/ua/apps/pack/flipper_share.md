---
title: "Flipper Share"
description: "Пряма передача файлів між пристроями Flipper через Sub-GHz."
pack: base
category: "Sub-GHz"
appid: "flipper_share"
lastUpdated: false
original: ["https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share"]
---
# Flipper Share

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_share.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Пряма передача файлів між пристроями Flipper через Sub-GHz.

![Скриншот Flipper Share на Flipper Zero](/pack/screens/flipper_share.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | Sub-GHz |
| **Шлях на SD** | `/ext/apps/Sub-GHz/flipper_share.fap` |
| **Автор** | @lomalkin |
| **Версія** | `1.5` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/flipper_share) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- На Flipper-приймачі відкрийте `Apps → Sub-GHz → Flipper Share` і виберіть `Receive`; на відправнику виберіть `Send`, вкажіть файл і натисніть `OK`.
- Передає будь-які файли без додаткового обладнання через вбудований CC1101 зі швидкістю ~700 Б/с за протоколом із докачуванням і перевіркою цілісності; підтримує широкомовлення, щоб кілька приймачів завантажували файл одночасно.
- Дочекайтеся завершення перевірки MD5; отримані файли зберігаються в `/ext/inbox/`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flipper_share)
- [← Усі застосунки пакетів](/ua/apps/pack/)
