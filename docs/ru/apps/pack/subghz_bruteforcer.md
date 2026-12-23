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

- Откройте `Apps → Sub-GHz → Sub-GHz Bruteforcer`, выберите протокол/частоту кнопками `Up`/`Down` (по умолчанию `CAME 12bit 433MHz`, либо `BF existing dump` внизу списка для перебора 1–2 байт своего `.sub`-файла), настройте число повторов для протокола кнопками `Left`/`Right` и нажмите `OK`.
- На экране атаки (на паузе): `OK` запускает/останавливает перебор, `Left`/`Right` сдвигает код на `-1`/`+1` (удерживайте для `-50`/`+50`), `Down` повторно отправляет текущий код, короткое нажатие `Up` (`Save`) сохраняет `.sub`-файл в `/ext/subghz`, а **удержание `Up`** открывает меню **Extra Settings**.
- В **Extra Settings** (удерживайте `Up` на паузе) меняйте значения кнопками `Left`/`Right` и нажмите `OK` на `Show Extra`, чтобы раскрыть все параметры протокола (автоматически сохраняются по `Back` в `/ext/apps_data/subghz_bruteforcer/bruteforcer.settings`):
- `TimeDelay` (`0`–`255` мс, по умолчанию `6`): пауза между передаваемыми кодами (меньше — быстрее, больше — помогает медленным приёмникам); `Repeats` (`1`–`100`): число передач на код (синхронизировано с `Left`/`Right` в основном списке).
- `Te` (`100`–`600` мкс, отображается для протоколов с `TE`, таких как Holtek HT12X, UNILARM, SMC5326, PT2260, PT2262 или загруженных `.sub`-файлов с `TE`): переопределяет базовую длительность импульса при ушедшей частоте генератора; `PT2262Code` (только для PT2262: `0001`, `0010`, `0100`, `1000`, `1100`, `0F00`, `00F0`, `F000`, `1001`): выбирает код кнопки/открытия, добавляемый после 8 DIP-переключателей.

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
