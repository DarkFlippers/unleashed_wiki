---
title: "Chief Cooker"
description: "Sub-GHz-утилита для взаимодействия с совместимыми беспроводными кухонными RF-устройствами / су-вид."
pack: extra
category: "Sub-GHz"
appid: "chief_cooker"
lastUpdated: false
original: ["https://github.com/denr01/FZ-ChiefCooker", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/chief_cooker"]
---
# Chief Cooker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/chief_cooker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Sub-GHz-утилита для взаимодействия с совместимыми беспроводными кухонными RF-устройствами / су-вид.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Sub-GHz |
| **Путь на SD** | `/ext/apps/Sub-GHz/chief_cooker.fap` |
| **Автор** | Denr01 |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/denr01/FZ-ChiefCooker" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Sub-GHz → Chief Cooker`, чтобы принимать, декодировать, редактировать и передавать сигналы ресторанных пейджеров (например, Retekess T111, iBells ZJ-68).
- Перехваченные сигналы декодируют номер станции, номер пейджера и действие (`Ring`/`Mute` и др.); переключайте кодировку на лету, если автоопределение ошиблось.
- Изменяйте номер пейджера или действие для отправки на один пейджер или вызова всех сразу и сохраняйте именованные станции по категориям фуд-кортов.
- Станции и настройки хранятся в `/ext/apps_data/chief_cooker/stations` и `config.fff`; поддерживается внешний модуль `CC1101` (`5V GPIO` контакт 1) для увеличения дальности.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/denr01/FZ-ChiefCooker)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/chief_cooker)
- [← Все приложения паков](/ru/apps/pack/)
