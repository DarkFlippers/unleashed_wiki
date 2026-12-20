---
title: "Pwnpal"
description: "Повноцінний Pwnagotchi на зв’язці Flipper + ESP32: взаємодіє з іншими Pwnagotchi через pwngrid, перехоплює рукостискання WPA/WPA2 і PMKID, розкриває приховані SSID, веде GPS-вардрайвінг і розвиває персонажа. Лише для авторизованого використання; захоплення/деавторизація вимкнені за замовчуванням до підтвердження згоди."
pack: extra
category: "GPIO"
appid: "pwnpal"
lastUpdated: false
original: ["https://github.com/mrq1911/pwnpal", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pwnpal"]
---
# Pwnpal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pwnpal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Повноцінний Pwnagotchi на зв’язці Flipper + ESP32: взаємодіє з іншими Pwnagotchi через pwngrid, перехоплює рукостискання WPA/WPA2 і PMKID, розкриває приховані SSID, веде GPS-вардрайвінг і розвиває персонажа. Лише для авторизованого використання; захоплення/деавторизація вимкнені за замовчуванням до підтвердження згоди.

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `ESP32` |
| **Шлях на SD** | `/ext/apps/GPIO/ESP32/pwnpal.fap` |
| **Автор** | mrq1911 |
| **Версія** | `3.0.1` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

- Підключіть сумісну плату ESP32 через UART (`TX` 13 / `RX` 14) і 5V (пін 1).
- Відкрийте `Apps → GPIO → ESP32 → Pwnpal`, щоб сканувати точки доступу, взаємодіяти з вузлами pwngrid і записувати сесії GPS-вардрайвінгу.
- Захоплення рукостискань/PMKID і деавтентифікація вимкнені за вікном підтвердження згоди (лише для авторизованого використання); логи `.pcap` і CSV зберігаються в `/ext/apps_data/pwnpal/`.

## Примітки пакету

Повноцінний Pwnagotchi на Flipper + ESP32 — взаємодіє з іншими Pwnagotchi через pwngrid, перехоплює рукостискання WPA/WPA2 і PMKID, розкриває приховані SSID та веде GPS-вардрайвінг.

## Як отримати

Попередньо встановлено у збірці Unleashed e. Щоб додати до стандартної збірки або збірки c, завантажте пакет Extra із релізів xMasterX/all-the-plugins і скопіюйте застосунок на SD-карту.

## Посилання

- [Оригінальний репозиторій](https://github.com/mrq1911/pwnpal)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pwnpal)
- [← Усі застосунки пакетів](/ua/apps/pack/)
