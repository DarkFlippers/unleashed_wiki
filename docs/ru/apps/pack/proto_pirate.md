---
title: "ProtoPirate"
description: "Декодирование Sub-GHz-сигналов автомобильных брелоков."
pack: base
category: "Sub-GHz"
appid: "proto_pirate"
lastUpdated: false
original: ["https://github.com/RocketGod-git/ProtoPirate", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protopirate"]
---
# ProtoPirate

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/proto_pirate.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Декодирование Sub-GHz-сигналов автомобильных брелоков.

![Скриншот ProtoPirate на Flipper Zero](/pack/screens/proto_pirate.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | Sub-GHz |
| **Путь на SD** | `/ext/apps/Sub-GHz/proto_pirate.fap` |
| **Автор** | RocketGod |
| **Версия** | `4.1` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/RocketGod-git/ProtoPirate" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Sub-GHz → ProtoPirate` и выберите пресет приёмника AM или FM под нужный автобрелок (поддерживаются Chrysler, Fiat, Ford, Honda, Kia, Mazda, PSA, Renault, Subaru, Suzuki, VW и др.).
- Нажмите кнопку на брелоке рядом с Flipper (встроенный или внешний CC1101), чтобы декодировать и проанализировать пакеты динамического кода на 315 / 433.92 / 434.25 МГц.
- Передача сигналов отключена по умолчанию во избежание случайной рассинхронизации брелока; сохранённые захваты лежат в `/ext/apps_data/proto_pirate/saved`.

## Заметки пака

Набор инструментов для анализа автобрелоков с декодированием и расшифровкой ключей (без эмуляции).

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/RocketGod-git/ProtoPirate)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protopirate)
- [← Все приложения паков](/ru/apps/pack/)
