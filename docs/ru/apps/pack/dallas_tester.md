---
title: "Dallas Tester"
description: "Тестер ключей и заготовок Dallas iButton в режиме «только чтение»: измеряет длительность импульса присутствия 1-Wire (tPDL) счётчиком циклов DWT с разбросом/джиттером, tPDH и кодом семейства. Никогда не записывает на ключ."
pack: base
category: "iButton"
appid: "dallas_tester"
lastUpdated: false
original: ["https://github.com/DarkFlippers/flipper-dallas-tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper-dallas-tester"]
---
# Dallas Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dallas_tester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">iButton</span>
</div>

Тестер ключей и заготовок Dallas iButton в режиме «только чтение»: измеряет длительность импульса присутствия 1-Wire (tPDL) счётчиком циклов DWT с разбросом/джиттером, tPDH и кодом семейства. Никогда не записывает на ключ.

![Скриншот Dallas Tester на Flipper Zero](/pack/screens/dallas_tester.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | iButton |
| **Путь на SD** | `/ext/apps/iButton/dallas_tester.fap` |
| **Автор** | mishamyte |
| **Версия** | `0.1` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

- Откройте `Apps → iButton → Dallas Tester` и выберите `Test` (режим только чтения; ничего не записывает на ключи).
- Приложите ключ или заготовку Dallas iButton (DS1990A, RW1990, TM1990) к контактам iButton Flipper.
- Проверьте `FAM` (`01` для DS1990), `CRC ok` и медианное `tPDL` (~100–160 мкс указывает на надёжную заготовку для строгих домофонов).

## Заметки пака

Стендовый измеритель tPDL и кода семейства в режиме только чтения для ключей и заготовок iButton / Dallas (DS1990A, RW1990, TM1990 …).

## Как установить

Предустановлено в стандартной сборке Unleashed и сборке e. Для отдельной установки скачайте Base-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/DarkFlippers/flipper-dallas-tester)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper-dallas-tester)
- [← Все приложения паков](/ru/apps/pack/)
