---
title: "AmiTool"
description: "Набор инструментов NTAG215 для Flipper Zero для работы с метками игровых консолей."
pack: extra
category: "NFC"
appid: "ami_tool"
lastUpdated: false
original: ["https://github.com/Firefox2100/ami-tool", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ami_tool"]
---
# AmiTool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ami_tool.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">NFC / Gaming</span>
</div>

Набор инструментов NTAG215 для Flipper Zero для работы с метками игровых консолей.

![Скриншот AmiTool на Flipper Zero](/pack/screens/ami_tool.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | NFC |
| **Подпапка** | `Gaming` |
| **Путь на SD** | `/ext/apps/NFC/Gaming/ami_tool.fap` |
| **Автор** | Firefox2100 |
| **Версия** | `0.3.0` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/Firefox2100/ami-tool" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → NFC → Gaming → AmiTool` и выберите `Read`, `Generate` (`Select by Name` или `Select by Games`) или `Blank Tag Emulation`.
- Поместите собственный файл `key_retail.bin` в `/ext/apps_data/ami_tool`, чтобы включить генерацию персонажей и рандомизацию `Change UID` (в комплект не входит).
- Для загруженной метки доступны `Emulate`, `Write to Tag` (на пустую `NTAG215`), `Change UID`, `Usage Info` или `Save to Storage` в формате `.nfc`; сгенерированные метки создаются чистыми, без данных владельца и игры.
- При эмуляции или записи прижимайте заднюю сторону Flipper к считывателю консоли или физической метке и заранее делайте резервные копии важных меток.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Firefox2100/ami-tool)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ami_tool)
- [← Все приложения паков](/ru/apps/pack/)
