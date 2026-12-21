---
title: "Sub-GHz Bruteforcer"
description: "Sub-GHz-брутфорсер из прошивки Unleashed."
pack: base
category: "Sub-GHz"
appid: "subghz_bruteforcer"
lastUpdated: false
original: ["https://github.com/derskythe/flipperzero-subbrute", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute"]
---
# Sub-GHz Bruteforcer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_bruteforcer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Sub-GHz-брутфорсер из прошивки Unleashed.

![Скриншот Sub-GHz Bruteforcer на Flipper Zero](/pack/screens/subghz_bruteforcer.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | Sub-GHz |
| **Путь на SD** | `/ext/apps/Sub-GHz/subghz_bruteforcer.fap` |
| **Автор** | @derskythe & xMasterX |
| **Версия** | `4.3` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/derskythe/flipperzero-subbrute" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Sub-GHz → Sub-GHz Bruteforcer`, выберите протокол и частоту кнопками `Up`/`Down` (по умолчанию CAME 12-bit 433 МГц) и нажмите `OK` для старта.
- Регулируйте число повторов посылки кнопками `Left`/`Right` (по умолчанию 3 на код; большее число помогает с капризными приёмниками, но замедляет перебор).
- Поддерживает CAME, NICE, Ansonic, Holtek HT12X, Chamberlain, Linear и UNILARM (комбинации DIP), а также параметры `TimeDelay`, `Repeats`, `Te`, `PT2262Code` и `Show Extra`.
- Сохраняйте сработавшие коды как файлы `.sub` в `/ext/subghz`; нажмите `Back` для выхода.

## Заметки пака

Оригинал: Ganapati & xMasterX.

## Подробное руководство

- [Читать полную статью в вики об этом приложении](/ru/subghz/bruteforce)

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/derskythe/flipperzero-subbrute)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute)
- [← Все приложения паков](/ru/apps/pack/)
