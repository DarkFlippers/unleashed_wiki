---
title: "Varta"
description: "Приложение для работы с ключами и считывателями Варта-М (Varta-M)."
pack: base
category: "RFID"
appid: "varta"
lastUpdated: false
original: ["https://github.com/DarkFlippers/varta", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/varta"]
---
# Varta

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/varta.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Приложение для работы с ключами и считывателями Варта-М (Varta-M).

![Скриншот Varta на Flipper Zero](/pack/screens/varta.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | RFID |
| **Путь на SD** | `/ext/apps/RFID/varta.fap` |
| **Автор** | mishamyte |
| **Версия** | `1.1` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/DarkFlippers/varta" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → RFID → Varta` и выберите `Read`, приложив брелок Varta-M (`АКД-2020М`) к задней стороне Flipper для проверки ID и скрытой метки защиты от копирования.
- Чтение сообщает `Genuine key`, `Unprotected clone` (обычная копия EM4100, не откроет дверь), `Not a Varta key` или `Not an EM4100`.
- Используйте `Add Manually`, чтобы восстановить полностью рабочий ключ только по номеру ID, напечатанному на брелоке.
- Запустите `Emulate` для открытия совместимых домофонов, `Info` для просмотра полей или `Save T5577 Dump` для сохранения дампа `.rfid` в `/ext/lfrfid`.

## Заметки пака

Чтение, определение и эмуляция домофонных ключей Варта-М (Varta-M), восстановление рабочего ключа по номеру на корпусе брелока и проверка запросов считывателя.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/DarkFlippers/varta)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/varta)
- [← Все приложения паков](/ru/apps/pack/)
