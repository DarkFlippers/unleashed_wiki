---
title: "ZeroFIDO"
description: "Реалізація ключа безпеки FIDO2 / WebAuthn для безпарольної та двофакторної автентифікації через USB."
pack: extra
category: "Tools"
appid: "zerofido"
lastUpdated: false
original: ["https://github.com/MinorGlitch/zerofido", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/zerofido"]
---
# ZeroFIDO

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/zerofido.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Інструменти</span>
</div>

Реалізація ключа безпеки FIDO2 / WebAuthn для безпарольної та двофакторної автентифікації через USB.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Інструменти |
| **Шлях на SD** | `/ext/apps/Tools/zerofido.fap` |
| **Автор** | Alex Stoyanov |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/zerofido) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/MinorGlitch/zerofido" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть Flipper Zero через USB (або прикладіть через NFC, де це підтримується) і відкрийте `Apps → Tools → ZeroFIDO`.
- Реєструйтеся або входьте на сайти з FIDO2/WebAuthn чи застарілим U2F та підтверджуйте запити присутності користувача прямо на екрані Flipper.
- Керуйте `ClientPIN`, збереженими discoverable passkeys (перегляд деталей або видалення), налаштуваннями та скиданням пристрою всередині застосунку.
- Увага: ZeroFIDO експериментальний — завжди майте резервні способи входу до своїх облікових записів.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/MinorGlitch/zerofido)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/zerofido)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/zerofido)
- [← Усі застосунки пакетів](/ua/apps/pack/)
