---
title: "AC Detector"
description: "Определяет, какой ИК-протокол использует пульт кондиционера."
pack: extra
category: "Infrared"
appid: "ac_detector"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper_ac", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ac_detector"]
---
# AC Detector

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ac_detector.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Инфракрасный порт / ACs</span>
</div>

Определяет, какой ИК-протокол использует пульт кондиционера.

![Скриншот AC Detector на Flipper Zero](/pack/screens/ac_detector.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инфракрасный порт |
| **Подпапка** | `ACs` |
| **Путь на SD** | `/ext/apps/Infrared/ACs/ac_detector.fap` |
| **Автор** | xMasterX |
| **Версия** | `1.1` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/xMasterX/flipper_ac" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Infrared → ACs → AC Detector`, чтобы определить, какое приложение пульта подходит к вашему кондиционеру.
- Направьте оригинальный пульт кондиционера на ИК-окошко Flipper и нажмите `Power`, чтобы перехватить и декодировать кадр.
- Детектор определит реальный ИК-протокол, популярные бренды, использующие его, и подходящий пульт в разделе `Apps → Infrared → ACs`.
- Всегда проверяйте детектором вместо выбора по логотипу — OEM-модели разных марок часто используют один протокол (например, Mitsubishi Electric и Heavy Industries, или пульты Sharp/Gree на протоколе Kelvinator).

## Заметки пака

Определяет протокол пульта кондиционера.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/xMasterX/flipper_ac)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ac_detector)
- [← Все приложения паков](/ru/apps/pack/)
