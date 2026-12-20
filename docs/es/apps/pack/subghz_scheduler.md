---
title: "Sub-GHz Scheduler"
description: "Envía una señal Sub-GHz única o repetida a un intervalo determinado."
pack: base
category: "Sub-GHz"
appid: "subghz_scheduler"
lastUpdated: false
original: ["https://github.com/shalebridge/flipper-subghz-scheduler", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz-scheduler"]
---
# Sub-GHz Scheduler

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_scheduler.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Envía una señal Sub-GHz única o repetida a un intervalo determinado.

![Captura de pantalla de Sub-GHz Scheduler en Flipper Zero](/pack/screens/subghz_scheduler.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | Sub-GHz |
| **Ruta en SD** | `/ext/apps/Sub-GHz/subghz_scheduler.fap` |
| **Autor** | Patrick Edwards |
| **Versión** | `3.5` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/subghz_scheduler) |

## Cómo usarla

- Abre `Apps → Sub-GHz → Sub-GHz Scheduler` y elige `New Schedule` (o `Load Schedule` para archivos `.sch` en `/ext/subghz_scheduler`).
- Selecciona un archivo `.sub` o una lista `.txt` y ajusta el intervalo `H:M:S` (`Left`/`Right` campo, `Up`/`Down` valor, `OK` guardar).
- Configura la temporización (`Relative`/`Precise`), el modo (`Normal`/`Immediate`/`One-Shot`), el número de envíos (`x1`–`x6`) y el retardo antes de empezar.

## Notas del paquete

Rehecha para funcionar con todo tipo de llaves por @xMasterX.

## Cómo conseguirla

Preinstalada en la compilación estándar de Unleashed y en la compilación e. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/shalebridge/flipper-subghz-scheduler)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz-scheduler)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/subghz_scheduler)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
