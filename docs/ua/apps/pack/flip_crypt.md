---
title: "FlipCrypt"
description: "Шифрування, розшифрування та хешування тексту за допомогою великого набору класичних і сучасних криптоінструментів."
pack: extra
category: "Tools"
appid: "flip_crypt"
lastUpdated: false
original: ["https://github.com/Tyl3rA/FlipCrypt", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipcrypt"]
---
# FlipCrypt

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flip_crypt.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Інструменти / Crypto</span>
</div>

Шифрування, розшифрування та хешування тексту за допомогою великого набору класичних і сучасних криптоінструментів.

![Скриншот FlipCrypt на Flipper Zero](/pack/screens/flip_crypt.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Інструменти |
| **Підтека** | `Crypto` |
| **Шлях на SD** | `/ext/apps/Tools/Crypto/flip_crypt.fap` |
| **Автор** | @Tyl3rA |
| **Версія** | `0.7` |
| **Офіційний каталог** | Немає в офіційному каталозі |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/Tyl3rA/FlipCrypt" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Tools → Crypto → FlipCrypt` і виберіть `Ciphers`, `Hashes`, `Other`, `Decode Text` або `Learn`.
- Містить 20 шифрів (AES-128, 3DES, Blowfish, Віженера, Цезаря, ROT-13 тощо), 10 хешів (SHA-1/224/256/384/512, BLAKE-2s, MurmurHash3) та кодування Base16/32/58/64.
- На екрані результату можна зберегти `.txt` у `/ext/apps_data/flip_crypt/saved/`, емулювати через NFC (`NTAG215`) або показати QR-код (доступність залежить від довжини результату та вільної ОЗП).
- Від'єднайте `qFlipper` перед генерацією QR-кодів, щоб уникнути збоїв через нестачу пам'яті, і не покладайтеся на результати для критично важливого шифрування.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/Tyl3rA/FlipCrypt)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipcrypt)
- [← Усі застосунки пакетів](/ua/apps/pack/)
