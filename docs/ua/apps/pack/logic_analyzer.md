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

- Підключіть до 8 цифрових каналів (`C0` — канал 0, `C1` — канал 1 і далі до `A7` — канал 7) та під'єднайте Flipper до комп'ютера через USB.
- Відкрийте `Apps → GPIO → Testers → Logic Analyzer`, а потім додайте пристрій `Openbench Logic Sniffer (ols)` у PulseView на другому послідовному порту Flipper.
- Запустіть одноразове захоплення (до 16 384 вибірок) у PulseView; за потреби повторно відкривайте вікно захоплення між запусками.

## Примітки пакету

Інструкція з використання.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/g3gg0/flipper-logic_analyzer)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/logic_analyzer)
- [← Усі застосунки пакетів](/ua/apps/pack/)
