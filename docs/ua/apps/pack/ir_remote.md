---
title: "IR Remote"
description: "Прив’язка будь-яких кнопок ІЧ-пульта до кнопок хрестовини Flipper — альтернативний спосіб керувати ІЧ-пристроями."
pack: extra
category: "Infrared"
appid: "ir_remote"
lastUpdated: false
original: ["https://github.com/Hong5489/ir_remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_remote"]
---
# IR Remote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ir_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Інфрачервоний</span>
</div>

Прив’язка будь-яких кнопок ІЧ-пульта до кнопок хрестовини Flipper — альтернативний спосіб керувати ІЧ-пристроями.

![Скриншот IR Remote на Flipper Zero](/pack/screens/ir_remote.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Інфрачервоний |
| **Шлях на SD** | `/ext/apps/Infrared/ir_remote.fap` |
| **Автор** | @Hong5489 & @friebel & @d4ve10 |
| **Версія** | `1.0` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/Hong5489/ir_remote" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Розмістіть файли призначень `.txt` у `/ext/infrared/remote` (або `/ext/ir_remote`): `REMOTE: /ext/infrared/<file>.ir` з іменами сигналів для короткого натискання (`UP`/`DOWN`/`LEFT`/`RIGHT`/`OK`/`BACK`) та утримання (`UPHOLD`..`OKHOLD`).
- Додайте `REPEATSIGNAL: false`, щоб вимкнути повтор при утриманні, розділяйте до 11 пультів в одному файлі порожніми рядками та за потреби вибирайте внутрішній або зовнішній ІЧ (підтримується `5V` пін 1).
- Відкрийте `Apps → Infrared → IR Remote`, виберіть конфігурацію `.txt`, натискайте/утримуйте кнопки для передачі та утримуйте `Back` для виходу.

## Примітки пакету

покращення від friebel — режим утримання (Hold), підтримка RAW від d4ve10.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/Hong5489/ir_remote)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_remote)
- [← Усі застосунки пакетів](/ua/apps/pack/)
