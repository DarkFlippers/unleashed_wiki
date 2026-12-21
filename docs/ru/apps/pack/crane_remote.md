---
title: "Telecrane Control"
description: "Отправка сформированных кадров на крановые 2FSK-пульты типа Telecrane (848,93 / 850,92 МГц)."
pack: extra
category: "Sub-GHz"
appid: "crane_remote"
lastUpdated: false
original: ["https://github.com/nmatt0/telecrane-contol", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/crane_remote"]
---
# Telecrane Control

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/crane_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Отправка сформированных кадров на крановые 2FSK-пульты типа Telecrane (848,93 / 850,92 МГц).

![Скриншот Telecrane Control на Flipper Zero](/pack/screens/crane_remote.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Sub-GHz |
| **Путь на SD** | `/ext/apps/Sub-GHz/crane_remote.fap` |
| **Автор** | nmatt0 |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/nmatt0/telecrane-contol" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Sub-GHz → Telecrane Control` и выберите `Sniff RC` (сканирует каналы для перехвата серийного номера пульта), `New RC from Serial` или `My RCs`.
- Формат серийника: `C` + hex-цифра канала (`C0`–`CF`) + 6 десятичных цифр для 3 байт ID (например, `C8123456` = ch8); каналы `ch8` (`848.934 MHz`) и `ch9` (`850.918 MHz`) проверены в эфире (шаг `1.9843 MHz`).
- В `My RCs` удерживайте `OK` на команде (`start`, `stop`, `up`, `down`, `north`, `south`, `east`, `west`, `aux 1-4`) для 2FSK-передачи пока кнопка нажата; отпускание отправляет короткий завершающий пакет (кроме `STOP`).
- Сохранённые пульты хранятся в `/ext/apps_data/crane_remote` вместе с логами сессий `debug.log`; поддерживается `5V GPIO` (контакт 1) для внешних RF-модулей.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/nmatt0/telecrane-contol)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/crane_remote)
- [← Все приложения паков](/ru/apps/pack/)
