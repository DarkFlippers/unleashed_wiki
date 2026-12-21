---
title: "ServoTester"
description: "Використовує пін A7 для ШІМ-виходу (PWM) сервоприводу. Має режими: Manual, Center, Auto."
pack: extra
category: "GPIO"
appid: "servotester"
lastUpdated: false
original: ["https://github.com/spin7ion/flipper-servotester", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/servotester"]
---
# ServoTester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/servotester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Використовує пін A7 для ШІМ-виходу (PWM) сервоприводу. Має режими: Manual, Center, Auto.

![Скриншот ServoTester на Flipper Zero](/pack/screens/servotester.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Testers` |
| **Шлях на SD** | `/ext/apps/GPIO/Testers/servotester.fap` |
| **Автор** | Alexander Semion |
| **Версія** | `1.2` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/servotester) |

## Як користуватися

- Підключіть сигнальний провід PWM сервоприводу до піна `A7` Flipper (і 5V на піні 1 / GND, якщо живите малопотужний сервопривід від Flipper).
- Відкрийте `Apps → GPIO → Testers → ServoTester` і перемикайтеся між режимами `Manual`, `Center` та `Auto` для перевірки сервоприводу.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/spin7ion/flipper-servotester)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/servotester)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/servotester)
- [← Усі застосунки пакетів](/ua/apps/pack/)
