---
title: Sub-GHz Bruteforce
order: 150
original: [https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md, https://github.com/derskythe/flipperzero-subbrute, https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute]
sources: [unleashed-readme, unleashed-src]
---
# Sub-GHz Bruteforce

**Sub-GHz Bruteforce** es una aplicación de fuerza bruta de códigos estáticos del equipo de Unleashed. Recorre los códigos posibles de un protocolo de código fijo y los transmite uno tras otro. Puedes usar un protocolo preconfigurado de su lista (CAME, NICE, Ansonic, Holtek HT12X, Chamberlain, Linear / Linear Delta 3, UNILARM, SMC5326, PT2260, PT2262), o cargar tu propio fichero `.sub` y elegir 1 o 2 bytes para iterar.

::: warning
Úsala únicamente con tus propios equipos o con permiso explícito. Aplicar fuerza bruta a la cancela o la barrera de otra persona es ilegal en la mayoría de los países.
:::

::: tip Unleashed
La aplicación no forma parte de la imagen del firmware ni está en su árbol de código fuente. Se distribuye como aplicación externa (`.fap`) en el pack Base de Unleashed, compilada a partir de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins). Instala el pack (véase [Aplicaciones en la tarjeta SD](/es/apps/sd-card-apps)) y búscala en `Apps → Sub-GHz → Sub-GHz Bruteforcer`.
:::

## Cuándo tiene sentido

- **Solo con código estático (fijo).** La fuerza bruta funciona únicamente cuando el receptor acepta el mismo código indefinidamente, como ocurre con CAME de 12 bits, Nice Flo de 12 bits, los mandos de estilo Princeton y otros similares con microinterruptores. Un receptor de código rodante (KeeLoq, Nice Flor-S, CAME Atomo y otros) nunca acepta un código adivinado, así que la fuerza bruta es inútil ahí (véase [Códigos rodantes](/es/subghz/rolling-codes)).
- **Has perdido el mando de tu propio aparato de código estático** y no conoces su código, o quieres comprobar con qué rapidez se puede adivinar tu propio sistema de código fijo.

Si todavía tienes un mando que funciona, es mucho más rápido simplemente [leerlo](/es/subghz/read).

## Cómo se usa

### Protocolos preconfigurados

1. Abre `Apps → Sub-GHz → Sub-GHz Bruteforcer`.
2. Elige un protocolo y una frecuencia con <kbd>↑</kbd>/<kbd>↓</kbd> (por defecto `CAME 12bit 433MHz`).
3. Opcional: ajusta cuántas veces se repite cada código con <kbd>←</kbd>/<kbd>→</kbd> (`1`–`100`; los valores modificados aparecen como `xN` a la derecha).
4. Pulsa <kbd>OK</kbd> para abrir la pantalla de ataque y vuelve a pulsar <kbd>OK</kbd> para iniciar la transmisión. Mantén el Flipper cerca del receptor hasta que reaccione.

### Tu propio fichero `.sub`

1. Guarda primero una señal del protocolo estático objetivo, por ejemplo con [Read](/es/subghz/read) o [Add Manually](/es/subghz/add-manually).
2. En Sub-GHz Bruteforcer, desplázate hasta **BF existing dump** al final de la lista y selecciona tu fichero `.sub`.
3. Usa <kbd>←</kbd>/<kbd>→</kbd> para resaltar el byte que quieres iterar y pulsa <kbd>↑</kbd> para alternar entre **One byte** (256 códigos) y **Two bytes** (65 536 códigos). Los demás bytes se mantienen tal cual están en el fichero.
4. Pulsa <kbd>OK</kbd> para abrir la pantalla de ataque y luego pulsa <kbd>OK</kbd> para empezar.

## Controles de la pantalla de ataque

Mientras el ataque está **en pausa** (inactivo):

| Botón | Acción |
|---|---|
| <kbd>OK</kbd> | **Iniciar** el barrido de fuerza bruta (mientras está en marcha, <kbd>OK</kbd> o <kbd>Back</kbd> lo detienen) |
| <kbd>←</kbd> / <kbd>→</kbd> | Avanzar o retroceder el código actual en `-1` / `+1` (mantén pulsado para saltar `-50` / `+50`) |
| <kbd>↓</kbd> | **Resend**: reenviar manualmente el código actual una vez |
| Pulsación corta de <kbd>↑</kbd> (`Save`) | Guardar el código actual como un fichero `.sub` en `/ext/subghz/` |
| **Mantener <kbd>↑</kbd>** | **Abrir el menú Extra Settings** para el protocolo actual |

## Ajustes adicionales (mantener <kbd>↑</kbd>) {#extra-settings}

En la pantalla de ataque (sin transmitir), **mantén pulsado <kbd>↑</kbd>** para abrir el menú **Extra Settings** del protocolo actual. La indicación en pantalla solo muestra `Save` para la pulsación corta, por lo que mantener <kbd>↑</kbd> es fácil de pasar por alto.

Al principio, el menú muestra **TimeDelay** y **Show Extra**. Resalta **Show Extra** y pulsa <kbd>OK</kbd> para mostrar el resto de los ajustes (permanecen desplegados durante el resto de la sesión). Cambia cualquier valor con <kbd>←</kbd>/<kbd>→</kbd>; al pulsar <kbd>Back</kbd> los cambios se guardan automáticamente **por protocolo** en `/ext/apps_data/subghz_bruteforcer/bruteforcer.settings`.

| Ajuste | Rango / por defecto | Cuándo aparece | Qué hace |
|---|---|---|---|
| **TimeDelay** | `0`–`255` ms (por defecto `6`) | Siempre | Pausa entre códigos transmitidos consecutivos durante un barrido. `0` transmite sin pausa a la máxima velocidad; valores más altos dan tiempo a los receptores lentos para decodificar cada trama en lugar de perder el código correcto. |
| **Show Extra** | Acción (<kbd>OK</kbd>) | Hasta desplegarse | Despliega el menú para mostrar **Repeats**, **Te** (si es compatible) y **PT2262Code** (para PT2262) durante la sesión actual. |
| **Repeats** | `1`–`100` (por defecto `3`–`5` según el protocolo) | Tras **Show Extra** | Cuántas veces se envía cada código en cada paso. Sincronizado con <kbd>←</kbd>/<kbd>→</kbd> en la lista principal de protocolos. Valores más altos ayudan a que los receptores difíciles respondan de forma fiable, a costa de un barrido más lento. |
| **Te** | `100`–`600` µs (valor por defecto del protocolo) | Tras **Show Extra**, en protocolos con valor `TE` (Holtek HT12X, UNILARM, SMC5326, PT2260, PT2262 o un fichero `.sub` cargado con `TE`) | Sobrescribe la duración de pulso base del protocolo (`TE`, en microsegundos). Útil cuando el oscilador de un mando se desvía de la temporización estándar (algo habitual en clones Princeton/PT2262). Se guarda por protocolo integrado; en ficheros `.sub` cargados solo se aplica al fichero actual. |
| **PT2262Code** | `0001`, `0010`, `0100`, `1000`, `1100`, `0F00`, `00F0`, `F000`, `1001` (por defecto `0001`) | Tras **Show Extra**, solo en protocolos **PT2262** de 24 bits | Selecciona el código de botón («abrir») de 4 símbolos añadido tras los 8 microinterruptores DIP triestado, lo que permite coincidir con el canal de botón que espera tu receptor. Se guarda por cada ranura de protocolo PT2262. |

## Consejos y errores habituales

- **Frecuencia o modulación incorrectas**: el receptor no oye nada. Comprueba primero la banda con el [Frequency Analyzer](/es/subghz/frequency-analyzer).
- **El receptor pierde el código**: aumenta **Repeats** (con <kbd>→</kbd> en la lista de protocolos o en Extra Settings) y sube **TimeDelay** (mantén <kbd>↑</kbd> en la pantalla de ataque) para que las tramas no lleguen demasiado seguidas.
- **Un mando PT2262 / DIP no responde**: mantén <kbd>↑</kbd> → **Show Extra** y prueba otro canal de botón en **PT2262Code**, o ajusta **Te** si el oscilador del receptor se desvía de la temporización estándar.
- **Tarda mucho**: el número de códigos crece exponencialmente con el número de bits. Los códigos de 12 bits son rápidos, mientras que las claves más largas pueden tardar un tiempo inviable. Reduce la búsqueda aplicando fuerza bruta solo a los 1–2 bytes desconocidos de tu propio fichero `.sub`.
- **La transmisión está bloqueada**: la frecuencia está fuera del rango permitido. Véase [Frecuencias](/es/subghz/frequencies).

## Páginas relacionadas

- [Sub-GHz Bruteforcer (entrada del App Pack)](/es/apps/pack/subghz_bruteforcer)
- [Sistemas compatibles](/es/subghz/supported-systems): qué protocolos son estáticos
- [Add Manually](/es/subghz/add-manually)
- [Formato de fichero .sub](/es/subghz/file-format)
