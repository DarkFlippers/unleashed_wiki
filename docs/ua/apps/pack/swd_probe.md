---
title: "SWD Probe"
description: "Зонд ARM SWD (Single Wire Debug)."
pack: base
category: "GPIO"
appid: "swd_probe"
lastUpdated: false
original: ["https://github.com/g3gg0/flipper-swd_probe", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/swd_probe"]
---
# SWD Probe

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/swd_probe.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Зонд ARM SWD (Single Wire Debug).

![Скриншот SWD Probe на Flipper Zero](/pack/screens/swd_probe.png)

| | |
|---|---|
| **Пакет** | Base Pack |
| **Категорія** | GPIO |
| **Підтека** | `Programmers` |
| **Шлях на SD** | `/ext/apps/GPIO/Programmers/swd_probe.fap` |
| **Автор** | @g3gg0 & (fixes by @xMasterX) |
| **Версія** | `1.4` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/swd_probe) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/g3gg0/flipper-swd_probe" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- З'єднайте `GND` Flipper із цільовою платою та підключіть два тестові щупи до будь-яких двох пінів роз'єму GPIO Flipper.
- Відкрийте `Apps → GPIO → Programmers → SWD Probe` і торкайтеся контактних майданчиків на платі, доки Flipper не подасть звуковий сигнал і не покаже визначену розпіновку SWD та регістр ID чипа.
- Для автоматизації розмістіть скрипти `.swd` у `/sd/swd/` з командами на кшталт `apscan`, `apselect`, `mem_dump`, `mem_write`, `swd_clock_delay` і `block_size` (`4`–`4096`).

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у **стандартній** збірці Unleashed та збірці <span class="ul-build-tag ul-build-e">e</span>. Для окремого встановлення завантажте пакет Base із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/g3gg0/flipper-swd_probe)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/swd_probe)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/swd_probe)
- [← Усі застосунки пакетів](/ua/apps/pack/)
