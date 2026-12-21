---
title: "DTMF Dolphin"
description: "Генератор DTMF-тонов (Dual-Tone Multi-Frequency), Bluebox и Redbox."
pack: base
category: "Tools"
appid: "dtmf_dolphin"
lastUpdated: false
original: ["https://github.com/litui/dtmf_dolphin", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dtmf_dolphin"]
---
# DTMF Dolphin

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dtmf_dolphin.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">Инструменты</span>
</div>

Генератор DTMF-тонов (Dual-Tone Multi-Frequency), Bluebox и Redbox.

![Скриншот DTMF Dolphin на Flipper Zero](/pack/screens/dtmf_dolphin.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | Инструменты |
| **Путь на SD** | `/ext/apps/Tools/dtmf_dolphin.fap` |
| **Автор** | @litui & @xMasterX |
| **Версия** | `1.4` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/dtmf_dolphin) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/litui/dtmf_dolphin" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Tools → DTMF Dolphin` и выберите `Dialer`, `Bluebox`, `Redbox (US)`/`(UK)`/`(CA)` или `Misc`.
- Используйте крестовину и `OK` для воспроизведения тональных последовательностей через динамик Flipper или GPIO `A6` (контакт 3).
- Аппаратное примечание: тон `2600 Hz` звучит примерно на `33 Hz` выше из-за ограничений частоты дискретизации, а ШИМ-пищалка Flipper искажает синусоиду, поэтому строгие DTMF-декодеры могут не распознать звук из динамика.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/litui/dtmf_dolphin)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dtmf_dolphin)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/dtmf_dolphin)
- [← Все приложения паков](/ru/apps/pack/)
