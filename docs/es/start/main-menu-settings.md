---
title: Ajustes del menú principal
order: 105
original: [https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/settings/main_menu_settings, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/applications/services/loader/loader_menu_config.h, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/system/menu_styles]
sources: [unleashed-src]
---
# Ajustes del menú principal

**Main Menu → Settings → Main Menu** te permite personalizar el menú principal del Flipper: cambiar el **estilo del
menú**, elegir cómo se escalan los iconos de las aplicaciones externas, **reordenar** u **ocultar** elementos
integrados y **fijar hasta 30 aplicaciones `.fap` externas** justo al lado de las herramientas integradas.

::: tip Unleashed
El firmware de serie tiene un menú principal fijo. **Menu Style** antes estaba en `Settings → Desktop`, y se ha movido
aquí junto con la edición completa del diseño del menú.
:::

## Vista general

![Ajustes de Main Menu mostrando Style, Ext Icon, Reset to default y Add external app](/screens/settings/main_menu.png)

La cabecera muestra **Main Menu** a la izquierda y una indicación de contexto a la derecha (`◄ ►`, `Hold:Reset`, `OK:Add`,
`Hold:Hide`, `Hold:Show`, `Hold:Del`, `OK:Move`, o `▲▼` mientras mueves un elemento).

Las tres primeras filas controlan las opciones globales (separadas de la lista de elementos por una línea de puntos):

| Fila | Valores / acción | Qué hace |
|---|---|---|
| **Style** | `Default` + estilos instalados | Cambia el estilo visual del menú principal (plugins `menu_style_*.fal` en `/ext/apps_data/loader/plugins/`). Muestra `Missing` si se ha borrado el archivo del estilo seleccionado, o `Unknown` si no se ha podido leer la tarjeta SD. Consulta [Estilos del menú principal](/es/apps/menu-styles) |
| **Ext Icon** | `Zoom`, `Smooth`, `Frame`, `10px` | Cómo se renderiza el icono de 10×10 de un `.fap` fijado en el espacio de 14×14 del menú principal (véase más abajo) |
| **Reset to default** | **Mantén <kbd>OK</kbd>** | Restaura el orden predeterminado del menú integrado, vuelve a mostrar todas las aplicaciones integradas, quita todas las aplicaciones `.fap` externas fijadas y restablece **Style** a `Default` y **Ext Icon** a `Zoom`. Una pulsación corta de <kbd>OK</kbd> no hace nada para evitar restablecimientos accidentales |
| **Add external app** | abre `/ext/apps/` | Explora la tarjeta microSD y fija cualquier aplicación `.fap` en el menú principal (hasta 30 aplicaciones fijadas) |

Cambia **Style** o **Ext Icon** con <kbd>←</kbd> / <kbd>→</kbd> (o pulsa <kbd>OK</kbd> para avanzar al siguiente valor).

### Escalado de iconos de aplicaciones externas (`Ext Icon`)

Los elementos integrados del menú principal tienen iconos de 14×14, mientras que los manifiestos `.fap` guardan iconos
de 10×10. **Ext Icon** elige cómo se escalan los iconos de los `.fap` fijados cuando se guardan en caché para el menú
principal:

| Modo | Aspecto |
|---|---|
| `Zoom` | Escalado por vecino más cercano hasta 14×14 |
| `Smooth` | Escalado por promedio de área hasta 14×14 |
| `Frame` | 10×10 sin escalar centrado dentro de un marco redondeado de 1 px |
| `10px` | 10×10 sin escalar centrado y sin marco |

## Reordenar, ocultar y fijar aplicaciones

Debajo de `Add external app`, cada entrada de tu menú principal aparece listada en orden numerado:

![Lista de ajustes de Main Menu mostrando una app EXT fijada, una app integrada visible, una app integrada oculta y Settings bloqueado](/screens/settings/main_menu_items.png)

### Indicadores de fila

| Indicador | Significado |
|---|---|
| Cuadrado relleno (`■`) | La app integrada se **muestra** en el menú principal |
| Cuadrado vacío (`□`) | La app integrada está **oculta** del menú principal |
| Candado (`🔒`) | **Settings** — se puede mover a cualquier posición, pero no se puede ocultar para que siempre puedas deshacer cambios |
| `EXT` | Aplicación `.fap` externa fijada desde `/ext/apps/` |
| `N/A` | `.fap` fijado que no se pudo leer (movido, borrado o problema con la tarjeta SD); se mantiene con su nombre e icono en caché hasta que lo quites o restaures el archivo |

### Controles

| Acción | Cómo hacerlo |
|---|---|
| **Reordenar un elemento** | Pulsa <kbd>OK</kbd> sobre un elemento numerado para cogerlo (la fila se desplaza a la derecha y la cabecera muestra `▲▼`). Muévelo con <kbd>↑</kbd> / <kbd>↓</kbd> y pulsa <kbd>OK</kbd> para soltarlo — o pulsa <kbd>Back</kbd> para cancelar y devolverlo a su sitio |
| **Ocultar / mostrar una app integrada** | **Mantén <kbd>OK</kbd>** hasta que se llene la barra de progreso (una vibración corta lo confirma). No se aplica a `Settings` |
| **Fijar un `.fap` externo** | Selecciona **Add external app** y pulsa <kbd>OK</kbd>, luego elige un `.fap` de `/ext/apps/`. Los elementos recién fijados se colocan en la posición `1.` para que puedas moverlos enseguida adonde quieras. Si eliges una app que ya está fijada, salta a su entrada existente |
| **Quitar una app externa fijada** | **Mantén <kbd>OK</kbd>** sobre una entrada `EXT` o `N/A` hasta que se llene la barra de progreso |
| **Reset to default** | Selecciona **Reset to default** y **mantén <kbd>OK</kbd>** hasta que se llene la barra de progreso (restaura el orden integrado, vuelve a mostrar todos los elementos, quita las apps fijadas y restablece `Style` a `Default` y `Ext Icon` a `Zoom`) |
| **Guardar y aplicar** | Pulsa <kbd>Back</kbd> para salir de **Main Menu**; los cambios se guardan automáticamente y el menú principal se reconstruye al salir de **Settings** |

## Dónde se guarda el diseño

| Ruta | Contenido |
|---|---|
| `/int/.main_menu.settings` | Orden guardado del menú, marcas de ocultación, modo `Ext Icon` y nombres + iconos de 14×14 renderizados en caché para las apps `.fap` fijadas |
| `/ext/apps_data/loader/plugins/` | Plugins de estilo del menú (`menu_style_*.fal`) |

- Como los nombres de las apps fijadas y los iconos de 14×14 renderizados se guardan en caché dentro de
  `/int/.main_menu.settings`, abrir el menú principal sigue siendo instantáneo sin analizar los archivos `.fap`. Si una
  app se actualiza con un nombre o icono nuevo, al abrir **Settings → Main Menu** se refresca su entrada en caché.
- Cualquier aplicación integrada nueva añadida por una actualización del firmware se inserta automáticamente (justo
  antes de `Settings` cuando `Settings` es el último, o al final en caso contrario).
- Al guardar se escribe primero una copia de respaldo (`/int/.main_menu.settings.tmp`) y se comprueba una marca `!end`
  para que una escritura interrumpida nunca borre tu diseño. Si alguna vez se daña el archivo de diseño, la aplicación
  ofrece recuperar lo que se pueda leer o restablecer el diseño por defecto.

## Páginas relacionadas

- [Ajustes](/es/start/settings) — lista completa de los elementos del menú Settings
- [Estilos del menú principal](/es/apps/menu-styles) — todos los estilos disponibles (PS4, Wii, DSi, C64, CoverFlow, Grid, 3D, Macintosh…)
- [Escritorio](/es/start/desktop) — barra de estado, Quick Settings, Dummy Mode y aplicaciones favoritas
- [Aplicaciones en la tarjeta SD (.fap)](/es/apps/sd-card-apps)
