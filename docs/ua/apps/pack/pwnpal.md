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

![Скриншот Pwnpal на Flipper Zero](/pack/screens/pwnpal.png)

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

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/mrq1911/pwnpal" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть Wi-Fi-плату ESP32 із прошивкою форку pwnpal Marauder (наприклад, Feberis Pro або сумісні ESP32/S2/S3) через UART (`TX` 13 / `RX` 14) і `5V` (пін 1).
- Відкрийте `Apps → GPIO → ESP32 → Pwnpal`, щоб транслювати/перехоплювати вузли pwngrid, переглядати точки доступу зі шкалами сигналу та QR-кодами карти й вибирати режими `Wardrive` (лише PMKID), `Roam`, `Siege` або `Auto`.
- Опціональна асоціація (PMKID), таргетований deauth (хендшейки) і розкриття прихованих ESSID захищені підтвердженням згоди (лише для авторизованого використання); за потреби ввімкніть режим енергозбереження.
- Захоплення зберігаються в `/ext/apps_data/pwnpal/` як окремі `.pcap`-файли для кожного BSSID (готові для hashcat `-m 22000`) і GPS-логи `wardrive.csv`, сумісні з WiGLE.

## Примітки пакету

Повноцінний Pwnagotchi на Flipper + ESP32 — взаємодіє з іншими Pwnagotchi через pwngrid, перехоплює рукостискання WPA/WPA2 і PMKID, розкриває приховані SSID та веде GPS-вардрайвінг.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/mrq1911/pwnpal)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pwnpal)
- [← Усі застосунки пакетів](/ua/apps/pack/)
