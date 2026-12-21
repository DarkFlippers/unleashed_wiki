---
title: "Xiaomi Filter Reset"
description: "Сброс и проверка счётчика ресурса NFC-фильтров очистителей воздуха Xiaomi."
pack: extra
category: "NFC"
appid: "xiaomi_filter_reset"
lastUpdated: false
original: ["https://github.com/khmm12/flipper-xiaomi-filter-reset", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/xiaomi_filter_reset"]
---
# Xiaomi Filter Reset

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/xiaomi_filter_reset.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Сброс и проверка счётчика ресурса NFC-фильтров очистителей воздуха Xiaomi.

![Скриншот Xiaomi Filter Reset на Flipper Zero](/pack/screens/xiaomi_filter_reset.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | NFC |
| **Путь на SD** | `/ext/apps/NFC/xiaomi_filter_reset.fap` |
| **Автор** | khmm12 |
| **Версия** | `1.0` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/xiaomi_filter_reset) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/khmm12/flipper-xiaomi-filter-reset" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → NFC → Xiaomi Filter Reset` и выберите `Check filter life` или `Reset filter life`.
- Приложите наклейку/диск NTAG213 фильтра (обычно на картонном ободке) плашмя к задней стороне Flipper до появления `Done! Filter life restored to 100%`.
- Приложение автоматически вычисляет пароль по UID метки и сбрасывает только счётчик ресурса — очищайте или меняйте сам фильтрующий элемент по мере необходимости.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/khmm12/flipper-xiaomi-filter-reset)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/xiaomi_filter_reset)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/xiaomi_filter_reset)
- [← Все приложения паков](/ru/apps/pack/)
