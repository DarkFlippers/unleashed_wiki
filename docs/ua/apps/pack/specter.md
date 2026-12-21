---
title: "Specter"
description: "Засіб контрспостереження: пасивно виявляє активні поля NFC-зчитувачів/скімерів 13,56 МГц поблизу (приховані POS-скімери, несанкціоновані дверні зчитувачі) за допомогою вбудованого NFC-чипа."
pack: extra
category: "NFC"
appid: "specter"
lastUpdated: false
original: ["https://github.com/at0m-b0mb/Specter-FlipperZero", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/specter"]
---
# Specter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/specter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Засіб контрспостереження: пасивно виявляє активні поля NFC-зчитувачів/скімерів 13,56 МГц поблизу (приховані POS-скімери, несанкціоновані дверні зчитувачі) за допомогою вбудованого NFC-чипа.

![Скриншот Specter на Flipper Zero](/pack/screens/specter.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | NFC |
| **Шлях на SD** | `/ext/apps/NFC/specter.fap` |
| **Автор** | at0m-b0mb |
| **Версія** | `3.1.1` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/specter) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/at0m-b0mb/Specter-FlipperZero" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → NFC → Specter`, щоб пасивно виявляти активні NFC-поля 13.56 МГц без передачі.
- Виберіть `Sweep` для точного пошуку зчитувача, `Fingerprint` для класифікації його поведінки, `Site Survey` для перевірки приміщення або `Watch Mode` для автономного моніторингу.
- Налаштуйте `Sensitivity`, `Survey time`, `Meter scale` і сповіщення (`Sound`, `Vibrate`, `LED`, `Stealth`) під своє середовище.
- Увімкніть `Save findings` для запису виявлень у `/ext/apps_data/specter/logbook.csv` і `logbook.txt` або очистіть їх через `Clear logbook...`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/at0m-b0mb/Specter-FlipperZero)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/specter)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/specter)
- [← Усі застосунки пакетів](/ua/apps/pack/)
