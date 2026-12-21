---
title: "ULCFKey"
description: "Взлом поддельных карт Ultralight C (ULC)."
pack: extra
category: "NFC"
appid: "ulcfkey"
lastUpdated: false
original: ["https://github.com/noproto", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ulcfkey"]
---
# ULCFKey

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ulcfkey.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Взлом поддельных карт Ultralight C (ULC).

![Скриншот ULCFKey на Flipper Zero](/pack/screens/ulcfkey.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | NFC |
| **Подпапка** | `MIFARE` |
| **Путь на SD** | `/ext/apps/NFC/MIFARE/ulcfkey.fap` |
| **Автор** | noproto |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Откройте `Apps → NFC → MIFARE → ULCFKey` и приложите поддельную метку MIFARE Ultralight C к NFC-антенне Flipper Zero.
- Работает с `.nfc`-дампами в `/ext/nfc`; пользовательские ключи и логи записываются в `/ext/nfc/assets/mf_ultralight_c_dict_user.nfc` и `/ext/nfc/.ulcfkey.log`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/noproto)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ulcfkey)
- [← Все приложения паков](/ru/apps/pack/)
