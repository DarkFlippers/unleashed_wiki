---
title: "NFC Canary"
description: "Пасивний детектор NFC-скімінгу: подає сигнал тривоги, коли зчитувач опитує пристрій."
pack: extra
category: "NFC"
appid: "nfc_canary"
lastUpdated: false
original: ["https://github.com/antitree/nfc_canary", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_canary"]
---
# NFC Canary

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_canary.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Пасивний детектор NFC-скімінгу: подає сигнал тривоги, коли зчитувач опитує пристрій.

![Скриншот NFC Canary на Flipper Zero](/pack/screens/nfc_canary.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | NFC |
| **Шлях на SD** | `/ext/apps/NFC/nfc_canary.fap` |
| **Автор** | antitree |
| **Версія** | `0.2` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/antitree/nfc_canary" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → NFC → NFC Canary`, щоб пасивно відстежувати активні NFC-зчитувачі 13.56 МГц (ніколи не передає; пасивні карти й мітки не викликають спрацювання).
- Після запуску натисніть `OK` → `OK`, щоб прослухати сигнал тривоги, а потім натисніть `Back`, щоб поставити на охорону й покласти Flipper у кишеню або сумку.
- Перевірте спрацювання, приклавши розблокований телефон з увімкненим NFC до задньої панелі Flipper.
- Зафіксовані події зчитувачів автоматично записуються у `/ext/apps_data/nfc_canary/events.csv`.

## Примітки пакету

Пасивний детектор NFC-скімінгу — спрацьовує тривога, щойно зчитувач опитує пристрій.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/antitree/nfc_canary)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_canary)
- [← Усі застосунки пакетів](/ua/apps/pack/)
