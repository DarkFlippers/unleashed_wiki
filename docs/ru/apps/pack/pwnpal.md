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

- Подключите совместимую плату ESP32 через UART (`TX` 13 / `RX` 14) и 5V (контакт 1).
- Откройте `Apps → GPIO → ESP32 → Pwnpal` для сканирования точек доступа, взаимодействия с узлами pwngrid и записи GPS-вардрайвинга.
- Захват хендшейков/PMKID и деаутентификация скрыты за экраном подтверждения (только для авторизованного использования); `.pcap` и CSV-логи сохраняются в `/ext/apps_data/pwnpal/`.

## Заметки пака

Полноценный Pwnagotchi на Flipper + ESP32 — взаимодействие через pwngrid, захват хендшейков WPA/WPA2 и PMKID, раскрытие скрытых SSID и GPS-вардрайвинг.

## Как установить

Предустановлено в сборке Unleashed e. Чтобы добавить в стандартную сборку или сборку c, скачайте Extra-пак из релизов xMasterX/all-the-plugins и скопируйте приложение на SD-карту.

## Ссылки

- [Репозиторий автора](https://github.com/mrq1911/pwnpal)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pwnpal)
- [← Все приложения паков](/ru/apps/pack/)
