---
title: "Logic Analyzer"
description: "Использование Flipper Zero как логического анализатора Openbench Logic Sniffer (OLS) в PulseView."
pack: extra
category: "GPIO"
appid: "logic_analyzer"
lastUpdated: false
original: ["https://github.com/g3gg0/flipper-logic_analyzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer"]
---
# Logic Analyzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/logic_analyzer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Использование Flipper Zero как логического анализатора Openbench Logic Sniffer (OLS) в PulseView.

![Скриншот Logic Analyzer на Flipper Zero](/pack/screens/logic_analyzer.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Testers` |
| **Путь на SD** | `/ext/apps/GPIO/Testers/logic_analyzer.fap` |
| **Автор** | @g3gg0 |
| **Версия** | `1.0` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/logic_analyzer) |

## Как пользоваться

- Подключите до 8 цифровых каналов (`C0` — канал 0, `C1` — канал 1, вплоть до `A7` — канал 7) и подсоедините Flipper к компьютеру по USB.
- Откройте `Apps → GPIO → Testers → Logic Analyzer`, затем добавьте устройство `Openbench Logic Sniffer (ols)` в PulseView на втором последовательном порту Flipper.
- Запустите однократный захват (до 16 384 отсчётов) в PulseView; при необходимости переоткрывайте окно захвата между запусками.

## Заметки пака

См. инструкцию по использованию.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/g3gg0/flipper-logic_analyzer)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/logic_analyzer)
- [← Все приложения паков](/ru/apps/pack/)
