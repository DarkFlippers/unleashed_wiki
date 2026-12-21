---
title: "Servo Tester 2"
description: "Використовує пін A7 для генерації ШІМ-сигналу (PWM) керування сервоприводом."
pack: extra
category: "GPIO"
appid: "servotester2"
lastUpdated: false
original: ["https://github.com/mhasbini/ServoTesterApp/tree/master", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ServoTesterApp"]
---
# Servo Tester 2

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/servotester2.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Використовує пін A7 для генерації ШІМ-сигналу (PWM) керування сервоприводом.

![Скриншот Servo Tester 2 на Flipper Zero](/pack/screens/servotester2.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Testers` |
| **Шлях на SD** | `/ext/apps/GPIO/Testers/servotester2.fap` |
| **Автор** | @mhasbini |
| **Версія** | `1.0` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/mhasbini/ServoTesterApp/tree/master" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть сигнальний ШІМ-пін сервоприводу до Flipper `A7` та з'єднайте живлення сервоприводу зі спільним `GND` Flipper.
- Відкрийте `Apps → GPIO → Testers → Servo Tester 2` і натискайте `Up`/`Down`, щоб перемикатися між режимами `Manual`, `Center` і `Sweep`.
- У режимі `Manual` (0°–180°) натискайте `Left`, щоб збільшити кут на 10°, і `Right`, щоб зменшити на 10°.
- `Center` переводить сервопривід у 90°; `Sweep` чергує 0° і 180° кожну 1 секунду.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/mhasbini/ServoTesterApp/tree/master)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ServoTesterApp)
- [← Усі застосунки пакетів](/ua/apps/pack/)
