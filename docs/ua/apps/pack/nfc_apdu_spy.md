---
title: "NFC Apdu Spy"
description: "Емулює мітку ISO14443-4A та логує всі APDU-команди від телефона."
pack: extra
category: "NFC"
appid: "nfc_apdu_spy"
lastUpdated: false
original: ["https://github.com/Menrix/NFC_Apdu_Spy", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_apdu_spy"]
---
# NFC Apdu Spy

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_apdu_spy.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Емулює мітку ISO14443-4A та логує всі APDU-команди від телефона.

![Скриншот NFC Apdu Spy на Flipper Zero](/pack/screens/nfc_apdu_spy.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | NFC |
| **Шлях на SD** | `/ext/apps/NFC/nfc_apdu_spy.fap` |
| **Автор** | Menrix (Don_Key_Moustache) |
| **Версія** | `1.0.2` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/Menrix/NFC_Apdu_Spy" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → NFC → NFC Apdu Spy`, виберіть профіль `.txt` у `/ext/apps_data/nfc_apdu_spy/profiles` (або скористайтеся `Scan` на реальній мітці, щоб створити новий) і запустіть перехоплення.
- Прикладіть телефон або зчитувач до Flipper для емуляції мітки ISO14443-4A / ISO-DEP і перегляду двосторонніх APDU та відповідей наживо; збережіть логи `.txt` із часовими мітками у `/ext/apps_data/nfc_apdu_spy` при виході.
- Керування: `Left`/`Right` або довге `OK` перемикає 1-бітний/сірий вигляд, `Back` зупиняє перехоплення (із запитом збереження), а довге `OK` у списку міток перейменовує або видаляє профіль.
- Редагуйте `.txt`-файли профілів із полями `# Name`, `UID`, `ATQA`, `SAK`, `ATS` та правилами `<APDU> <reply>` (використовуйте `*` як універсальну типову відповідь).

## Примітки пакету

Емулює мітку ISO14443-4A / ISO-DEP із редагованими профілями та логує всі APDU-запити й відповіді в реальному часі та в `apps_data/nfc_apdu_spy`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/Menrix/NFC_Apdu_Spy)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_apdu_spy)
- [← Усі застосунки пакетів](/ua/apps/pack/)
