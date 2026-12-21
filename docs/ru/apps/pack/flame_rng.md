---
title: "Flame RNG"
description: "Генератор случайных чисел (ГСЧ), использующий шум от пламени и других ИК-источников."
pack: extra
category: "Infrared"
appid: "flame_rng"
lastUpdated: false
original: ["https://github.com/OrionW06/Flame-RNG", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flame_rng"]
---
# Flame RNG

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flame_rng.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Инфракрасный порт</span>
</div>

Генератор случайных чисел (ГСЧ), использующий шум от пламени и других ИК-источников.

![Скриншот Flame RNG на Flipper Zero](/pack/screens/flame_rng.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инфракрасный порт |
| **Путь на SD** | `/ext/apps/Infrared/flame_rng.fap` |
| **Автор** | OrionW06 |
| **Версия** | `0.3` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/flame_rng) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/OrionW06/Flame-RNG" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Infrared → Flame RNG` и направьте ИК-приёмник Flipper на пламя (например, зажигалки) или другой переменный источник ИК-излучения.
- Снимайте флуктуации ИК-сигнала с помощью элементов на экране для генерации случайных значений, сохраняемых в `/ext/random_gen`.
- Только демонстрационный инструмент: ИК-энтропии пламени недостаточно для криптографии и критичных к безопасности задач.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/OrionW06/Flame-RNG)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flame_rng)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flame_rng)
- [← Все приложения паков](/ru/apps/pack/)
