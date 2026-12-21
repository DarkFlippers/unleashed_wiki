---
title: "SaFlip"
description: "Инструмент SaFlip для анализа гостиничных NFC-карт на Flipper Zero."
pack: extra
category: "NFC"
appid: "saflip"
lastUpdated: false
original: ["https://github.com/aaronjamt/saflip", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/saflip"]
---
# SaFlip

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/saflip.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Инструмент SaFlip для анализа гостиничных NFC-карт на Flipper Zero.

![Скриншот SaFlip на Flipper Zero](/pack/screens/saflip.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | NFC |
| **Подпапка** | `Access` |
| **Путь на SD** | `/ext/apps/NFC/Access/saflip.fap` |
| **Автор** | Aaronjamt |
| **Версия** | `0.1` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/aaronjamt/saflip" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → NFC → Access → SaFlip` для работы с ключами и замками Saflok на базе MIFARE Classic (MFC): `Read Card`, `Create` или `Saved` `.nfc`-файлы.
- Просматривайте и редактируйте данные Basic Access, переменные ключи, UID (`Edit`, `Change UID`, `Info`) или читайте журналы замка/карты в реальном времени.
- Используйте `Emulate`, `Write`, `Save` или `Save as NFC` (в `/ext/nfc`); учтите, что `Write` автоматически форматирует под приложенную карту (игнорируя тип карты из `Edit`/`Create`), а `Optional Function` для Variable Key не тестировалась.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/aaronjamt/saflip)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/saflip)
- [← Все приложения паков](/ru/apps/pack/)
