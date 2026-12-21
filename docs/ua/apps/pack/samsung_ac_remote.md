---
title: "Samsung (Full)"
description: "Інфрачервоний пульт для кондиціонерів із протоколом Samsung."
pack: extra
category: "Infrared"
appid: "samsung_ac_remote"
lastUpdated: false
original: ["https://github.com/dappermint/samsung-ac-remote-flipper-app", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/samsung_ac_remote"]
---
# Samsung (Full)

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/samsung_ac_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Інфрачервоний / ACs</span>
</div>

Інфрачервоний пульт для кондиціонерів із протоколом Samsung.

![Скриншот Samsung (Full) на Flipper Zero](/pack/screens/samsung_ac_remote.png)

| | |
|---|---|
| **Пакет** | Extra Pack |
| **Категорія** | Інфрачервоний |
| **Підтека** | `ACs` |
| **Шлях на SD** | `/ext/apps/Infrared/ACs/samsung_ac_remote.fap` |
| **Автор** | xMasterX |
| **Версія** | `1.0` |
| **Офіційний каталог** | [Опубліковано автором](https://lab.flipper.net/apps/samsung_ac_remote) |

## Як користуватися

<p class="ul-pack-manual-src">Коротку інструкцію складено за <a href="https://github.com/dappermint/samsung-ac-remote-flipper-app" target="_blank" rel="noopener">оригінальною документацією</a>.</p>

- Відкрийте `Apps → Infrared → ACs → Samsung (Full)` і спрямуйте ІЧ-світлодіод Flipper на кондиціонер Samsung.
- Хрестовиною та `OK` керуйте `Power` (увімк./вимк.), `Mode` (`cool`/`heat`/`dry`/`fan`/`auto`), `Temp +/-` (`16`–`30 °C`, заблоковано в режимі вентилятора), `Fan` (`auto`/`low`/`med`/`high`) і вертикальним `Swing`.
- Кожне натискання надсилає повний кадр стану кондиціонера Samsung; стан автоматично зберігається у `/ext/apps_data/samsung_ac_remote/state.txt`.

## Як отримати

<div class="ul-pack-install-box">

Попередньо встановлено у збірці Unleashed <span class="ul-build-tag ul-build-e">e</span>. Щоб додати до **стандартної** збірки або збірки <span class="ul-build-tag ul-build-c">c</span>, завантажте пакет Extra із релізів [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) і скопіюйте застосунок на SD-карту.

</div>

## Посилання

- [Оригінальний репозиторій](https://github.com/dappermint/samsung-ac-remote-flipper-app)
- [Вихідний код пакету (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/samsung_ac_remote)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/samsung_ac_remote)
- [← Усі застосунки пакетів](/ua/apps/pack/)
