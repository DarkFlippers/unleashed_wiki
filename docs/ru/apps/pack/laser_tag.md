---
title: "Laser Tag"
description: "Игра «Лазертаг» для Flipper Zero."
pack: extra
category: "Games"
appid: "laser_tag"
lastUpdated: false
original: ["https://github.com/RocketGod-Git/Flipper-Zero-Laser-Tag", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/laser_tag_game"]
---
# Laser Tag

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/laser_tag.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Игры / Arcade</span>
</div>

Игра «Лазертаг» для Flipper Zero.

![Скриншот Laser Tag на Flipper Zero](/pack/screens/laser_tag.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Игры |
| **Подпапка** | `Arcade` |
| **Путь на SD** | `/ext/apps/Games/Arcade/laser_tag.fap` |
| **Автор** | @RocketGod-git & @jamisonderek |
| **Версия** | `2.3` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/laser_tag) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/RocketGod-Git/Flipper-Zero-Laser-Tag" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Games → Arcade → Laser Tag` на всех участвующих Flipper и выберите `Left`/`Right` красную или синюю команду.
- Наведите ИК-трансивер на соперников и нажмите `OK` для выстрела, `Down` для перезарядки, когда кончатся патроны, и `Back` для выхода.
- Подключайте внешний GPIO ИК-бластер (например, Rabbit Labs Masta-Blasta на `5V` контакт 1 / `A7` контакт 2) прямо во время игры для смены оружия на лету.
- Сканируйте RFID-метки боеприпасов `T5577`/`EM4100`: `13 37 00 FD 0A` (универсальная), `13 37 A1 FD 0A` (красная) или `13 37 B2 FD 0A` (синяя) — последний байт задаёт количество патронов.

## Заметки пака

Работает через ИК-порт.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/RocketGod-Git/Flipper-Zero-Laser-Tag)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/laser_tag_game)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/laser_tag)
- [← Все приложения паков](/ru/apps/pack/)
