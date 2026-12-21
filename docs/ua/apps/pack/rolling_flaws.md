---
title: "Subghz Rolling Flaws"
description: "Приймач динамічного коду (версія 1.5), призначений для вивчення вразливостей rolling code."
pack: base
category: "Sub-GHz"
appid: "rolling_flaws"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/apps/rolling-flaws", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/rolling_flaws"]
---
# Subghz Rolling Flaws

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/rolling_flaws.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Приймач динамічного коду (версія 1.5), призначений для вивчення вразливостей rolling code.

![Скриншот Subghz Rolling Flaws на Flipper Zero](/pack/screens/rolling_flaws.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | Sub-GHz |
| **Шлях на SD** | `/ext/apps/Sub-GHz/rolling_flaws.fap` |
| **Автор** | CodeAllNight & jamisonderek |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/apps/rolling-flaws" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Sub-GHz → Subghz Rolling Flaws` (навчальний симулятор динамічних кодів) і зайдіть у `Config`, щоб задати `Frequency`, `Protocol`, `Replay attack`, `Window [next]` і `Window [future]`.
- Виберіть `Sync Remote` для прив'язки тестового пульта, а потім у `Receive Signals` тестуйте вразливості Replay, Cloning, Window-Next, Future (2 сусідні коди), Rollback, KGB та ENC00 KeeLoq.
- Використовуйте `Transmit Signal` або `Reset count to 0` між навчальними сценаріями.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/apps/rolling-flaws)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/rolling_flaws)
- [← Усі застосунки пакетів](/ua/apps/pack/)
