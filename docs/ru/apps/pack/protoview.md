---
title: "ProtoView"
description: "Инструмент для обнаружения, визуализации, редактирования и повтора цифровых радиосигналов."
pack: base
category: "Sub-GHz"
appid: "protoview"
lastUpdated: false
original: ["https://github.com/antirez/protoview", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protoview"]
---
# ProtoView

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/protoview.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Analyzers</span>
</div>

Инструмент для обнаружения, визуализации, редактирования и повтора цифровых радиосигналов.

![Скриншот ProtoView на Flipper Zero](/pack/screens/protoview.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | Sub-GHz |
| **Подпапка** | `Analyzers` |
| **Путь на SD** | `/ext/apps/Sub-GHz/Analyzers/protoview.fap` |
| **Автор** | @antirez & (fixes by @xMasterX) |
| **Версия** | `1.3` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/protoview) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/antirez/protoview" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Sub-GHz → Analyzers → ProtoView`, чтобы захватывать и визуализировать сырые последовательности импульсов Sub-GHz.
- Переключайтесь кнопками `Left` и `Right` между осциллограммой, настройками частоты/модуляции, декодерами протоколов и экраном правки/повтора; нажмите `Back` для возврата к самому длинному связному сигналу.
- Встроенные декодеры распознают датчики TPMS (Renault, Toyota, Schrader, Citroen, Ford), Microchip HCS200/300/301 KeeLoq, термометры Oregon v2 и пульты PT2262/SC5262.
- Декодированные сигналы можно передискретизировать в чистые эталонные длительности импульсов и передать повторно.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/antirez/protoview)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protoview)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/protoview)
- [← Все приложения паков](/ru/apps/pack/)
