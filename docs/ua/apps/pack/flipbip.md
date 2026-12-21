---
title: "FlipBIP Crypto Wallet"
description: "Криптогаманець для Flipper Zero."
pack: extra
category: "Tools"
appid: "flipbip"
lastUpdated: false
original: ["https://github.com/xtruan/FlipBIP", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipBIP"]
---
# FlipBIP Crypto Wallet

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipbip.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Інструменти / Crypto</span>
</div>

Криптогаманець для Flipper Zero.

![Скриншот FlipBIP Crypto Wallet на Flipper Zero](/pack/screens/flipbip.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Інструменти |
| **Підтека** | `Crypto` |
| **Шлях на SD** | `/ext/apps/Tools/Crypto/flipbip.fap` |
| **Автор** | Struan Clark (xtruan) |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/flipbip) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/xtruan/FlipBIP" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Tools → Crypto → FlipBIP Crypto Wallet`, щоб генерувати мнемонічні фрази BIP39 на `12`, `18` або `24` слова (налаштовується в параметрах) за допомогою апаратного ГВЧ Flipper.
- Офлайн-деривація HD-гаманців для BTC (`m/44'/0'/0'/0` і SegWit BIP84 `m/84'/0'/0'/0` `bc1q...`), ETH (`m/44'/60'/0'/0`), DOGE (`m/44'/3'/0'/0`) та прозорого ZEC (`m/44'/133'/0'/0`).
- Також деривує сумісний із Ledger XMR (`m/44'/128'/0'/0`), відображаючи сід із 25 слів, основну адресу, підадреси 1–5 і приватні ключі spend/view.
- Керуйте збереженими записами гаманців у `/ext/apps_data/flipbip`.
- Працює близько до межі ОЗП Flipper: якщо запуск завершується помилкою `furi_check failed`, просто спробуйте відкрити застосунок ще раз.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/xtruan/FlipBIP)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/FlipBIP)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/flipbip)
- [← Усі застосунки пакетів](/ua/apps/pack/)
