---
title: Escribir en llaves vírgenes
order: 20
original: [https://docs.flipper.net/zero/ibutton/write, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/documentation/iButtonBlanks.md, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/main/ibutton, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/lib/ibutton, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/lib/ibutton/protocols/blanks]
sources: [unleashed-src, unleashed-docs, flipper-docs]
---
# Escribir llaves iButton en llaves vírgenes

Las llaves iButton originales tienen un ID de fábrica que no se puede cambiar. Para copiar una necesitas una **llave
virgen**: una llave reescribible cuyo ID se puede programar. Flipper Zero tiene dos modos de escritura:

- **Write ID** — escribe el ID (ROM / código) en una llave virgen. Es el típico «hacer una copia de la llave del
  portero automático».
- **Full Write on Same Type** — solo para DS1992, DS1996 y DS1971: copia el contenido de la **memoria** a otra llave
  auténtica del mismo tipo (DS1992 → DS1992). La llave de destino conserva su propio ID.

## Llaves vírgenes compatibles

Consulta [Llaves y llaves vírgenes](/es/ibutton/blanks) para ver la tabla completa de compatibilidad entre llaves y modelos comerciales de llaves vírgenes.

| Protocolo de escritura (en Settings) | Llaves vírgenes | Escribe | Notas |
|---|---|---|---|
| **RW1990.1** | RW1990.1, TM08v2 | IDs de DS1990, DS1420 | Bits invertidos; cambia automáticamente a una escritura multipasada más lenta (~10 s o más) en llaves vírgenes que sufren caídas de tensión durante la escritura |
| **RW1990.2** | RW1990.2 | IDs de DS1990, DS1420 | Variante RW1990 no invertida |
| **Arctic Bear** | Arctic Bear | IDs de DS1990 (`01`) | Identifica la llave virgen antes de escribir para no alterar otras llaves vírgenes |
| **TM2004** | TM2004 (RW2004) | IDs de DS1990, DS1420, DS1992, DS1996, DS1971 y 1-Wire genérico | Solo se escribe el ID, aunque la llave virgen tenga memoria |
| **RW057CM** | RW057C+, RW057CM+, RW057CM3, RW057CM4, RW23 | **Cyfral** (los 5 modelos), **Metakom** (RW057CM+, RW057CM3, RW057CM4) | Tarda ~3 s; reescribible sin borrar |
| **TM01x** | TM01A | DS1990, Dallas genérico `(non-specific)`, **Cyfral**, **Metakom** | Cyfral/Metakom bloquea la llave virgen hasta borrarla con **Extra Actions → Erase TM01x** |

El Flipper prueba todos los protocolos de escritura activados que encajen con tu llave, así que normalmente no necesitas elegir uno a mano.

::: tip Unleashed
- **Settings → Write Blanks** permite activar y desactivar cada protocolo de escritura (los 6 están en ON por defecto).
- La pantalla de escritura muestra qué protocolo de escritura se está probando, y la pantalla de éxito indica el protocolo que funcionó (por ejemplo *Written to TM2004!*).
- **Cyfral y Metakom** se pueden escribir en llaves vírgenes **RW057CM** (reescribibles) y **TM01x** (borrables mediante **Extra Actions → Erase TM01x**).
- También son compatibles las llaves vírgenes **Arctic Bear** (para DS1990) y la escritura **TM01x** para llaves Dallas genéricas `(non-specific)`.
:::

::: warning No escribas Cyfral / Metakom en RW1990.1 o TM08v2
No apoyes una llave virgen RW1990.1 o TM08v2 durante una escritura de Cyfral o Metakom. No puede enviar códigos Cyfral/Metakom, por lo que la escritura nunca tendrá éxito — y como RW057CM utiliza comandos de escritura de RW1990.1, el ID almacenado en la llave virgen puede sobrescribirse.
:::

::: warning TM01x (TM01A) se bloquea tras Cyfral / Metakom — bórrala para reutilizarla
Para Cyfral y Metakom, la llave virgen TM01x se escribe, se vuelve a leer y se compara, y después se **bloquea** (finaliza) en modo Cyfral o Metakom. Mientras está bloqueada, funciona como llave pero deja de responder a 1-Wire y no se puede volver a escribir hasta que la desbloquees con `iButton → Extra Actions → Erase TM01x`. Si la verificación falla, la llave virgen no se bloquea y sigue siendo escribible. Un ID Dallas escrito en una TM01x no la bloquea.

Las llaves Metakom con paridad incorrecta se rechazan (*Invalid Metakom key: odd parity in byte N*).
:::

## Write ID

1. Abre la llave: `Saved` → llave → **Write ID** (o **More → Write ID** después de leerla).

   ![Menú de una llave guardada con Emulate, Write ID, Edit y Rename](/screens/ibutton/saved_menu.png)

2. La pantalla muestra **Writing ID**, `[Protocol]`, el nombre de la llave (o *Unsaved Key*) y, entre paréntesis, el
   protocolo de escritura que se está probando — por ejemplo `(RW1990.1)`.

   ![Pantalla Writing ID con el protocolo [DS1990], el nombre de la llave y la llave virgen que se prueba, (RW1990.1)](/screens/ibutton/write.png)

3. Apoya la llave virgen sobre la **parte plana** del contacto (pin de datos izquierdo + pin central de masa), igual
   que al leer. Mantenla quieta.
4. El Flipper prueba todos los protocolos de escritura activados que puedan albergar esta llave y verifica el
   resultado.
5. **Written to RW1990.2!** (o *Successfully written!*) — listo. La pantalla muestra el nombre del protocolo de escritura, no necesariamente el modelo comercial de la llave virgen.
6. Retira la llave virgen y léela con `iButton → Read` para confirmar que muestra el mismo ID o código.

Si la escritura falla, el Flipper no muestra ningún error y permanece en **Writing ID**. Si no ocurre nada durante unos 30 segundos, pulsa <kbd>Back</kbd> y comprueba que la llave virgen aparece en [Llaves y llaves vírgenes](/es/ibutton/blanks), que su protocolo de escritura está en ON en Settings y (en el caso de TM01A) que la llave virgen no está bloqueada.

## Borrar una llave virgen TM01x (TM01A) bloqueada {#erase-tm01x}

Una llave virgen TM01A bloqueada como Cyfral o Metakom debe borrarse antes de escribir otra llave en ella:

1. Ve a `Main Menu → iButton → Extra Actions → Erase TM01x`.
2. Apoya la llave virgen sobre la **parte plana** del contacto y mantenla quieta hasta que aparezca **Successfully erased!**.
3. Escribe la nueva llave con **Write ID**. Una TM01A borrada acepta cualquier llave listada para ella en [Llaves y llaves vírgenes](/es/ibutton/blanks) (DS1990, Dallas genérico, Cyfral o Metakom).

Otros mensajes en la pantalla de borrado:

- **Nothing to Erase** (*This key already answers as Dallas*) — la llave virgen no está bloqueada; escríbela directamente.
- **Cannot Erase** — mal contacto, no es una llave virgen TM01x o no se ha podido desbloquear; pulsa <kbd>Back</kbd>, vuelve a abrir **Erase TM01x** e inténtalo de nuevo.
- **Erase TM01x missing. Update the SD resources** — reinstala el firmware con la tarjeta SD puesta para que se instale el plugin.

## Full Write on Same Type

1. `Saved` → llave DS1992 / DS1996 / DS1971 → **Full Write on Same Type**.
2. La pantalla muestra **Full Writing**. Apoya una llave auténtica del **mismo** modelo (por ejemplo DS1992 → DS1992).
3. Se escribe la memoria; el ID propio de la llave de destino se mantiene. El Flipper no comprueba el modelo de destino, así que asegúrate de que coincida. Este modo no usa el ajuste **Write Blanks**.

## Settings → Write Blanks

`Main Menu → iButton → Settings → Write Blanks` lista **RW1990.1**, **RW1990.2**, **Arctic Bear**, **TM2004**, **RW057CM** y **TM01x** con **ON**/**OFF** (todos en ON por defecto). Cambia el valor con <kbd>OK</kbd>/<kbd>←</kbd>/<kbd>→</kbd>; se guarda al salir, en `/ext/ibutton/.ibutton.settings`. El comando `ikey write` de la CLI usa el mismo ajuste.

Si sabes qué llave virgen tienes, dejar en ON solo su protocolo de escritura puede acelerar la escritura y evitar enviar comandos destinados a otras llaves vírgenes. Vuelve a activar los demás antes de usar una llave virgen diferente.

Si la página indica *Settings page missing. Update the SD resources*, reinstala el firmware con la tarjeta SD puesta.

## Errores

| Pantalla | Significado |
|---|---|
| **Cannot Write** — *No blanks enabled. Enable one in Settings* | Todos los protocolos de escritura están en OFF |
| **Cannot Write** — *No enabled blank can write this key* | Por ejemplo, solo RW1990 activado para una llave Metakom |
| **Cannot Write** — *This key cannot be written* (o el motivo del protocolo, p. ej. paridad impar) | Los datos de la llave no son válidos para escribir |
| La pantalla de escritura se queda fija, el LED parpadea | Todavía no ha tenido éxito ninguna llave virgen compatible — revisa el contacto, el modelo de llave virgen, los ajustes de Write Blanks o si una TM01A está bloqueada |

## Resolución de problemas

- **Contacto.** El centro de la llave virgen debe tocar el pin de datos y su borde, el pin de masa.
- **Escritura lenta.** Las escrituras RW057CM tardan unos 3 segundos; algunas llaves vírgenes RW1990.1 / TM08v2 pasan automáticamente a una escritura multipasada más lenta que tarda unos 10 segundos o más — mantén quieta la llave virgen.
- **Tipo de llave virgen desconocido.** Consulta [Llaves y llaves vírgenes](/es/ibutton/blanks) y asegúrate de que el protocolo correspondiente está en ON. Algunas llaves vírgenes baratas son de tipos que el Flipper no puede programar.
- **«Éxito» pero el lector rechaza la copia.** Algunos lectores filtran llaves vírgenes (comprueban comportamientos propios de llaves escribibles) — ahí el Flipper no puede hacer nada.
- **TM01x / TM01A bloqueada.** Una TM01A escrita como Cyfral o Metakom queda bloqueada y debe desbloquearse con `iButton → Extra Actions → Erase TM01x` antes de poder reescribirla.

## Páginas relacionadas

- [Llaves y llaves vírgenes](/es/ibutton/blanks) · [Lectura](/es/ibutton/read) · [Protocolos](/es/ibutton/protocols) · [Añadir manualmente](/es/ibutton/add-manually)
