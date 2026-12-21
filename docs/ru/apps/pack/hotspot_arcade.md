---
title: "Hotspot Arcade"
description: "Поднятие офлайн-точки доступа для сетевых мини-игр на плате ESP32 Wi-Fi (официальная плата S2, WROOM или C5)."
pack: extra
category: "GPIO"
appid: "hotspot_arcade"
lastUpdated: false
original: ["https://github.com/tarikbc/hotspot-arcade", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hotspot_arcade"]
---
# Hotspot Arcade

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/hotspot_arcade.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Поднятие офлайн-точки доступа для сетевых мини-игр на плате ESP32 Wi-Fi (официальная плата S2, WROOM или C5).

![Скриншот Hotspot Arcade на Flipper Zero](/pack/screens/hotspot_arcade.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `ESP32` |
| **Путь на SD** | `/ext/apps/GPIO/ESP32/hotspot_arcade.fap` |
| **Автор** | Tarik Caramanico |
| **Версия** | `1.10.1` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/hotspot_arcade) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/tarikbc/hotspot-arcade" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите поддерживаемую плату ESP32 (официальная WiFi Dev Board `ESP32-S2`, `ESP32 WROOM` или `ESP32-C5`) к UART (`TX` 13 / `RX` 14) и `5V` (контакт 1).
- Откройте `Apps → GPIO → ESP32 → Hotspot Arcade`, выберите модель платы и запустите открытую точку доступа Wi-Fi; ближайшие телефоны подключаются через captive-портал в браузере без интернета и установки приложений.
- Flipper ведёт лобби и таблицу очков, пока ESP32 запускает 20 игр на телефонах (`Trivia` из пакетов на SD, `Would You Rather`, `Word Scramble`, `Spectrum`, `Kiss Marry Kill`, `Secrets`) с эмодзи-аватарами и реакциями.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/tarikbc/hotspot-arcade)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hotspot_arcade)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/hotspot_arcade)
- [← Все приложения паков](/ru/apps/pack/)
