---
title: "SWD Probe"
description: "Программатор-отладчик ARM SWD (Single Wire Debug)."
pack: base
category: "GPIO"
appid: "swd_probe"
lastUpdated: false
original: ["https://github.com/g3gg0/flipper-swd_probe", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/swd_probe"]
---
# SWD Probe

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/swd_probe.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Программатор-отладчик ARM SWD (Single Wire Debug).

![Скриншот SWD Probe на Flipper Zero](/pack/screens/swd_probe.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | GPIO |
| **Подпапка** | `Programmers` |
| **Путь на SD** | `/ext/apps/GPIO/Programmers/swd_probe.fap` |
| **Автор** | @g3gg0 & (fixes by @xMasterX) |
| **Версия** | `1.4` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/swd_probe) |

## Как пользоваться

- Подключите `GND` Flipper к целевой плате и подсоедините два щупа к любым двум контактам разъёма GPIO Flipper.
- Откройте `Apps → GPIO → Programmers → SWD Probe` и касайтесь тестовых площадок на плате, пока Flipper не подаст звуковой сигнал при валидном SWD-ответе.
- Считайте определённую распиновку SWD и регистр ID чипа прямо с экрана.

## Как установить

Предустановлено в стандартной сборке Unleashed и сборке e. Для отдельной установки скачайте Base-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/g3gg0/flipper-swd_probe)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/swd_probe)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/swd_probe)
- [← Все приложения паков](/ru/apps/pack/)
