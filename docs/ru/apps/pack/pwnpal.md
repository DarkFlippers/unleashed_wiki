---
title: "Pwnpal"
description: "Полноценный Pwnagotchi на связке Flipper + ESP32: дружит с другими Pwnagotchi через pwngrid, перехватывает хендшейки WPA/WPA2 и PMKID, раскрывает скрытые SSID, ведёт GPS-вардрайвинг и развивает своего персонажа. Только для законного использования; захват и деаутентификация по умолчанию отключены за экраном подтверждения."
pack: extra
category: "GPIO"
appid: "pwnpal"
lastUpdated: false
original: ["https://github.com/mrq1911/pwnpal", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pwnpal"]
---
# Pwnpal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pwnpal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Полноценный Pwnagotchi на связке Flipper + ESP32: дружит с другими Pwnagotchi через pwngrid, перехватывает хендшейки WPA/WPA2 и PMKID, раскрывает скрытые SSID, ведёт GPS-вардрайвинг и развивает своего персонажа. Только для законного использования; захват и деаутентификация по умолчанию отключены за экраном подтверждения.

![Скриншот Pwnpal на Flipper Zero](/pack/screens/pwnpal.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | GPIO |
| **Подпапка** | `ESP32` |
| **Путь на SD** | `/ext/apps/GPIO/ESP32/pwnpal.fap` |
| **Автор** | mrq1911 |
| **Версия** | `3.0.1` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/mrq1911/pwnpal" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Подключите Wi-Fi плату ESP32 с форком Marauder для pwnpal (например, Feberis Pro или совместимую ESP32/S2/S3) по UART (`TX` 13 / `RX` 14) и `5V` (контакт 1).
- Откройте `Apps → GPIO → ESP32 → Pwnpal` для обмена и перехвата пиров pwngrid, просмотра точек доступа с уровнем сигнала и QR-картами, а также режимов `Wardrive` (только PMKID), `Roam`, `Siege` и `Auto`.
- Опциональные ассоциация (PMKID), таргетированный деаут (хендшейки) и раскрытие скрытых ESSID защищены экраном подтверждения (только для авторизованного использования); при необходимости включите режим энергосбережения.
- Захваты сохраняются в `/ext/apps_data/pwnpal/` как файлы `.pcap` по BSSID (готовы для hashcat `-m 22000`) и GPS-логи `wardrive.csv` в формате WiGLE.

## Заметки пака

Полноценный Pwnagotchi на Flipper + ESP32 — взаимодействие через pwngrid, захват хендшейков WPA/WPA2 и PMKID, раскрытие скрытых SSID и GPS-вардрайвинг.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/mrq1911/pwnpal)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pwnpal)
- [← Все приложения паков](/ru/apps/pack/)
