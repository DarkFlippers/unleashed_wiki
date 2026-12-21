---
title: "Subghz Rolling Flaws"
description: "Приёмник динамического кода (версия 1.5) для изучения уязвимостей систем с роллинг-кодом."
pack: base
category: "Sub-GHz"
appid: "rolling_flaws"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/apps/rolling-flaws", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/rolling_flaws"]
---
# Subghz Rolling Flaws

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/rolling_flaws.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Приёмник динамического кода (версия 1.5) для изучения уязвимостей систем с роллинг-кодом.

![Скриншот Subghz Rolling Flaws на Flipper Zero](/pack/screens/rolling_flaws.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | Sub-GHz |
| **Путь на SD** | `/ext/apps/Sub-GHz/rolling_flaws.fap` |
| **Автор** | CodeAllNight & jamisonderek |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/apps/rolling-flaws" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Sub-GHz → Subghz Rolling Flaws` (учебный симулятор динамического кода) и в `Config` задайте `Frequency`, `Protocol`, `Replay attack`, `Window [next]` и `Window [future]`.
- Выберите `Sync Remote` для привязки тестового пульта, затем используйте `Receive Signals`, чтобы проверить уязвимости Replay, Cloning, Window-Next, Future (2 соседних кода), Rollback, KGB и ENC00 KeeLoq.
- Используйте `Transmit Signal` или `Reset count to 0` между учебными сценариями.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/apps/rolling-flaws)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/rolling_flaws)
- [← Все приложения паков](/ru/apps/pack/)
