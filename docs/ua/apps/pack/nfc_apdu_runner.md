---
title: "NFC APDU Runner"
description: "Виконання команд APDU зі скриптових файлів."
pack: extra
category: "NFC"
appid: "nfc_apdu_runner"
lastUpdated: false
original: ["https://github.com/SpenserCai/nfc_apdu_runner", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/nfc_apdu_runner"]
---
# NFC APDU Runner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_apdu_runner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Виконання команд APDU зі скриптових файлів.

![Скриншот NFC APDU Runner на Flipper Zero](/pack/screens/nfc_apdu_runner.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | NFC |
| **Шлях на SD** | `/ext/apps/NFC/nfc_apdu_runner.fap` |
| **Автор** | SpenserCai |
| **Версія** | `0.3` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/nfc_apdu_runner) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/SpenserCai/nfc_apdu_runner" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Збережіть скрипти `.apduscr` у `/ext/apps_data/nfc_apdu_runner` із заголовками `Filetype: APDU Script`, `Version: 1`, `CardType: iso14443_4a` (або `iso14443_4b`) та `Data: ["<HEX>", ...]`.
- Відкрийте `Apps → NFC → NFC APDU Runner`, виберіть `Load Script` і прикладіть цільову карту ISO14443-4A/4B до задньої панелі Flipper для виконання команд.
- Переглядайте відповіді APDU на екрані наживо й зберігайте результати виконання у файли `.apdures` для шаблонного/TLV-декодування на вебплатформі аналізу NARD.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/SpenserCai/nfc_apdu_runner)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/nfc_apdu_runner)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/nfc_apdu_runner)
- [← Усі застосунки пакетів](/ua/apps/pack/)
