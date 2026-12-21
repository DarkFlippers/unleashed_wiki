---
title: "VK Thermo"
description: "Чтение температуры с импланта VivoKey Thermo или Temptress по NFC. Поддержка датчиков TMP112/117/119, отслеживание нескольких устройств, история и графики."
pack: extra
category: "NFC"
appid: "vk_thermo"
lastUpdated: false
original: ["https://github.com/VivoKey/vkthermo-flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vk_thermo"]
---
# VK Thermo

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/vk_thermo.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Чтение температуры с импланта VivoKey Thermo или Temptress по NFC. Поддержка датчиков TMP112/117/119, отслеживание нескольких устройств, история и графики.

![Скриншот VK Thermo на Flipper Zero](/pack/screens/vk_thermo.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | NFC |
| **Путь на SD** | `/ext/apps/NFC/vk_thermo.fap` |
| **Автор** | VivoKey Technologies |
| **Версия** | `1.1` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/VivoKey/vkthermo-flipper" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → NFC → VK Thermo` (непрерывное сканирование запускается сразу) и держите NFC-антенну над имплантом VivoKey Thermo или Temptress ISO15693.
- На экране сканирования: `Left` открывает график, `OK` — журнал, `Right` — настройки (`Temp Unit:`, `EH Timeout:`, `Vibro/Haptic:`, `Sound:`, `LED FX:`), `Back` — выход.
- В журнале и графике: `Left`/`Right` переключает отслеживаемые UID; удерживайте `OK` в журнале для очистки истории или нажмите `OK` на графике для режима сравнения.
- Показания автоматически экспортируются по каждому UID в `/ext/apps_data/vk_thermo/<UID>.csv` (`timestamp,device_type,celsius,fahrenheit,celsius2,fahrenheit2`).

## Заметки пака

Чтение температуры с имплантов VivoKey Thermo через ISO15693 NFC.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/VivoKey/vkthermo-flipper)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vk_thermo)
- [← Все приложения паков](/ru/apps/pack/)
