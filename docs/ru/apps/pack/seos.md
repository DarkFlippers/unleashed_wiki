---
title: "Seos Compatible"
description: "Считыватель и эмулятор, совместимый с картами Seos."
pack: extra
category: "NFC"
appid: "seos"
lastUpdated: false
original: ["https://github.com/bettse/seos_compatible", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos"]
---
# Seos Compatible

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/seos.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Считыватель и эмулятор, совместимый с картами Seos.

![Скриншот Seos Compatible на Flipper Zero](/pack/screens/seos.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | NFC |
| **Подпапка** | `Access` |
| **Путь на SD** | `/ext/apps/NFC/Access/seos.fap` |
| **Автор** | bettse |
| **Версия** | `1.4` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/seos) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/bettse/seos_compatible" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → NFC → Access → Seos Compatible` и выберите `Read NFC`, `Start BLE Reader`, `Saved` или `Saved (Seader)`.
- Выполняйте `NFC Emulate`, `BLE Emulate Central`, `BLE Emulate Peripheral`, `Write` или `Inspect` для загруженного пропуска.
- По умолчанию используются нулевые ключи (`00`) и ADF OID `030107090000000000`; поместите `keys.txt` в `/ext/apps_data/seos/` для автозагрузки своих ключей.
- Добавляйте дополнительные наборы `*_keys.txt` в `/ext/apps_data/seos/` и переключайте их через Key Switcher; файлы Seader `.txt` загружаются из `/ext/apps_data/seader`.
- Для внешнего оборудования подключите `UART` (`TX` контакт 13 / `RX` контакт 14) или `LPUART` (`C0` / `C1`) с питанием `5V` GPIO (`pin 1`).

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/bettse/seos_compatible)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/seos)
- [← Все приложения паков](/ru/apps/pack/)
