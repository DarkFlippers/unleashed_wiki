---
title: "FlipBIP Crypto Wallet"
description: "Криптокошелёк для Flipper Zero."
pack: extra
category: "Tools"
appid: "flipbip"
lastUpdated: false
original: ["https://github.com/xtruan/FlipBIP", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipBIP"]
---
# FlipBIP Crypto Wallet

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipbip.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Инструменты / Crypto</span>
</div>

Криптокошелёк для Flipper Zero.

![Скриншот FlipBIP Crypto Wallet на Flipper Zero](/pack/screens/flipbip.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инструменты |
| **Подпапка** | `Crypto` |
| **Путь на SD** | `/ext/apps/Tools/Crypto/flipbip.fap` |
| **Автор** | Struan Clark (xtruan) |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/flipbip) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/xtruan/FlipBIP" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Tools → Crypto → FlipBIP Crypto Wallet`, чтобы генерировать BIP39-мнемоники из `12`, `18` или `24` слов (настраивается) с помощью аппаратного ГСЧ Flipper.
- Выводит офлайн HD-кошельки для BTC (`m/44'/0'/0'/0` и SegWit BIP84 `m/84'/0'/0'/0` `bc1q...`), ETH (`m/44'/60'/0'/0`), DOGE (`m/44'/3'/0'/0`) и прозрачного ZEC (`m/44'/133'/0'/0`).
- Также генерирует совместимый с Ledger XMR (`m/44'/128'/0'/0`), отображая сид из 25 слов, основной адрес, субадреса 1–5 и приватные ключи spend/view.
- Управляйте сохранёнными кошельками в `/ext/apps_data/flipbip`.
- Работает на пределе ОЗУ Flipper: если запуск завершился ошибкой `furi_check failed`, просто откройте приложение ещё раз.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/xtruan/FlipBIP)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipBIP)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flipbip)
- [← Все приложения паков](/ru/apps/pack/)
