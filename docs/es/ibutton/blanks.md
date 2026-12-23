---
title: Llaves y llaves vírgenes
order: 25
original: [https://github.com/DarkFlippers/unleashed-firmware/blob/dev/documentation/iButtonBlanks.md, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/lib/ibutton/protocols/blanks]
sources: [unleashed-docs, unleashed-src]
---
# iButton: qué llave se puede escribir en qué llave virgen

Una llave iButton (llave de portero automático o puerta) abre una cerradura enviando su ID o código. El Flipper puede copiar ese ID o código a una **llave virgen** — una llave reescribible que se vende para hacer copias. Cada llave virgen solo funciona con determinados tipos de llave, así que consulta la tabla antes de comprar o escribir una.

## Términos utilizados aquí

- **Tipo de llave**: la clase de llave que estás copiando — Dallas, Cyfral o Metakom. El Flipper lo muestra tras `iButton → Read`, por ejemplo `Dallas DS1990`. Las llaves Dallas menos habituales aparecen como `Dallas (non-specific)`.
- **Family code**: los dos primeros caracteres de un ID Dallas. Indican el modelo de llave: un ID que empieza por `01` es una DS1990.
- **Llave virgen**: la llave en la que escribes. Pregunta el modelo al vendedor, ya que rara vez viene impreso en la llave.
- **Protocolo de escritura**: el método que utiliza el Flipper para escribir en una llave virgen. Un mismo protocolo puede servir para varios modelos de llave virgen. El Flipper encuentra automáticamente el adecuado, así que solo necesitas este nombre para los [ajustes](#turn-write-protocols-on-and-off).

## Llaves y llaves vírgenes {#keys-and-blanks}

Busca tu tipo de llave a la izquierda. Cualquiera de las llaves vírgenes listadas para ella servirá. Comprueba el nombre completo del modelo antes de comprar: `RW057C+` y `RW057CM+`, por ejemplo, son llaves vírgenes diferentes.

Si una celda tiene varias líneas, la llave virgen y el protocolo de escritura de la misma línea van juntos.

| Tu llave | Llaves vírgenes que puedes usar | Protocolo de escritura | Notas |
|---|---|---|---|
| Cyfral | RW057C+, RW057CM+, RW057CM3, RW057CM4, RW23 | RW057CM | |
| Cyfral | TM01A | TM01x | [Bloqueada tras la escritura](#tm01a) |
| Metakom | RW057CM+, RW057CM3, RW057CM4 | RW057CM | |
| Metakom | TM01A | TM01x | [Bloqueada tras la escritura](#tm01a) |
| DS1990 (family code `01`) | Arctic Bear<br>RW1990.1, TM08v2<br>RW1990.2<br>TM01A<br>TM2004 (RW2004) | Arctic Bear<br>RW1990.1<br>RW1990.2<br>TM01x<br>TM2004 | La llave Dallas más común |
| DS1420 (family code `81`) | RW1990.1, TM08v2<br>RW1990.2<br>TM2004 (RW2004) | RW1990.1<br>RW1990.2<br>TM2004 | |
| DS1971 (`14`), DS1992 (`08`), DS1996 (`0C`) | TM2004 (RW2004) | TM2004 | [Solo se copia el ID](#keys-with-memory) |
| Otras llaves Dallas, mostradas como `(non-specific)`, por ejemplo DS1994 (`04`) | TM01A<br>TM2004 (RW2004) | TM01x<br>TM2004 | Solo se copia el ID |

::: warning
No intentes escribir una llave Cyfral o Metakom en una llave virgen RW1990.1 o TM08v2. No puede emitir esos códigos: la escritura nunca tendrá éxito y el ID almacenado en la llave virgen puede sobrescribirse.
:::

## Cómo escribir una llave virgen

1. Lee tu llave con `iButton → Read`, pulsa **More** y elige **Save**. Con la llave guardada podrás intentarlo de nuevo si la copia no funciona.
2. Ábrela en `iButton → Saved` y elige **Write ID**.
3. Apoya la llave virgen en los contactos iButton del Flipper. Mantenla quieta hasta la pantalla de éxito, que muestra el nombre del **protocolo de escritura**, no el del modelo de llave virgen.
4. Retira la llave virgen y léela con `iButton → Read`. Debería mostrar el mismo ID o código.

Si la escritura falla, el Flipper no muestra ningún error: permanece en **Writing ID** y sigue intentándolo. Si no ocurre nada durante unos 30 segundos, pulsa <kbd>Back</kbd> y comprueba que:

- la llave virgen aparece en la tabla para tu llave;
- su protocolo de escritura está [activado](#turn-write-protocols-on-and-off);
- la llave virgen no es una [TM01A bloqueada](#tm01a).

## Activar y desactivar protocolos de escritura {#turn-write-protocols-on-and-off}

Cada protocolo de escritura tiene un interruptor **ON**/**OFF** en `iButton → Settings → Write Blanks`. Todos están activados por defecto, y la mayoría de los usuarios pueden dejarlos así. El Flipper prueba uno a uno los que encajan con tu llave.

Si sabes qué llave virgen tienes, puedes dejar activado solo su protocolo. Así la escritura puede ser más rápida y la llave virgen no recibe comandos pensados para otros tipos. Vuelve a activar los demás antes de usar una llave virgen distinta.

Si el Flipper muestra `No enabled blank can write this key` o `No blanks enabled`, activa un protocolo listado para tu llave en la tabla.

## Notas sobre las llaves vírgenes

### TM01A {#tm01a}

**Por qué necesita borrarse.** Escribir una llave Cyfral o Metakom bloquea la llave virgen. Funciona como llave, pero no se puede volver a escribir. Bórrala primero si quieres grabar otra llave en ella o si escribiste la equivocada. Escribir una llave Dallas no la bloquea, así que no hay nada que borrar.

**Cómo borrarla:**

1. Abre `iButton → Extra Actions → Erase TM01x`.
2. Apoya la llave virgen en los contactos iButton del Flipper. Mantenla quieta hasta que aparezca `Successfully erased!`.
3. Escribe la nueva llave con **Write ID**. Una llave virgen borrada acepta cualquier llave listada para TM01A en la [tabla](#keys-and-blanks).

Si ves otro mensaje:

- **Nothing to Erase**: la llave virgen no está bloqueada. Puedes escribirla directamente.
- **Cannot Erase**: la llave virgen no hacía buen contacto o no es una TM01x. Pulsa <kbd>Back</kbd>, vuelve a abrir **Erase TM01x** e inténtalo de nuevo.

### Llaves vírgenes con el protocolo RW057CM

- Una escritura tarda unos 3 segundos.
- Se pueden volver a escribir sin borrarlas.

### RW1990.1 y TM08v2

- Algunas de estas llaves vírgenes necesitan una escritura más lenta, que tarda unos 10 segundos y a veces más. El Flipper cambia a ese modo automáticamente. Sigue manteniendo la llave virgen apoyada.

## Llaves con memoria {#keys-with-memory}

DS1971, DS1992 y DS1996 almacenan datos además de su ID. El menú de la llave tiene dos acciones de escritura para ellas, y ninguna hace una copia completa:

- **Write ID** copia solo el ID en una llave virgen TM2004 (RW2004).
- **Full Write on Same Type** copia solo la memoria a otra llave del mismo modelo, por ejemplo de una DS1992 a otra DS1992. Esa llave conserva su propio ID. El Flipper no comprueba el modelo, así que asegúrate de que coincida. Los ajustes de **Write Blanks** no se aplican aquí.

## Páginas relacionadas

- [Escribir en llaves vírgenes](/es/ibutton/write) · [Protocolos compatibles](/es/ibutton/protocols) · [Leer llaves](/es/ibutton/read)
