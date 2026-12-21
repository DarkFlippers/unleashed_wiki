---
title: "Radiation Sensor"
description: "Работает с внешним модулем дозиметра RadSens."
pack: extra
category: "GPIO"
appid: "rad_sens"
lastUpdated: false
original: ["https://github.com/sionyx/flipper_radsens", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_radsens"]
---
# Radiation Sensor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/rad_sens.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Работает с внешним модулем дозиметра RadSens.

![Скриншот Radiation Sensor на Flipper Zero](/pack/screens/rad_sens.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `Sensors` |
| **Путь на SD** | `/ext/apps/GPIO/Sensors/rad_sens.fap` |
| **Автор** | @sionyx |
| **Версия** | `1.0` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/radsens) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/sionyx/flipper_radsens" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите дозиметр RadSens на трубке Гейгера к контактам I2C Flipper (`C0` SCL / `C1` SDA) и откройте `Apps → GPIO → Sensors → Radiation Sensor`.
- Нажмите `Up` для переключения виброимпульса на каждую частицу, `Right` для перехода в режим графика и `Left` для возврата в режим измерений.
- RadSens продолжает подсчёт частиц, пока подано питание, а приложение сохраняет накопленный счёт между запусками.

## Заметки пака

Работает с модулем RadSens.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/sionyx/flipper_radsens)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_radsens)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/radsens)
- [← Все приложения паков](/ru/apps/pack/)
