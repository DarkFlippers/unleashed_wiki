---
title: "SaFlip"
description: "Інструмент SaFlip для готельних систем доступу на Flipper Zero."
pack: extra
category: "NFC"
appid: "saflip"
lastUpdated: false
original: ["https://github.com/aaronjamt/saflip", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/saflip"]
---
# SaFlip

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/saflip.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Інструмент SaFlip для готельних систем доступу на Flipper Zero.

![Скриншот SaFlip на Flipper Zero](/pack/screens/saflip.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | NFC |
| **Підтека** | `Access` |
| **Шлях на SD** | `/ext/apps/NFC/Access/saflip.fap` |
| **Автор** | Aaronjamt |
| **Версія** | `0.1` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/aaronjamt/saflip" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → NFC → Access → SaFlip` для роботи з обліковими даними й замками MIFARE Classic (MFC) Saflok (`Read Card`, `Create` або збережені `.nfc`-файли у `Saved`).
- Переглядайте або змінюйте дані Basic Access, змінні ключі, UID (`Edit`, `Change UID`, `Info`) чи читайте журнали подій замка/карти в реальному часі.
- Використовуйте `Emulate`, `Write`, `Save` або `Save as NFC` (у `/ext/nfc`); зауважте, що `Write` автоматично форматує під прикладену карту (ігноруючи тип карти з `Edit`/`Create`), а `Optional Function` для Variable Key не перевірено.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/aaronjamt/saflip)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/saflip)
- [← Усі застосунки пакетів](/ua/apps/pack/)
