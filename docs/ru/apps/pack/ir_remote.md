---
title: "IR Remote"
description: "Привязка любых кнопок ИК-пульта к кнопкам крестовины Flipper — альтернативный способ использовать Flipper как ИК-пульт."
pack: extra
category: "Infrared"
appid: "ir_remote"
lastUpdated: false
original: ["https://github.com/Hong5489/ir_remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_remote"]
---
# IR Remote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ir_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Инфракрасный порт</span>
</div>

Привязка любых кнопок ИК-пульта к кнопкам крестовины Flipper — альтернативный способ использовать Flipper как ИК-пульт.

![Скриншот IR Remote на Flipper Zero](/pack/screens/ir_remote.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инфракрасный порт |
| **Путь на SD** | `/ext/apps/Infrared/ir_remote.fap` |
| **Автор** | @Hong5489 & @friebel & @d4ve10 |
| **Версия** | `1.0` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/Hong5489/ir_remote" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Поместите файлы `.txt` с привязками в `/ext/infrared/remote` (или `/ext/ir_remote`): `REMOTE: /ext/infrared/<file>.ir` и имена сигналов для коротких (`UP`/`DOWN`/`LEFT`/`RIGHT`/`OK`/`BACK`) и длинных (`UPHOLD`..`OKHOLD`) нажатий.
- Добавьте `REPEATSIGNAL: false` для отключения повтора при удержании, разделяйте до 11 пультов в одном файле пустыми строками и при желании выберите внутренний или внешний ИК (поддерживается `5V`, контакт 1).
- Откройте `Apps → Infrared → IR Remote`, выберите конфиг `.txt`, нажимайте или удерживайте кнопки для передачи и удерживайте `Back` для выхода.

## Заметки пака

Улучшения от friebel — удержание кнопки (Hold) и поддержка RAW от d4ve10.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Hong5489/ir_remote)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_remote)
- [← Все приложения паков](/ru/apps/pack/)
