---
title: "IR RAW Edit"
description: "Открывает ИК-файл .ir, отображает осциллограмму, позволяет выбрать начало и конец стрелками и сохранить обрезанный фрагмент как RAW-сигнал."
pack: extra
category: "Infrared"
appid: "ir_raw_edit"
lastUpdated: false
original: ["https://github.com/Lechnio/IR-RAW-Edit", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_raw_edit"]
---
# IR RAW Edit

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ir_raw_edit.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-пак</span>
  <span class="ul-pack-cat-pill">Инфракрасный порт</span>
</div>

Открывает ИК-файл .ir, отображает осциллограмму, позволяет выбрать начало и конец стрелками и сохранить обрезанный фрагмент как RAW-сигнал.

![Скриншот IR RAW Edit на Flipper Zero](/pack/screens/ir_raw_edit.png)

| | |
|---|---|
| **Пак** | Extra-пак |
| **Категория** | Инфракрасный порт |
| **Путь на SD** | `/ext/apps/Infrared/ir_raw_edit.fap` |
| **Автор** | Lechnio |
| **Версия** | `1.0` |
| **Официальный каталог** | [Опубликовано автором](https://lab.flipper.net/apps/ir_raw_edit) |

## Как пользоваться

<p class="ul-pack-manual-src">Краткая инструкция составлена по <a href="https://github.com/Lechnio/IR-RAW-Edit" target="_blank" rel="noopener">оригинальной документации</a>.</p>

- Откройте `Apps → Infrared → IR RAW Edit` и выберите `Select .ir file` из `/ext/infrared` или `Merge .ir signals` (только анализ и редактирование — никогда не передаёт ИК-сигналы).
- Автоматически находит самый длинный чистый кадр маркерами `A`/`B`, переключаясь из вида огибающей (плотности фронтов) в реальный меандр при зуме глубже ~`40 ms`, с обзорной полосой сверху.
- Удерживайте `OK` для меню действий: `Save` фрагмента A..B в новый `.ir`, `Decode` кадров декодерами прошивки, вырезка средних сегментов или отмена.
- Настраивайте `Normalize jitter`, `Merge gap` и `Repeat` в `Config` или объединяйте кнопки из нескольких файлов `.ir` в один воспроизводимый RAW-сигнал.

## Заметки пака

Обрезка, вырезание, отмена действий и объединение сохранённых .ir-сигналов, нормализация джиттера, декодирование выделения и сохранение в RAW или распознанном формате.

## Как установить

<div class="ul-pack-install-box">

Предустановлено в сборке Unleashed <span class="ul-build-tag ul-build-e">e</span>. Чтобы добавить в **стандартную** сборку или сборку <span class="ul-build-tag ul-build-c">c</span>, скачайте Extra-пак из релизов [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) и скопируйте приложение на SD-карту.

</div>

## Ссылки

- [Репозиторий автора](https://github.com/Lechnio/IR-RAW-Edit)
- [Исходники пака (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_raw_edit)
- [Каталог Flipper Lab](https://lab.flipper.net/apps/ir_raw_edit)
- [← Все приложения паков](/ru/apps/pack/)
