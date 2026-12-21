---
title: "Theme Manager"
description: "Управление темами анимаций дельфина с SD-карты."
pack: extra
category: "Tools"
appid: "theme_manager"
lastUpdated: false
original: ["https://github.com/Hoasker/flipper-theme-manager", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-theme-manager"]
---
# Theme Manager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/theme_manager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Инструменты</span>
</div>

Управление темами анимаций дельфина с SD-карты.

![Скриншот Theme Manager на Flipper Zero](/pack/screens/theme_manager.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инструменты |
| **Путь на SD** | `/ext/apps/Tools/theme_manager.fap` |
| **Автор** | Hoasker |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/theme_manager) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/Hoasker/flipper-theme-manager" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Поместите папки тем в `/ext/animation_packs/` (Пакет `[P]` с `manifest.txt`, Пакет анимаций `[A]` с `Anims/` или Одиночная `[S]` с `meta.txt` + `frame_*.bm`).
- Откройте `Apps → Tools → Theme Manager` для просмотра анимированного превью, размера и валидации (некорректные пакеты помечаются `[!P]` и не применяются).
- Нажмите `Up` на экране информации о теме, чтобы добавить в избранное (`*`), удалить ненужные пакеты или применить тему в `/ext/dolphin/`.
- При применении автоматически создаётся резервная копия `/ext/dolphin/` и запускается 5-секундный отсчёт перезагрузки (нажмите `Later` для отмены); используйте `Restore Previous` для отката.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Hoasker/flipper-theme-manager)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-theme-manager)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/theme_manager)
- [← Все приложения паков](/ru/apps/pack/)
