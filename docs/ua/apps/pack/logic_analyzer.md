---
title: "Logic Analyzer"
description: "Використання Flipper як логічного аналізатора Openbench Logic Sniffer (OLS) у PulseView."
pack: extra
category: "GPIO"
appid: "logic_analyzer"
lastUpdated: false
original: ["https://github.com/g3gg0/flipper-logic_analyzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer"]
---
# Logic Analyzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/logic_analyzer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Використання Flipper як логічного аналізатора Openbench Logic Sniffer (OLS) у PulseView.

![Скриншот Logic Analyzer на Flipper Zero](/pack/screens/logic_analyzer.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Testers` |
| **Шлях на SD** | `/ext/apps/GPIO/Testers/logic_analyzer.fap` |
| **Автор** | @g3gg0 |
| **Версія** | `1.0` |
| **Офіційний каталог** | [Опубліковано UFW](https://lab.flipper.net/apps/logic_analyzer) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/g3gg0/flipper-logic_analyzer" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть до 8 цифрових каналів (`C0` ch0, `C1` ch1, `C3` ch2, `B2` ch3, `B3` ch4, `A4` ch5, `A6` ch6, `A7` ch7) і з'єднайте Flipper із ПК через USB.
- Відкрийте `Apps → GPIO → Testers → Logic Analyzer`, потім додайте пристрій `Openbench Logic Sniffer (ols)` у PulseView на другому послідовному порту Flipper (або запустіть `pulseview -d ols:conn=/dev/ttyACM1`).
- Запустіть одноразове захоплення (до `16,384` вибірок, діапазон ~100 кГц; будь-який заданий тригер спрацьовує на зміну сигналу) та закривайте/перевідкривайте вікно захоплення PulseView між запусками.

## Примітки пакету

Інструкція з використання.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/g3gg0/flipper-logic_analyzer)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/logic_analyzer)
- [← Усі застосунки пакетів](/ua/apps/pack/)
