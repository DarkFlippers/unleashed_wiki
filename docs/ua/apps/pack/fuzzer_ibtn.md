---
title: "iButton Fuzzer"
description: "Фаззер для зчитувачів iButton."
pack: base
category: "iButton"
appid: "fuzzer_ibtn"
lastUpdated: false
original: ["https://github.com/DarkFlippers/Multi_Fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer"]
---
# iButton Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fuzzer_ibtn.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">iButton</span>
</div>

Фаззер для зчитувачів iButton.

![Скриншот iButton Fuzzer на Flipper Zero](/pack/screens/fuzzer_ibtn.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | iButton |
| **Шлях на SD** | `/ext/apps/iButton/fuzzer_ibtn.fap` |
| **Автор** | gid9798 xMasterX |
| **Версія** | `1.8` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/fuzzer_ibtn) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/DarkFlippers/Multi_Fuzzer" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → iButton → iButton Fuzzer` і виберіть протокол (`DS1990` Dallas, `Metakom` або `Cyfral`).
- Виберіть режим атаки: `Default Values` (вбудований список), `Load UIDs from file` (власний `.txt` у `/ext/ibtnfuzzer`), `Load file` (перебір байтів ключа FlipperFormat) або `BFCustomer ID` (однобайтовий перебір).
- Налаштуйте затримку Time Delay (`TD`) і час емуляції Emulation Time (`EmT`) від `0.00` до `8.00s` (коротке натискання `±0.01s`, довге `±0.10s`; `0.00` використовує мінімальну ненульову затримку), приклавши контакти до зчитувача.

## Примітки пакету

оригінал від xMasterX.

## Детальний посібник

- [Читати повний посібник у вікі для цього застосунку](/ua/ibutton/fuzzer)

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/DarkFlippers/Multi_Fuzzer)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/fuzzer_ibtn)
- [← Усі застосунки пакетів](/ua/apps/pack/)
