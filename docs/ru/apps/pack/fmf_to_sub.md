---
title: "Music to Sub-GHz Radio"
description: "Конвертирует музыкальные файлы Flipper (.FMF и .TXT) в файлы Sub-GHz (.SUB)."
pack: extra
category: "Sub-GHz"
appid: "fmf_to_sub"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/fmf_to_sub", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fmf_to_sub"]
---
# Music to Sub-GHz Radio

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fmf_to_sub.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Конвертирует музыкальные файлы Flipper (.FMF и .TXT) в файлы Sub-GHz (.SUB).

![Скриншот Music to Sub-GHz Radio на Flipper Zero](/pack/screens/fmf_to_sub.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Sub-GHz |
| **Путь на SD** | `/ext/apps/Sub-GHz/fmf_to_sub.fap` |
| **Автор** | jamisonderek |
| **Версия** | `1.2` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/fmf_to_sub) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/fmf_to_sub" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Sub-GHz → Music to Sub-GHz Radio`, выберите `Configure`, задайте `Frequency` и `Modulation` (`AM650` хорошо подходит по умолчанию), затем нажмите `Back`.
- Выберите `Convert`, кнопками `Left`/`Right` укажите номер выходного файла `.sub`, нажмите `OK` и выберите мелодию `.fmf` или `.txt` для экспорта `Flip<N>.sub` в `/ext/subghz/`.
- Чтобы прослушать на другом Flipper, откройте `Sub-GHz → Read RAW → Configure`, выставьте те же `Frequency` и `Modulation`, переключите `Sound` в `On`, нажмите `Back` и затем `OK` (`Rec`).

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/fmf_to_sub)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fmf_to_sub)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/fmf_to_sub)
- [← Все приложения паков](/ru/apps/pack/)
