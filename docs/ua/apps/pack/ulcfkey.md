---
title: "ULCFKey"
description: "Злам підроблених карток ULC."
pack: extra
category: "NFC"
appid: "ulcfkey"
lastUpdated: false
original: ["https://github.com/noproto", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ulcfkey"]
---
# ULCFKey

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ulcfkey.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Злам підроблених карток ULC.

![Скриншот ULCFKey на Flipper Zero](/pack/screens/ulcfkey.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | NFC |
| **Підтека** | `MIFARE` |
| **Шлях на SD** | `/ext/apps/NFC/MIFARE/ulcfkey.fap` |
| **Автор** | noproto |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

- Відкрийте `Apps → NFC → MIFARE → ULCFKey` і прикладіть підроблену мітку MIFARE Ultralight C до NFC-антени Flipper Zero.
- Працюйте з `.nfc`-дампами в `/ext/nfc`; ключі користувача й логи записуються в `/ext/nfc/assets/mf_ultralight_c_dict_user.nfc` і `/ext/nfc/.ulcfkey.log`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/noproto)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ulcfkey)
- [← Усі застосунки пакетів](/ua/apps/pack/)
