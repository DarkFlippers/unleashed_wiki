---
title: "Flipper Share IR"
description: "Прямая передача файлов между Flipper Zero по инфракрасному порту."
pack: base
category: "Infrared"
appid: "flipper_share_ir"
lastUpdated: false
original: ["https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_ir"]
---
# Flipper Share IR

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_share_ir.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-пак</span>
  <span class="ul-pack-cat-pill">Инфракрасный порт</span>
</div>

Прямая передача файлов между Flipper Zero по инфракрасному порту.

![Скриншот Flipper Share IR на Flipper Zero](/pack/screens/flipper_share_ir.png)

| | |
|---|---|
| **Пак** | Base-пак |
| **Категория** | Инфракрасный порт |
| **Путь на SD** | `/ext/apps/Infrared/flipper_share_ir.fap` |
| **Автор** | @lomalkin |
| **Версия** | `1.5` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/flipper_share_ir) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- На принимающем Flipper откройте `Apps → Infrared → Flipper Share IR` и выберите `Receive via IR`; на отправляющем выберите `Send via IR`, укажите файл и нажмите `OK`.
- Держите верхние ИК-окошки обоих устройств направленными друг на друга; полудуплексная передача идёт на скорости ~130 Б/с на расстоянии до ~30 м в прямой видимости без ИК-помех.
- Используется возобновляемый протокол с таймингами, не вызывающими срабатывания ТВ и кондиционеров; проверенные по MD5 файлы сохраняются в `/ext/inbox/`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в **стандартной** сборке Unleashed и сборке <span class="ul-build-tag ul-build-e">e</span>. Для отдельной установки скачайте Base-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_ir)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flipper_share_ir)
- [← Все приложения паков](/ru/apps/pack/)
