---
title: "Enhanced Sub-Ghz Chat"
description: "Надсилання текстових повідомлень через радіоканал Sub-GHz на інші Flipper Zero."
pack: extra
category: "Sub-GHz"
appid: "esubghz_chat"
lastUpdated: false
original: ["https://github.com/twisted-pear/esubghz_chat", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/esubghz_chat"]
---
# Enhanced Sub-Ghz Chat

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esubghz_chat.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Надсилання текстових повідомлень через радіоканал Sub-GHz на інші Flipper Zero.

![Скриншот Enhanced Sub-Ghz Chat на Flipper Zero](/pack/screens/esubghz_chat.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Sub-GHz |
| **Шлях на SD** | `/ext/apps/Sub-GHz/esubghz_chat.fap` |
| **Автор** | @twisted-pear & @xMasterX & more in ReadMe |
| **Версія** | `1.6` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/esubghz_chat) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/twisted-pear/esubghz_chat" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Sub-GHz → Enhanced Sub-Ghz Chat`, виберіть режим ключа (`No encryption`, `Password`, `Hex Key`, `Generate Key` або `Read Key from NFC`) та введіть частоту в `Hz`.
- Введіть повідомлення (або залиште порожнім, щоб одразу відкрити чат); натисніть `Back` для повторного введення та `Right`, щоб показати hex-ключ або поділитися ним через NFC для сполучення з іншим Flipper.
- У вікні чату утримуйте `OK` для блокування клавіатури та швидко натисніть `Back` тричі для розблокування (підтримується `5V GPIO` пін 1 для зовнішніх RF-модулів).
- У режимі `No encryption` застосунок сумісний із вбудованим CLI Sub-GHz чатом Flipper (сирі escape-послідовності CLI відображатимуться в чаті).

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/twisted-pear/esubghz_chat)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/esubghz_chat)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/esubghz_chat)
- [← Усі застосунки пакетів](/ua/apps/pack/)
