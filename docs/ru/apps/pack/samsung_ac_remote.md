---
title: "Samsung (Full)"
description: "ИК-пульт для кондиционеров с протоколом Samsung."
pack: extra
category: "Infrared"
appid: "samsung_ac_remote"
lastUpdated: false
original: ["https://github.com/dappermint/samsung-ac-remote-flipper-app", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/samsung_ac_remote"]
---
# Samsung (Full)

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/samsung_ac_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Инфракрасный порт / ACs</span>
</div>

ИК-пульт для кондиционеров с протоколом Samsung.

![Скриншот Samsung (Full) на Flipper Zero](/pack/screens/samsung_ac_remote.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инфракрасный порт |
| **Подпапка** | `ACs` |
| **Путь на SD** | `/ext/apps/Infrared/ACs/samsung_ac_remote.fap` |
| **Автор** | xMasterX |
| **Версия** | `1.0` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/samsung_ac_remote) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/dappermint/samsung-ac-remote-flipper-app" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Infrared → ACs → Samsung (Full)` и направьте ИК-светодиод Flipper на кондиционер Samsung.
- Используйте крестовину и `OK` для управления `Power` (вкл/выкл), `Mode` (`cool`/`heat`/`dry`/`fan`/`auto`), `Temp +/-` (`16`–`30 °C`, заблокировано в режиме вентилятора), `Fan` (`auto`/`low`/`med`/`high`) и вертикальным `Swing`.
- Каждое нажатие отправляет полный пакет состояния Samsung A/C; состояние автоматически сохраняется в `/ext/apps_data/samsung_ac_remote/state.txt`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/dappermint/samsung-ac-remote-flipper-app)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/samsung_ac_remote)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/samsung_ac_remote)
- [← Все приложения паков](/ru/apps/pack/)
