---
title: Варианты сборки и встроенные приложения
order: 10
original: [https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/CHANGELOG.md, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/main, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/system]
sources: [unleashed-readme, unleashed-src]
---
# Варианты сборки и встроенные приложения

Любая установка Unleashed состоит из **трёх слоёв** приложений:

1. **Системные (встроенные) приложения** — часть самой прошивки, ставятся в **каждой** сборке.
2. **Пак Base (81 приложение)** — отобранные инструменты, датчики и игры сообщества, предустановлены в **стандартной** сборке и сборке <span class="ul-build-tag ul-build-e">e</span>.
3. **Пак Extra (314 приложений)** — полная коллекция сообщества, предустановлена только в сборке <span class="ul-build-tag ul-build-e">e</span>.

## Варианты сборки {#build-variants}

Файлы релизов называются `flipper-z-f7-update-(version)(e / c).tgz`. Буква в конце определяет, какие паки предустановлены:

| Сборка | Суффикс | Системные | Пак Base (81) | Пак Extra (314) | Кому подходит |
|---|:---:|:---:|:---:|:---:|---|
| **Стандартная** | *(нет)* | Да | Да | Нет | Повседневный вариант с основными приложениями |
| <span class="ul-build-tag ul-build-e">e</span> **Extra** | `e` | Да | Да | Да | Всё предустановлено (все 395 приложений из паков) |
| <span class="ul-build-tag ul-build-c">c</span> **Clean** | `c` | Да | Нет | Нет | Минимальная установка, если собираете свой набор `.fap` |

Проще всего установить или сменить вариант через [Web Installer](/ru/mobile/web-tools) (см. [Установка Unleashed](/ru/start/install)).

::: tip Встроенные приложения защищены
Системные приложения **не входят** в паки Base и Extra. Обновление Unleashed записывает их на SD-карту отдельно, поэтому установка пака никогда не перезапишет и не откатит встроенное приложение.
:::

## Паки Base и Extra {#base-and-extra-packs}

Оба пака поддерживаются в [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/tree/dev) и доступны прямо здесь в вики со скриншотами, схемами подключения и инструкциями:

- **[Каталог всех 395 приложений из паков](/ru/apps/pack/)** — фильтр по паку, категории и поиску
- **[Пак Base (81 приложение)](/ru/apps/pack/?pack=base)** — входит в **стандартную** сборку и сборку <span class="ul-build-tag ul-build-e">e</span>
- **[Пак Extra (314 приложений)](/ru/apps/pack/?pack=extra)** — входит в сборку <span class="ul-build-tag ul-build-e">e</span>

### Ручная установка или обновление пака

Чтобы добавить пак к **стандартной** сборке или сборке <span class="ul-build-tag ul-build-c">c</span> (или обновить приложения между релизами прошивки):

1. Скачайте `.zip`-архив Base или Extra со [страницы релизов xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest).
2. Распакуйте и скопируйте папки категорий в `/ext/apps/` на microSD-карте.
3. Убедитесь, что версия API пака совпадает с версией прошивки (`Current API:` в начале changelog).

## Встроенные системные приложения (во всех сборках)

### Главное меню

Sub-GHz, Archive, Settings и системные сервисы встроены прямо в прошивку. В главном меню также доступны:

| Приложение | Что делает | Происхождение / авторы |
|---|---|---|
| GPIO | управление пинами GPIO, мост USB-UART, инструменты 1-Wire/iButton | OFW |
| iButton | чтение, сохранение и эмуляция ключей Dallas / Cyfral / Metakom | OFW |
| Infrared | запись, сохранение и отправка ИК-сигналов, универсальные пульты | OFW |
| NFC | чтение, сохранение, эмуляция и разбор NFC-карт | OFW |
| 125 kHz RFID | чтение, сохранение, эмуляция и запись LF RFID-меток | OFW |
| Bad USB | DuckyScript по USB и BadKB по Bluetooth | OFW + BadKB (Willy-JL, ClaraCrazy, XFW) |
| U2F | токен безопасности FIDO U2F по USB ([U2F](/ru/apps/u2f)) | OFW |
| Clock | настольные часы с яркостью экрана, будильником и таймером ([Clock](/ru/apps/clock)) | @nymda, @Willy-JL, @mishamyte, @xMasterX |
| Sub-GHz Remote | привязка до 5 сохранённых `.sub`-файлов к кнопкам ([Sub-GHz Remote](/ru/subghz/remote)) | @gid9798, @xMasterX |

### Внутри `Main Menu → Apps`

| Приложение | Папка | Что делает | Происхождение / авторы |
|---|---|---|---|
| MFKey | NFC | подбор ключей MIFARE Classic по nonce из Detect Reader ([MFKey](/ru/nfc/mfkey-app)) | @noproto |
| T5577 | RFID | чтение, правка, запись, сброс и перехват паролей T5577 ([T5577](/ru/rfid/t5577-app)) | @mishamyte |
| Nice O-Code | Sub-GHz | восстановление установочного кода пультов Nice O-Code ([Nice O-Code](/ru/subghz/nice-o-code)) | @xMasterX |
| Security+ PIN | Sub-GHz | поиск PIN-кода клавиатуры в сигнале Security+ 2.0 ([Security+ PIN](/ru/subghz/secplus-pin)) | @xMasterX |
| Seed Capturer | Sub-GHz | сбор пар Fix + Hop для офлайн-восстановления Seed ([Seed Capturer](/ru/subghz/seed-capturer)) | @xMasterX |
| Remote Analyzer | Sub-GHz | декодирование пультов на встроенном CC1101 с анализатором частот ([Remote Analyzer](/ru/subghz/remote-analyzer)) | @xMasterX |
| Sub-GHz RAW Edit | Sub-GHz | обрезка, склейка и декодирование RAW-записей `.sub` ([RAW-редактор](/ru/subghz/raw-editor)) | Lechnio |
| SIM800 | GPIO | управление GSM-модулем SIM800C/SIM800L: звонки, SMS, USSD, AT ([SIM800](/ru/gpio/sim800)) | @xMasterX |
| FindMy Flipper | Bluetooth | BLE-маячок для Apple Find My / Google Find My Device ([FindMy Flipper](/ru/apps/find-my-flipper)) | @MatthewKuKanich |
| USB Keyboard & Mouse | USB | HID-пульт клавиатуры и мыши по USB ([HID-пульт](/ru/apps/hid-remote)) | OFW |
| Bluetooth Remote | Bluetooth | HID-пульт клавиатуры и мыши по Bluetooth ([HID-пульт](/ru/apps/hid-remote)) | OFW |
| Snake Game | Games | классическая Змейка ([Snake](/ru/apps/snake)) | OFW |

В прошивке также есть **стили главного меню** (`Settings → Main Menu → Style`, см. [Стили главного меню](/ru/apps/menu-styles)) и **JavaScript-раннер** для скриптов `.js` (см. [JavaScript](/ru/dev/js-about)).

## Официальный каталог приложений Flipper

Unleashed сохраняет совместимость с официальным API, поэтому приложения также можно ставить напрямую из [Flipper Lab](https://lab.flipper.net/apps) или вкладки **Apps** в [мобильном приложении Flipper](/ru/mobile/mobile-app). Подробнее см. [Приложения на SD-карте](/ru/apps/sd-card-apps).

## Связанные страницы

- [Каталог пакетов приложений (395 приложений)](/ru/apps/pack/)
- [Приложения на SD-карте (.fap)](/ru/apps/sd-card-apps)
- [Проблемы с приложениями](/ru/apps/troubleshoot)
- [Установка Unleashed](/ru/start/install)
