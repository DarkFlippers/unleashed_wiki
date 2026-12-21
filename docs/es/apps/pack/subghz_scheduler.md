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

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/shalebridge/flipper-subghz-scheduler" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Sub-GHz → Sub-GHz Scheduler` y elige `New Schedule` o `Load Schedule` (archivos `.sch` en `/ext/subghz_scheduler`).
- Elige un archivo `.sub` o lista `.txt` y ajusta `H:M:S` (`00:00:01`–`99:59:59`): `Left`/`Right` eligen campo, `Up`/`Down` cambian valor, `OK` guarda, `Back` cancela.
- Configura temporización (`Relative` fin-a-inicio o `Precise` inicio-a-inicio), modo (`Normal`/`Immediate`/`One-Shot`), conteo TX (`x1`–`x6`), retardo (`0–1000 ms`, pasos de `50 ms`) y radio.
- Para listas `.txt`, ajusta `Step` a `All` u `One` con programaciones `Uniform`, `Per Line` (`00:00:00` agrupa líneas) o `Time` diaria (`HH:MM:SS`).

## Notas del paquete

Rehecha para funcionar con todo tipo de llaves por @xMasterX.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/shalebridge/flipper-subghz-scheduler)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz-scheduler)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/subghz_scheduler)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
