---
title: "CAN Commander"
description: "Инструмент диагностики и анализа CAN-шины для внешних модулей MCP2515/CAN: перехват кадров, отправка сообщений и просмотр трафика шины."
pack: extra
category: "GPIO"
appid: "can_commander"
lastUpdated: false
original: ["https://github.com/MatthewKuKanich/CAN_Commander", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander"]
---
# CAN Commander

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/can_commander.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Инструмент диагностики и анализа CAN-шины для внешних модулей MCP2515/CAN: перехват кадров, отправка сообщений и просмотр трафика шины.

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Путь на SD** | `/ext/apps/GPIO/can_commander.fap` |
| **Автор** | MatthewKuKanich |
| **Версия** | `2.3` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/MatthewKuKanich/CAN_Commander" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите плату ESP32 CAN Commander (двухшинную Rabbit Labs или DIY ESP32-S3 + `SN65HVD230` для `CAN0` и опционально `MCP2517FD`/`MCP2518FD`/`MCP2515` для `CAN1`) по UART (`TX` 13 / `RX` 14) и `5V` (контакт 1).
- Откройте `Apps → GPIO → CAN Commander`, чтобы настраивать шины `CAN0`/`CAN1` и фильтры, смотреть живые панели приборов, отправлять OBD-II запросы или воспроизводить/инжектировать CAN-кадры (одновременно активен один инструмент).
- Храните настройки `.cfg`, профили декодирования DBC (`.dbcprof`) и профили Smart Injection (`.injprof`) в `/ext/apps_data/can_commander/`.
- Прошивка ESP32 также предоставляет те же инструменты через USB-последовательный порт или опциональный Wi-Fi TCP CLI (выключен по умолчанию).

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/MatthewKuKanich/CAN_Commander)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander)
- [← Все приложения паков](/ru/apps/pack/)
