---
title: "24Cxx Programmer"
description: "Програматор EEPROM 24Cxx через I2C із функціями читання, запису, стирання та створення/відновлення дампів."
pack: extra
category: "GPIO"
appid: "24cxxprog"
lastUpdated: false
original: ["https://github.com/kamylwnb/24cxxprog", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/24cxxprog"]
---
# 24Cxx Programmer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/24cxxprog.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Програматор EEPROM 24Cxx через I2C із функціями читання, запису, стирання та створення/відновлення дампів.

![Скриншот 24Cxx Programmer на Flipper Zero](/pack/screens/24cxxprog.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | GPIO |
| **Підтека** | `Programmers` |
| **Шлях на SD** | `/ext/apps/GPIO/Programmers/24cxxprog.fap` |
| **Автор** | @Dr.Mosfet |
| **Версія** | `2.1` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/24cxxprog) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/kamylwnb/24cxxprog" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Підключіть чип I2C EEPROM 24Cxx до пінів Flipper `C0` (`SCL`), `C1` (`SDA`), `3.3V` і `GND`.
- Відкрийте `Apps → GPIO → Programmers → 24Cxx Programmer`, щоб зчитувати пам'ять (hex-переглядач із прокруткою), записувати певні адреси або стирати окремі байти, сторінки чи весь чип.
- Створюйте або відновлюйте резервні копії `.bin` і `.rom` у `/ext/24cxxprog` із відображенням прогресу в реальному часі.
- Налаштуйте I2C-адресу (`0x50`–`0x57`), автоматичний або ручний обсяг пам'яті (`1KB`–`64KB`+) та розмір сторінки (`8`–`256` байт); параметри зберігаються між запусками.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/kamylwnb/24cxxprog)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/24cxxprog)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/24cxxprog)
- [← Усі застосунки пакетів](/ua/apps/pack/)
