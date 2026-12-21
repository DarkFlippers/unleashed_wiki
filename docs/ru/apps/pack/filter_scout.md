---
title: "Filter Scout"
description: "Эмулирует ключ из дампа .nfc и показывает, какие фильтры антиклонирования применяет считыватель и какие метки их проходят. Поддерживаются считыватели Vizit (Ultralight EV1) и Iron Logic (MIFARE Classic). Режим Test tag проверяет метку фильтрами считывателя Vizit или Iron Logic."
pack: base
category: "NFC"
appid: "filter_scout"
lastUpdated: false
original: ["https://github.com/DarkFlippers/filter-scout", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/filter-scout"]
---
# Filter Scout

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/filter_scout.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Эмулирует ключ из дампа .nfc и показывает, какие фильтры антиклонирования применяет считыватель и какие метки их проходят. Поддерживаются считыватели Vizit (Ultralight EV1) и Iron Logic (MIFARE Classic). Режим Test tag проверяет метку фильтрами считывателя Vizit или Iron Logic.

![Скриншот Filter Scout на Flipper Zero](/pack/screens/filter_scout.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | NFC |
| **Подпапка** | `Access` |
| **Путь на SD** | `/ext/apps/NFC/Access/filter_scout.fap` |
| **Автор** | mishamyte |
| **Версия** | `1.7` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/DarkFlippers/filter-scout" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → NFC → Access → Filter Scout` и выберите `Scan reader` (встроенный ключ) или `Advanced scan` (свой `.nfc`-дамп из `/ext/nfc`; Ultralight автоматически выбирает Vizit, MIFARE Classic — Iron Logic).
- Поднесите Flipper к считывателю домофона Vizit (MIFARE Ultralight EV1) или Iron Logic (MIFARE Classic), чтобы проверить, какие фильтры антиклонирования срабатывают.
- Выявляет фильтры Vizit вроде `Gen1 backdoor` (`40`), проверки байта производителя `GET_VERSION` (`60`) (`34` Микрон против `04` NXP) и `OTP write test` страницы 3; нажмите `OK` для подробностей или `Right` для списка совместимых заготовок.
- Используйте `Test tag`, чтобы выбрать Vizit или Iron Logic и прогнать фильтры этого считывателя по физической метке на задней стороне Flipper.

## Заметки пака

Эмулируйте ключ из дампа .nfc, чтобы узнать, какие антиклон-фильтры считывателя Vizit или Iron Logic на нём срабатывают и какие заготовки их проходят. Test tag прогоняет фильтры Vizit или Iron Logic на выбранной метке.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/DarkFlippers/filter-scout)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/filter-scout)
- [← Все приложения паков](/ru/apps/pack/)
