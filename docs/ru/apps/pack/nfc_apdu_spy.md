---
title: "NFC Apdu Spy"
description: "Эмулирует пропуск ISO14443-4A и записывает все APDU-команды от телефона."
pack: extra
category: "NFC"
appid: "nfc_apdu_spy"
lastUpdated: false
original: ["https://github.com/Menrix/NFC_Apdu_Spy", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_apdu_spy"]
---
# NFC Apdu Spy

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_apdu_spy.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Эмулирует пропуск ISO14443-4A и записывает все APDU-команды от телефона.

![Скриншот NFC Apdu Spy на Flipper Zero](/pack/screens/nfc_apdu_spy.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | NFC |
| **Путь на SD** | `/ext/apps/NFC/nfc_apdu_spy.fap` |
| **Автор** | Menrix (Don_Key_Moustache) |
| **Версия** | `1.0.2` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/Menrix/NFC_Apdu_Spy" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → NFC → NFC Apdu Spy`, выберите профиль `.txt` в `/ext/apps_data/nfc_apdu_spy/profiles` (или `Scan` реальной метки для создания профиля) и начните перехват.
- Поднесите телефон или считыватель к Flipper для эмуляции метки ISO14443-4A / ISO-DEP и просмотра двустороннего обмена APDU в реальном времени; при выходе логи `.txt` с датой сохраняются в `/ext/apps_data/nfc_apdu_spy`.
- Управление: `Left`/`Right` или длинное `OK` переключает 1-битный/серый режим, `Back` останавливает перехват (с запросом сохранения), длинное `OK` в списке переименовывает или удаляет профиль.
- Редактируйте `.txt`-профили с полями `# Name`, `UID`, `ATQA`, `SAK`, `ATS` и правилами `<APDU> <reply>` (`*` задаёт ответ по умолчанию).

## Заметки пака

Эмулирует метку ISO14443-4A / ISO-DEP с редактируемыми профилями и записывает все APDU-запросы и ответы в реальном времени и в `apps_data/nfc_apdu_spy`.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Menrix/NFC_Apdu_Spy)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_apdu_spy)
- [← Все приложения паков](/ru/apps/pack/)
