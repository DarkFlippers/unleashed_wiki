---
title: "MP3 Player"
description: "Відтворюйте будь-які MP3-файли через вбудований динамік, підсилювач MAX98357A I2S або фільтрований PAM8403."
pack: extra
category: "Media"
appid: "mp3_player"
lastUpdated: false
original: ["https://github.com/coolshrimp/flipperzero-mp3-player", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero_mp3_player"]
---
# MP3 Player

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mp3_player.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Медіа / Players</span>
</div>

Відтворюйте будь-які MP3-файли через вбудований динамік, підсилювач MAX98357A I2S або фільтрований PAM8403.

![Скриншот MP3 Player на Flipper Zero](/pack/screens/mp3_player.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Медіа |
| **Підтека** | `Players` |
| **Шлях на SD** | `/ext/apps/Media/Players/mp3_player.fap` |
| **Автор** | Coolshrimp |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/mp3_player) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/coolshrimp/flipperzero-mp3-player" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Розмістіть MP3-файли у `/ext/music` (або виберіть інший каталог у вбудованому виборі папок) і відкрийте `Apps → Media → Players → MP3 Player`.
- Вибирайте один вихід одночасно (`Internal`, `MAX98357A` або `PAM8403`) із регулюванням гучності, повтором і довідкою розпіновки в застосунку; налаштування зберігаються у `/ext/apps_data/mp3_player`.
- Підключайте зовнішнє обладнання до GPIO `A4`/`A6`/`A7`/`B3` і `5V` (пін 1); `PAM8403` видає потік PDM 500 кГц на `pin 3`/`PA6` і потребує зовнішнього RC-фільтра нижніх частот.
- Відтворення через внутрішній п'єзодинамік дуже тихе й низької якості через апаратні обмеження; для гучного чистого звуку рекомендовано зовнішній I2S-підсилювач `MAX98357A`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/coolshrimp/flipperzero-mp3-player)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero_mp3_player)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/mp3_player)
- [← Усі застосунки пакетів](/ua/apps/pack/)
