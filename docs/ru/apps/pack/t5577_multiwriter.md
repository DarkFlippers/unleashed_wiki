---
title: "T5577 MultiWriter"
description: "Запись до трёх ключей EM4100 на одну метку T5577, обратное чтение и блокировка метки."
pack: extra
category: "RFID"
appid: "t5577_multiwriter"
lastUpdated: false
original: ["https://github.com/Leptopt1los/t5577_multiwriter", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/t5577_multiwriter"]
---
# T5577 MultiWriter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/t5577_multiwriter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Запись до трёх ключей EM4100 на одну метку T5577, обратное чтение и блокировка метки.

![Скриншот T5577 MultiWriter на Flipper Zero](/pack/screens/t5577_multiwriter.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | RFID |
| **Путь на SD** | `/ext/apps/RFID/t5577_multiwriter.fap` |
| **Автор** | @Leptopt1los & (improved by @mishamyte) |
| **Версия** | `0.3` |
| **Официальный каталог** | [Опубликовано UFW](https://lab.flipper.net/apps/t5577_multiwriter) |

## Как пользоваться

- Откройте `Apps → RFID → T5577 MultiWriter` и используйте `Write first key`, `Write second key` и `Write third key`, чтобы записать до трёх ключей EM4100 `.rfid` на одну метку T5577.
- Запустите `Check tag` для проверки записанных блоков и `Test tag` для подсчёта 50 кадров и подтверждения передачи всех записанных ключей.
- Управляйте защитой паролем через `Password`, `Lock tag` и `Unlock tag` (учтите: считыватели, требующие несколько одинаковых кадров подряд, отклонят мультиключ).

## Заметки пака

Проверка записи, тестирование метки и считывателя, установка пароля от mishamyte.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Leptopt1los/t5577_multiwriter)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/t5577_multiwriter)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/t5577_multiwriter)
- [← Все приложения паков](/ru/apps/pack/)
