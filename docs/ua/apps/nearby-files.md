---
title: Nearby Files
order: 135
original: [https://github.com/xMasterX/all-the-plugins/tree/main/base_pack/nearby_files, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md]
sources: [unleashed-src, unleashed-readme]
---
# Nearby Files

**Nearby Files** (`Apps → GPIO → Nearby Files`) — це файловий браузер для Flipper Zero з підтримкою GPS. Він сканує
ваші збережені файли **Sub-GHz**, **NFC**, **125 kHz RFID** та **iButton**, відбирає ті, що мають GPS-координати,
сортує їх **від найближчих до найдальших** відносно того місця, де ви стоїте, і відкриває вибраний файл одразу в його
рідному застосунку.

::: tip Unleashed
Nearby Files входить до набору **Base Apps**, який постачається у звичайній та `e`-збірках Unleashed (див.
[Застосунки у складі Unleashed](/ua/apps/catalog)). Він працює як із **qUnleashed** через Bluetooth/USB у режимі **RPC**,
так і з зовнішніми UART GPS-модулями, і напряму доповнює [Sub-GHz WarDriving](/ua/subghz/wardriving).
:::

## Як це працює

![Список Nearby Files зі збереженими файлами, відсортованими за відстанню](/screens/apps/nearby_files_list.png)

1. Після запуску застосунок чекає на дійсну фіксацію GPS (`Waiting for GPS...` із поточною кількістю супутників), а
   потім сканує SD-картку (`Calculating distances...`).
2. Кожен підтримуваний файл із дійсними координатами ранжується за відстанню по прямій від вашого поточного
   розташування і відображається як `[15m] Назва`, `[180m] Назва`, `[1.3km] Назва` або `[23km] Назва`.
3. Натисніть <kbd>OK</kbd> на будь-якому пункті, щоб запустити відповідний застосунок Flipper одразу з цим файлом. Коли
   ви вийдете з того застосунку, Flipper автоматично поверне вас у Nearby Files.
4. Поки ви гортаєте список, Nearby Files навмисно **не** пересортовує його наживо, щоб рядок не перестрибнув під
   пальцем саме в мить натискання <kbd>OK</kbd>. Перейшовши на нове місце, натисніть <kbd>Back</kbd> і виберіть
   `Refresh List`.

### Підтримувані типи файлів

Nearby Files рекурсивно сканує ці чотири папки (пропускаючи підпапки `assets/` і приховані файли з крапкою на початку):

| Папка | Розширення | У чому відкривається |
|---|---|---|
| `/ext/subghz/` | `.sub` | Sub-GHz (включає `/ext/subghz/wardriving/` і `/autosaved/`) |
| `/ext/nfc/` | `.nfc` | NFC |
| `/ext/lfrfid/` | `.rfid` | 125 kHz RFID |
| `/ext/ibutton/` | `.ibtn` | iButton |

## Меню та джерело GPS

Натисніть <kbd>Back</kbd> зі списку файлів (або з екрана очікування GPS), щоб відкрити меню:

![Меню Nearby Files: Refresh List, Add GPS to file, GPS Source](/screens/apps/nearby_files_menu.png)

| Пункт меню | Що робить |
|---|---|
| `Refresh List` | Повторно зчитати поточну фіксацію GPS та пересканувати й відсортувати всі файли з геотегами |
| `Add GPS to file` | Записати ваші поточні GPS-координати в будь-який наявний файл `.sub`, `.nfc`, `.rfid` або `.ibtn` |
| `GPS Source` | Перемикання між `Companion app (RPC)` і `UART module (NMEA)` |
| `GPS Baudrate` | Задає швидкість UART (`4800`–`115200`, типово `9600`); заблоковано в режимі RPC |
| `About` | Версія застосунку та автори |
| `Exit` | Закрити Nearby Files |

### Вибір джерела GPS

![Вибір GPS Source у Nearby Files із вибраним Companion app (RPC)](/screens/apps/nearby_files_gps_source.png)

#### Companion app (RPC) — GPS смартфона через BLE або USB

Виберіть **`Companion app (RPC)`**, щоб отримувати GPS-координати зі смартфона через супутній застосунок
**[qUnleashed](/ua/mobile/qunleashed-app)** без жодного додаткового обладнання на Flipper.

::: important Вимоги до смартфона для режиму RPC
- Підключіть **[qUnleashed](/ua/mobile/qunleashed-app)** до свого Flipper через Bluetooth (BLE) або USB.
- Надайте qUnleashed **доступ до геолокації** на смартфоні.
- **Тримайте qUnleashed запущеним**, поки користуєтеся Nearby Files (якщо застосунок закритий або не підключений, Nearby
  Files покаже `No USB/BLE GPS` / `Connect companion GPS`).
:::

У режимі RPC пункт `GPS Baudrate` заблоковано (`Not used in RPC mode`).

#### UART module (NMEA) — зовнішній GPS-модуль

Виберіть **`UART module (NMEA)`**, якщо до гребінки GPIO підключено зовнішній NMEA GPS-модуль:

| Пін GPS-модуля | Пін GPIO Flipper Zero |
|---|---|
| `VCC` | Пін `9` (`3.3V`) |
| `GND` | Пін `11` або `18` (`GND`) |
| `TX` | Пін `14` (`RX`) |
| `RX` | Пін `13` (`TX`) |

Виставте `GPS Baudrate` відповідно до вашого модуля (більшість модулів використовують `9600`). Якщо виникають конфлікти
UART, переконайтеся, що в `Settings → Expansion Modules → Listen UART` вибрано `None`.

## Додавання геоміток до наявних файлів (`Add GPS to file`)

Ви можете додати GPS-координати до будь-якого ключа або пульта, які вже збережені у вас — наприклад, до офісної
NFC-картки, брелока 125 kHz від під'їзду, ключа iButton або пульта `.sub` від гаража:

1. Підійдіть до дверей, шлагбаума чи зчитувача та зачекайте, доки Nearby Files отримає фіксацію GPS.
2. Натисніть <kbd>Back</kbd>, щоб відкрити меню, і виберіть **`Add GPS to file`**.
3. Виберіть категорію (`SubGHz file`, `NFC file`, `LF RFID file` або `iButton file`) та потрібний файл.
4. Nearby Files запише (або оновить) `Lat:` і `Lon:` із 6 знаками після коми безпосередньо всередині файлу.

У файлах `.sub` рядки `Lat:` і `Lon:` вставляються прямо перед `Protocol:`; у файлах `.nfc`, `.rfid` та `.ibtn` вони
додаються в кінець файлу.

### Формат координат

Nearby Files розпізнає будь-яку з таких пар полів усередині файлу Flipper (нульові або відсутні значення пропускаються):

```text
Lat: 55.755826
Lon: 37.617300
```

`Latitude:` / `Longitude:` (і застаріле `Latitute:`) також приймаються, тому файли, створені у
**[Sub-GHz WarDriving](/ua/subghz/wardriving)** або відредаговані вручну, працюють одразу.

## Використання із Sub-GHz WarDriving та картографічними інструментами

- **[Sub-GHz WarDriving](/ua/subghz/wardriving):** захоплюйте сигнали з `Autosave: ON` — кожен файл `.sub` у
  `/ext/subghz/wardriving/` уже має геотег і автоматично з'являється в Nearby Files щоразу, коли ви повертаєтеся в ту
  місцевість.
- **Переглядачі карт:** будь-який файл `.sub`, `.nfc`, `.rfid` або `.ibtn`, позначений за допомогою `Add GPS to file`
  (або збережений у WarDriving), також можна переглянути на карті на **[map.unleashedflip.com](https://map.unleashedflip.com)**
  або в **[qUnleashed](/ua/mobile/qunleashed-app)** (`Tools → Saved Locations`).

## Де зберігаються налаштування

| Шлях | Вміст |
|---|---|
| `/ext/apps_data/nearby_files/config.bin` | Збережене джерело GPS і швидкість UART |

## Пов'язані сторінки

- [Sub-GHz WarDriving](/ua/subghz/wardriving) — захоплення й автоматичне геотегування сигналів Sub-GHz
- [Супутній застосунок qUnleashed](/ua/mobile/qunleashed-app) — RPC GPS через BLE і `Tools → Saved Locations`
- [Вебінструменти](/ua/mobile/web-tools) — [map.unleashedflip.com](https://map.unleashedflip.com)
- [Застосунки у складі Unleashed](/ua/apps/catalog)
