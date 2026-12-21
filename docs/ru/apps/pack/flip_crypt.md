---
title: "FlipCrypt"
description: "Шифрование, расшифровка и хеширование текста с помощью множества классических и современных криптографических инструментов."
pack: extra
category: "Tools"
appid: "flip_crypt"
lastUpdated: false
original: ["https://github.com/Tyl3rA/FlipCrypt", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipcrypt"]
---
# FlipCrypt

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flip_crypt.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Инструменты / Crypto</span>
</div>

Шифрование, расшифровка и хеширование текста с помощью множества классических и современных криптографических инструментов.

![Скриншот FlipCrypt на Flipper Zero](/pack/screens/flip_crypt.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инструменты |
| **Подпапка** | `Crypto` |
| **Путь на SD** | `/ext/apps/Tools/Crypto/flip_crypt.fap` |
| **Автор** | @Tyl3rA |
| **Версия** | `0.7` |
| **Официальный каталог** | Нет в официальном каталоге |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/Tyl3rA/FlipCrypt" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Tools → Crypto → FlipCrypt` и выберите `Ciphers`, `Hashes`, `Other`, `Decode Text` или `Learn`.
- Включает 20 шифров (AES-128, 3DES, Blowfish, Виженер, Цезарь, ROT-13 и др.), 10 хешей (SHA-1/224/256/384/512, BLAKE-2s, MurmurHash3) и кодировки Base16/32/58/64.
- На экране результата можно сохранить `.txt` в `/ext/apps_data/flip_crypt/saved/`, эмулировать по NFC (`NTAG215`) или вывести QR-код (доступность зависит от длины вывода и свободной ОЗУ).
- Отключите `qFlipper` перед генерацией QR-кодов, чтобы избежать вылетов из-за нехватки памяти, и не используйте приложение для критически важного шифрования.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Tyl3rA/FlipCrypt)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipcrypt)
- [← Все приложения паков](/ru/apps/pack/)
