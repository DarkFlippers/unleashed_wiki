---
title: "Seos Compatible"
description: "Сумісний із Seos зчитувач/емулятор."
pack: extra
category: "NFC"
appid: "seos"
lastUpdated: false
original: ["https://github.com/bettse/seos_compatible", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos"]
---
# Seos Compatible

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/seos.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Сумісний із Seos зчитувач/емулятор.

![Скриншот Seos Compatible на Flipper Zero](/pack/screens/seos.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | NFC |
| **Підтека** | `Access` |
| **Шлях на SD** | `/ext/apps/NFC/Access/seos.fap` |
| **Автор** | bettse |
| **Версія** | `1.4` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/seos) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/bettse/seos_compatible" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → NFC → Access → Seos Compatible` і виберіть `Read NFC`, `Start BLE Reader`, `Saved` або `Saved (Seader)`.
- Запускайте `NFC Emulate`, `BLE Emulate Central`, `BLE Emulate Peripheral`, `Write` або `Inspect` для завантаженого облікового запису.
- Типово використовує нульові ключі (`00`) і ADF OID `030107090000000000`; покладіть `keys.txt` у `/ext/apps_data/seos/` для автозавантаження власних ключів.
- Додавайте додаткові набори `*_keys.txt` у `/ext/apps_data/seos/` і вибирайте їх через Key Switcher; файли Seader `.txt` завантажуються з `/ext/apps_data/seader`.
- Для зовнішнього обладнання підключіть `UART` (`TX` пін 13 / `RX` пін 14) або `LPUART` (`C0` / `C1`) із живленням `5V` GPIO (`pin 1`).

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/bettse/seos_compatible)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/seos)
- [← Усі застосунки пакетів](/ua/apps/pack/)
