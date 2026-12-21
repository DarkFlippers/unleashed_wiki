---
title: "ZeroFIDO"
description: "Реализация ключа безопасности FIDO2 / WebAuthn для беспарольной и двухфакторной аутентификации по USB."
pack: extra
category: "Tools"
appid: "zerofido"
lastUpdated: false
original: ["https://github.com/MinorGlitch/zerofido", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/zerofido"]
---
# ZeroFIDO

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/zerofido.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Инструменты</span>
</div>

Реализация ключа безопасности FIDO2 / WebAuthn для беспарольной и двухфакторной аутентификации по USB.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инструменты |
| **Путь на SD** | `/ext/apps/Tools/zerofido.fap` |
| **Автор** | Alex Stoyanov |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/zerofido) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/MinorGlitch/zerofido" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите Flipper Zero по USB (или приложите по NFC там, где поддерживается) и откройте `Apps → Tools → ZeroFIDO`.
- Регистрируйтесь или входите на сайты с поддержкой FIDO2/WebAuthn или устаревшего U2F, подтверждая присутствие пользователя прямо на экране Flipper.
- Управляйте `ClientPIN`, сохранёнными discoverable passkeys (просмотр и удаление), настройками и сбросом устройства прямо в приложении.
- Внимание: ZeroFIDO — экспериментальное приложение, всегда держите резервные способы входа в свои аккаунты.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/MinorGlitch/zerofido)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/zerofido)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/zerofido)
- [← Все приложения паков](/ru/apps/pack/)
