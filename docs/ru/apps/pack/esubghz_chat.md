---
title: "Enhanced Sub-Ghz Chat"
description: "Отправка текстовых сообщений по радиоканалу Sub-GHz на другие Flipper Zero."
pack: extra
category: "Sub-GHz"
appid: "esubghz_chat"
lastUpdated: false
original: ["https://github.com/twisted-pear/esubghz_chat", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/esubghz_chat"]
---
# Enhanced Sub-Ghz Chat

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esubghz_chat.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Отправка текстовых сообщений по радиоканалу Sub-GHz на другие Flipper Zero.

![Скриншот Enhanced Sub-Ghz Chat на Flipper Zero](/pack/screens/esubghz_chat.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Sub-GHz |
| **Путь на SD** | `/ext/apps/Sub-GHz/esubghz_chat.fap` |
| **Автор** | @twisted-pear & @xMasterX & more in ReadMe |
| **Версия** | `1.6` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/esubghz_chat) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/twisted-pear/esubghz_chat" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Sub-GHz → Enhanced Sub-Ghz Chat`, выберите режим ключа (`No encryption`, `Password`, `Hex Key`, `Generate Key` или `Read Key from NFC`) и введите частоту в `Hz`.
- Введите сообщение (или оставьте пустым, чтобы сразу открыть чат); нажмите `Back` для нового ввода и `Right`, чтобы показать hex-ключ или передать его по NFC на другой Flipper.
- В окне чата удерживайте `OK` для блокировки клавиатуры и быстро нажмите `Back` трижды для разблокировки (поддерживается `5V GPIO` контакт 1 для внешних RF-модулей).
- В режиме `No encryption` чат совместим со встроенным Sub-GHz чатом CLI Flipper (в чате будут видны сырые escape-последовательности CLI).

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/twisted-pear/esubghz_chat)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/esubghz_chat)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/esubghz_chat)
- [← Все приложения паков](/ru/apps/pack/)
