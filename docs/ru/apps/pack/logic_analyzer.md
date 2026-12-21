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

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/g3gg0/flipper-logic_analyzer" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите до 8 цифровых каналов (`C0` ch0, `C1` ch1, `C3` ch2, `B2` ch3, `B3` ch4, `A4` ch5, `A6` ch6, `A7` ch7) и соедините Flipper с ПК по USB.
- Откройте `Apps → GPIO → Testers → Logic Analyzer`, затем добавьте устройство `Openbench Logic Sniffer (ols)` в PulseView на втором последовательном порте Flipper (или запустите `pulseview -d ols:conn=/dev/ttyACM1`).
- Запустите однократный захват (до `16,384` отсчётов, диапазон ~100 кГц; любой настроенный триггер срабатывает по изменению сигнала) и закрывайте/открывайте окно захвата PulseView между запусками.

## Заметки пака

См. инструкцию по использованию.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/g3gg0/flipper-logic_analyzer)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/logic_analyzer)
- [← Все приложения паков](/ru/apps/pack/)
