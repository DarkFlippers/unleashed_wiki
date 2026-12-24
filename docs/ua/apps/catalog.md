---
title: Варіанти збірки та вбудовані застосунки
order: 10
original: [https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/CHANGELOG.md, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/main, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/system]
sources: [unleashed-readme, unleashed-src]
---
# Варіанти збірки та вбудовані застосунки

Будь-яке встановлення Unleashed складається з **трьох шарів** застосунків:

1. **Системні (вбудовані) застосунки** — частина самої прошивки, встановлюються у **кожній** збірці.
2. **Пакет Base (82 застосунки)** — добірка інструментів, датчиків та ігор спільноти, попередньо встановлена у **стандартній** збірці та збірці <span class="ul-build-tag ul-build-e">e</span>.
3. **Пакет Extra (314 застосунків)** — повна колекція спільноти, попередньо встановлена лише у збірці <span class="ul-build-tag ul-build-e">e</span>.

## Варіанти збірки {#build-variants}

Файли релізів називаються `flipper-z-f7-update-(version)(e / c).tgz`. Літера в кінці визначає, які пакети попередньо встановлено:

| Збірка | Суфікс | Системні | Пакет Base (82) | Пакет Extra (314) | Кому підходить |
|---|:---:|:---:|:---:|:---:|---|
| **Стандартна** | *(немає)* | Так | Так | Ні | Щоденний варіант із базовими застосунками |
| <span class="ul-build-tag ul-build-e">e</span> **Extra** | `e` | Так | Так | Так | Усе попередньо встановлено (396 застосунків) |
| <span class="ul-build-tag ul-build-c">c</span> **Clean** | `c` | Так | Ні | Ні | Мінімальне встановлення для власного набору `.fap` |

Найзручніше встановити або змінити варіант через [Web Installer](/ua/mobile/web-tools) (див. [Встановлення Unleashed](/ua/start/install)).

::: tip Вбудовані застосунки захищені
Системні застосунки **не входять** до пакетів Base та Extra. Оновлення Unleashed записує їх на SD-карту окремо, тому встановлення пакета ніколи не перезапише вбудований застосунок.
:::

## Пакети Base та Extra {#base-and-extra-packs}

Обидва пакети підтримуються в [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/tree/dev) і доступні прямо тут у вікі зі скриншотами, схемами підключення та інструкціями:

- **[Каталог усіх 396 застосунків із пакетів](/ua/apps/pack/)** — фільтр за пакетом, категорією та пошуком
- **[Пакет Base (82 застосунки)](/ua/apps/pack/?pack=base)** — у **стандартній** збірці та збірці <span class="ul-build-tag ul-build-e">e</span>
- **[Пакет Extra (314 застосунків)](/ua/apps/pack/?pack=extra)** — у збірці <span class="ul-build-tag ul-build-e">e</span>

### Ручне встановлення або оновлення пакета

Щоб додати пакет до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span> (чи оновити застосунки між релізами прошивки):

1. Завантажте `.zip`-архів Base або Extra зі [сторінки релізів xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest).
2. Розпакуйте та скопіюйте теки категорій у `/ext/apps/` на microSD-карті.
3. Переконайтеся, що версія API пакета збігається з версією прошивки (`Current API:` на початку changelog).

## Вбудовані системні застосунки (у кожній збірці)

### Головне меню

Sub-GHz, Archive, Settings і базові сервіси вбудовані безпосередньо в прошивку. У головному меню також доступні:

| Застосунок | Що робить | Походження / автори |
|---|---|---|
| GPIO | керування пінами GPIO, міст USB-UART, інструменти 1-Wire/iButton | OFW |
| iButton | читання, збереження та емуляція ключів Dallas / Cyfral / Metakom | OFW |
| Infrared | запис, збереження та надсилання ІЧ-сигналів, універсальні пульти | OFW |
| NFC | читання, збереження, емуляція та розбір NFC-карток | OFW |
| 125 kHz RFID | читання, збереження, емуляція та запис LF RFID-міток | OFW |
| Bad USB | DuckyScript через USB і BadKB через Bluetooth | OFW + BadKB (Willy-JL, ClaraCrazy, XFW) |
| U2F | токен безпеки FIDO U2F через USB ([U2F](/ua/apps/u2f)) | OFW |
| Clock | настільний годинник із яскравістю екрана, будильником і таймером ([Clock](/ua/apps/clock)) | @nymda, @Willy-JL, @mishamyte, @xMasterX |
| Sub-GHz Remote | прив'язка до 5 збережених `.sub`-файлів до кнопок ([Sub-GHz Remote](/ua/subghz/remote)) | @gid9798, @xMasterX |

### Усередині `Main Menu → Apps`

| Застосунок | Тека | Що робить | Походження / автори |
|---|---|---|---|
| MFKey | NFC | підбір ключів MIFARE Classic із nonce від Detect Reader ([MFKey](/ua/nfc/mfkey-app)) | @noproto |
| T5577 | RFID | читання, редагування, запис, очищення та перехоплення паролів T5577 ([T5577](/ua/rfid/t5577-app)) | @mishamyte |
| Nice O-Code | Sub-GHz | відновлення інсталяційного коду пультів Nice O-Code ([Nice O-Code](/ua/subghz/nice-o-code)) | @xMasterX |
| Security+ PIN | Sub-GHz | пошук PIN-коду клавіатури в сигналі Security+ 2.0 ([Security+ PIN](/ua/subghz/secplus-pin)) | @xMasterX |
| Seed Capturer | Sub-GHz | збір пар Fix + Hop для офлайн-відновлення Seed ([Seed Capturer](/ua/subghz/seed-capturer)) | @xMasterX |
| Remote Analyzer | Sub-GHz | декодування пультів на вбудованому CC1101 з аналізатором частот ([Remote Analyzer](/ua/subghz/remote-analyzer)) | @xMasterX |
| Sub-GHz RAW Edit | Sub-GHz | обрізання, об'єднання та декодування RAW-записів `.sub` ([RAW-редактор](/ua/subghz/raw-editor)) | Lechnio |
| SIM800 | GPIO | керування GSM-модулем SIM800C/SIM800L: дзвінки, SMS, USSD, AT ([SIM800](/ua/gpio/sim800)) | @xMasterX |
| FindMy Flipper | Bluetooth | BLE-маячок для Apple Find My / Google Find My Device ([FindMy Flipper](/ua/apps/find-my-flipper)) | @MatthewKuKanich |
| USB Keyboard & Mouse | USB | HID-пульт клавіатури та миші через USB ([HID-пульт](/ua/apps/hid-remote)) | OFW |
| Bluetooth Remote | Bluetooth | HID-пульт клавіатури та миші через Bluetooth ([HID-пульт](/ua/apps/hid-remote)) | OFW |
| Snake Game | Games | класична Змійка ([Snake](/ua/apps/snake)) | OFW |

Також у прошивці є **стилі головного меню** (`Settings → Main Menu → Style`, див. [Стилі головного меню](/ua/apps/menu-styles)) і **JavaScript-раннер** для скриптів `.js` (див. [JavaScript](/ua/dev/js-about)).

## Офіційний каталог застосунків Flipper

Unleashed зберігає сумісність з офіційним API, тож застосунки можна також встановлювати напряму з [Flipper Lab](https://lab.flipper.net/apps) або вкладки **Apps** у [мобільному застосунку Flipper](/ua/mobile/mobile-app). Детальніше див. [Застосунки на SD-карті](/ua/apps/sd-card-apps).

## Пов'язані сторінки

- [Каталог пакетів застосунків (396 застосунків)](/ua/apps/pack/)
- [Застосунки на SD-карті (.fap)](/ua/apps/sd-card-apps)
- [Усунення несправностей застосунків](/ua/apps/troubleshoot)
- [Встановлення Unleashed](/ua/start/install)
