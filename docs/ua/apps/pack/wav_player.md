---
title: "WAV Player"
description: "Аудіоплеєр для WAV-файлів: рекомендовано конвертувати файли в unsigned 8-bit PCM stereo, хоча можуть працювати й інші формати."
pack: base
category: "Media"
appid: "wav_player"
lastUpdated: false
original: ["https://github.com/flipperdevices/flipperzero-firmware/tree/zlo/wav-player", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wav_player"]
---
# WAV Player

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wav_player.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Медіа / Players</span>
</div>

Аудіоплеєр для WAV-файлів: рекомендовано конвертувати файли в unsigned 8-bit PCM stereo, хоча можуть працювати й інші формати.

![Скриншот WAV Player на Flipper Zero](/pack/screens/wav_player.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | Медіа |
| **Підтека** | `Players` |
| **Шлях на SD** | `/ext/apps/Media/Players/wav_player.fap` |
| **Автор** | @DrZlo13 & (ported, fixed by @xMasterX), (improved by @LTVA1) |
| **Версія** | `1.4` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/wav_player) |

## Як користуватися

- Скопіюйте 8-бітні або 16-бітні моно/стерео `.wav`-файли до `/ext/wav_player` на microSD-карті.
- Відкрийте `Apps → Media → Players → WAV Player` і виберіть `.wav`-файл для відтворення через вбудований динамік.
- За бажанням можна знімати зовнішній аудіосигнал безпосередньо з піна GPIO `A6` (пін 3).

## Примітки пакету

Виправлено та покращено LTVA1 -> Також виводить аудіо на пін `PA6` `3(A6)`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/flipperdevices/flipperzero-firmware/tree/zlo/wav-player)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wav_player)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/wav_player)
- [← Усі застосунки пакетів](/ua/apps/pack/)
