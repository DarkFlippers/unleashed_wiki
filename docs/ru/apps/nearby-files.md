---
title: Nearby Files
order: 135
original: [https://github.com/xMasterX/all-the-plugins/tree/main/base_pack/nearby_files, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md]
sources: [unleashed-src, unleashed-readme]
---
# Nearby Files

**Nearby Files** (`Apps → GPIO → Nearby Files`) — файловый браузер для Flipper Zero с поддержкой GPS. Он сканирует сохранённые файлы **Sub-GHz**, **NFC**, **125 kHz RFID** и **iButton**, отбирает те, в которых есть GPS-координаты, сортирует их **от ближайших к дальним** относительно вашей текущей позиции и открывает выбранный файл прямо в его родном приложении.

::: tip Unleashed
Nearby Files входит в пак **Base Apps**, который поставляется с обычными и `e`-сборками Unleashed (см. [Приложения в комплекте Unleashed](/ru/apps/catalog)). Приложение работает как с **qUnleashed** по Bluetooth/USB в режиме **RPC**, так и с внешними UART GPS-модулями, и напрямую дополняет [Sub-GHz WarDriving](/ru/subghz/wardriving).
:::

## Как это работает

![Список Nearby Files с сохранёнными файлами, отсортированными по расстоянию](/screens/apps/nearby_files_list.png)

1. При запуске приложение ждёт корректной фиксации GPS (`Waiting for GPS...` с текущим числом спутников), затем сканирует SD-карту (`Calculating distances...`).
2. Каждый поддерживаемый файл с корректными координатами ранжируется по расстоянию по прямой от вашего текущего местоположения и отображается как `[15m] Name`, `[180m] Name`, `[1.3km] Name` или `[23km] Name`.
3. Нажмите <kbd>OK</kbd> на любом пункте, чтобы запустить соответствующее приложение Флиппера сразу с этим файлом. После выхода из него Флиппер автоматически вернёт вас в Nearby Files.
4. Пока вы прокручиваете список, Nearby Files намеренно **не** пересортировывает его в реальном времени, чтобы запись не уехала из-под пальца прямо в момент нажатия <kbd>OK</kbd>. Перейдя на новое место, нажмите <kbd>Back</kbd> и выберите `Refresh List`.

### Поддерживаемые типы файлов

Nearby Files рекурсивно сканирует эти четыре папки (пропуская подпапки `assets/` и скрытые файлы с точкой в начале):

| Папка | Расширение | В чём открывается |
|---|---|---|
| `/ext/subghz/` | `.sub` | Sub-GHz (включая `/ext/subghz/wardriving/` и `/autosaved/`) |
| `/ext/nfc/` | `.nfc` | NFC |
| `/ext/lfrfid/` | `.rfid` | 125 kHz RFID |
| `/ext/ibutton/` | `.ibtn` | iButton |

## Меню и источник GPS

Нажмите <kbd>Back</kbd> в списке файлов (или на экране ожидания GPS), чтобы открыть меню:

![Меню Nearby Files: Refresh List, Add GPS to file, GPS Source](/screens/apps/nearby_files_menu.png)

| Пункт меню | Что делает |
|---|---|
| `Refresh List` | Заново считать текущую фиксацию GPS и пересканировать/пересортировать все файлы с геометками |
| `Add GPS to file` | Записать текущие GPS-координаты в любой существующий файл `.sub`, `.nfc`, `.rfid` или `.ibtn` |
| `GPS Source` | Переключение между `Companion app (RPC)` и `UART module (NMEA)` |
| `GPS Baudrate` | Скорость UART (`4800`–`115200`, по умолчанию `9600`); заблокировано в режиме RPC |
| `About` | Версия приложения и авторы |
| `Exit` | Закрыть Nearby Files |

### Выбор источника GPS

![Выбор GPS Source в Nearby Files с отмеченным Companion app (RPC)](/screens/apps/nearby_files_gps_source.png)

#### Companion app (RPC) — GPS телефона по BLE или USB

Выберите **`Companion app (RPC)`**, чтобы получать GPS-координаты с телефона через приложение-компаньон **[qUnleashed](/ru/mobile/qunleashed-app)** без какого-либо дополнительного оборудования на Флиппере.

::: important Требования к телефону для режима RPC
- Подключите **[qUnleashed](/ru/mobile/qunleashed-app)** к Флипперу по Bluetooth (BLE) или USB.
- Разрешите qUnleashed **доступ к геолокации** на телефоне.
- **Держите qUnleashed запущенным** во время использования Nearby Files (если приложение закрыто или не подключено, Nearby Files покажет `No USB/BLE GPS` / `Connect companion GPS`).
:::

В режиме RPC пункт `GPS Baudrate` заблокирован (`Not used in RPC mode`).

#### UART module (NMEA) — внешний GPS-модуль

Выберите **`UART module (NMEA)`**, если к гребёнке GPIO подключён внешний NMEA GPS-модуль:

| Контакт GPS-модуля | Контакт GPIO Flipper Zero |
|---|---|
| `VCC` | Пин `9` (`3.3V`) |
| `GND` | Пин `11` или `18` (`GND`) |
| `TX` | Пин `14` (`RX`) |
| `RX` | Пин `13` (`TX`) |

Задайте `GPS Baudrate` под ваш модуль (большинство использует `9600`). Если возникают конфликты UART, убедитесь, что в `Settings → Expansion Modules → Listen UART` выбрано `None`.

## Добавление координат в существующие файлы (`Add GPS to file`)

Вы можете добавить GPS-координаты к любому уже сохранённому ключу или пульту — например, к офисному пропуску NFC, брелоку 125 кГц от подъезда, ключу iButton или `.sub`-пульту от гаража:

1. Встаньте рядом с дверью, шлагбаумом или считывателем и дождитесь, пока Nearby Files получит фиксацию GPS.
2. Нажмите <kbd>Back</kbd>, чтобы открыть меню, и выберите **`Add GPS to file`**.
3. Выберите категорию (`SubGHz file`, `NFC file`, `LF RFID file` или `iButton file`) и нужный файл.
4. Nearby Files запишет (или обновит) `Lat:` и `Lon:` с точностью до 6 знаков после запятой прямо внутри файла.

В `.sub`-файлах строки `Lat:` и `Lon:` вставляются непосредственно перед `Protocol:`, а в файлах `.nfc`, `.rfid` и `.ibtn` добавляются в конец файла.

### Формат координат

Nearby Files распознаёт любую из этих пар полей внутри файла Флиппера (нулевые или отсутствующие значения пропускаются):

```text
Lat: 55.755826
Lon: 37.617300
```

Поля `Latitude:` / `Longitude:` (и устаревшее `Latitute:`) также поддерживаются, поэтому файлы, созданные в **[Sub-GHz WarDriving](/ru/subghz/wardriving)** или отредактированные вручную, работают сразу.

## Использование с Sub-GHz WarDriving и картами

- **[Sub-GHz WarDriving](/ru/subghz/wardriving):** захватывайте сигналы с `Autosave: ON` — каждый `.sub`-файл в `/ext/subghz/wardriving/` уже содержит геометку и автоматически появляется в Nearby Files, когда вы возвращаетесь в этот район.
- **Просмотр на карте:** любой файл `.sub`, `.nfc`, `.rfid` или `.ibtn`, размеченный через `Add GPS to file` (или сохранённый в WarDriving), также можно посмотреть на карте на **[map.unleashedflip.com](https://map.unleashedflip.com)** или в **[qUnleashed](/ru/mobile/qunleashed-app)** (`Tools → Saved Locations`).

## Где лежат настройки

| Путь | Содержимое |
|---|---|
| `/ext/apps_data/nearby_files/config.bin` | Сохранённый источник GPS и скорость UART |

## Связанные страницы

- [Sub-GHz WarDriving](/ru/subghz/wardriving) — перехват и автоматическая привязка GPS-координат к сигналам Sub-GHz
- [Приложение-компаньон qUnleashed](/ru/mobile/qunleashed-app) — передаёт GPS через RPC по BLE и показывает `Tools → Saved Locations`
- [Веб-инструменты](/ru/mobile/web-tools) — [map.unleashedflip.com](https://map.unleashedflip.com)
- [Приложения в комплекте Unleashed](/ru/apps/catalog)
