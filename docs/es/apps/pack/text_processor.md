---
title: "Text processor"
description: "Crea, visualiza y edita archivos de hasta 2 GB directamente en Flipper Zero como texto UTF-8 (latino y cirílico) o HEX, con teclado en pantalla integrado."
pack: base
category: "Tools"
appid: "text_processor"
lastUpdated: false
original: ["https://github.com/Rodov/FlipperZero-Text_Processor", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/text_processor"]
---
# Text processor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/text_processor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paquete Base</span>
  <span class="ul-pack-cat-pill">Herramientas / Editors</span>
</div>

Crea, visualiza y edita archivos de hasta 2 GB directamente en Flipper Zero como texto UTF-8 (latino y cirílico) o HEX, con teclado en pantalla integrado.

![Captura de pantalla de Text processor en Flipper Zero](/pack/screens/text_processor.png)

| | |
|---|---|
| **Paquete** | Paquete Base |
| **Categoría** | Herramientas |
| **Subcarpeta** | `Editors` |
| **Ruta en SD** | `/ext/apps/Tools/Editors/text_processor.fap` |
| **Autor** | @Fortunate |
| **Versión** | `2.5` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/Rodov/FlipperZero-Text_Processor" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → Tools → Editors → Text processor`: en la pantalla inicial, `Left` abre la ayuda, `OK` abre la lista de archivos y `Right` crea un archivo nuevo (el navegador recuerda la última carpeta entre usos).
- Archivo nuevo: navega a una carpeta (`Up`/`Down` selecciona, `Right` entra, `Left` sube un nivel), pulsa `OK`, escribe el nombre (`.txt` viene puesto tras el cursor; pulsa `DEL` para cambiar la extensión) y pulsa `OK` en el teclado.
- Ver y editar: `Up`/`Down` por líneas, `Left`/`Right` por páginas (mantén para acelerar), `OK` entra en edición/escritura, `Back` vuelve atrás, mantener `OK` alterna Texto y HEX y mantener `Back` sale preguntando si guardar.
- Escritura: toque en `OK` para minúscula o mantener `OK` para mayúscula; `DEL` borra tras el cursor (mantén para borrar antes); la tecla superior derecha alterna `ABC` (inglés), `123` (dígitos/símbolos) y `АБВ` (ruso). En HEX, `Up`/`Down` cambia el dígito, `Left`/`Right` lo selecciona y `++` al final añade un byte.
- Límites: lee archivos de hasta `2 GB` por bloques; hasta `8 KB` de texto nuevo entre guardados; el cirílico funciona en contenido UTF-8 (no en nombres de archivos nuevos); cambiar el tamaño requiere espacio libre en la SD igual o mayor al archivo.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación **estándar** de Unleashed y en la compilación <span class="ul-build-tag ul-build-e">e</span>. Para instalarla por separado, descarga el paquete Base desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/Rodov/FlipperZero-Text_Processor)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/text_processor)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
