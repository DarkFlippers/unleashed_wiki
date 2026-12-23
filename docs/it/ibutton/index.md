---
title: iButton
original: [https://docs.flipper.net/zero/ibutton, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/documentation/iButtonBlanks.md, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/main/ibutton, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/lib/ibutton]
sources: [unleashed-src, unleashed-docs, flipper-docs, unleashed-readme]
---
# iButton

Una chiave iButton ("touch memory", nei paesi della CSI spesso chiamata *таблетка*, "pastiglia") è una chiave
racchiusa in un piccolo involucro d'acciaio che si legge appoggiandola a un lettore. La maggior parte parla il
protocollo Dallas **1-Wire**; i citofoni usano anche chiavi **Cyfral** e **Metakom**. Flipper Zero è in grado di
leggere, salvare, emulare e scrivere queste chiavi.

## Hardware

Il modulo iButton è una piazzola di contatto con tre pogo pin a molla montati sul PCB iButton.

- I due pin esterni sono i dati (collegati al **pin GPIO 17**), quello centrale è la **massa**.
- **Lettura / scrittura di una chiave**: la chiave tocca la **parte piatta** della piazzola — pin dati di sinistra +
  pin di massa centrale.
- **Emulazione verso un lettore**: la **parte sporgente** della piazzola tocca il lettore — pin dati di destra +
  massa centrale.
- Se la massa non riesce a raggiungere la corona del lettore, usa due fili: GPIO **17** (dati) e GPIO **8, 11 o 18**
  (massa).

## Menu principale

`Main Menu → iButton`:

![Il menu iButton con Read, Saved, Add Manually, Extra Actions e Settings](/screens/ibutton/menu.png)

| Voce | Funzione | Pagina |
|---|---|---|
| **Read** | Rileva il tipo di chiave e legge il suo ID (e la memoria per DS1992/1996/1971) | [Lettura](/it/ibutton/read) |
| **Saved** | Sfoglia `/ext/ibutton/` — emulare, scrivere, modificare, rinominare, eliminare | [Lettura](/it/ibutton/read), [Scrittura](/it/ibutton/write) |
| **Add Manually** | Crea una chiave da protocollo + ID esadecimale | [Aggiunta manuale](/it/ibutton/add-manually) |
| **Extra Actions** | **Erase TM01x** — sblocca una vergine TM01x/TM01A bloccata come Cyfral o Metakom | [Scrittura](/it/ibutton/write), [Chiavi e chiavi vergini](/it/ibutton/blanks) |
| **Settings** | **Write Blanks** — quali protocolli di scrittura su vergini può usare una scrittura | [Scrittura](/it/ibutton/write), [Chiavi e chiavi vergini](/it/ibutton/blanks) |

::: tip Unleashed
Rispetto alla documentazione ufficiale, Unleashed aggiunge una pagina **Settings → Write Blanks** (`RW1990.1`,
`RW1990.2`, `Arctic Bear`, `TM2004`, `RW057CM`, `TM01x`), mostra quale protocollo di scrittura viene tentato e quale è
andato a buon fine, scrive chiavi **Cyfral e Metakom** su vergini **RW057CM** e **TM01x**, sblocca vergini
**TM01x/TM01A** bloccate tramite **Extra Actions → Erase TM01x**, scrive chiavi Dallas generiche su **TM01x**, supporta
**Arctic Bear** e **DS1420**, gestisce vergini lente a basso consumo **RW1990.1/TM08v2** e legge chiavi Dallas che non
rispondono a Search ROM. Il ReadMe elenca anche un plugin iButton Fuzzer.
:::

## Pagine di questa sezione

- [Lettura delle chiavi](/it/ibutton/read) — leggere, salvare, emulare, errori di CRC.
- [Scrittura su chiavi vergini](/it/ibutton/write) — RW1990, Arctic Bear, TM2004, RW057CM, TM01x; Write ID, Full Write, Erase TM01x.
- [Chiavi e chiavi vergini](/it/ibutton/blanks) — quale tipo di chiave si può scrivere su quale modello di vergine e come cancellare TM01A.
- [Aggiunta manuale](/it/ibutton/add-manually) — creare chiavi a partire da un ID.
- [Protocolli supportati](/it/ibutton/protocols) — Dallas DS1990/1992/1996/1971/1420, 1-Wire generico, Cyfral,
  Metakom.
- [Fuzzer](/it/ibutton/fuzzer) — cosa fornisce il firmware per l'app iButton Fuzzer.
- [Formato dei file](/it/ibutton/file-format) — i file `.ibtn`.

## File

| Percorso | Contenuto |
|---|---|
| `/ext/ibutton/*.ibtn` | Chiavi salvate (prefisso di nome predefinito `iBtn`) |
| `/ext/ibutton/.ibutton.settings` | Impostazione Write Blanks |

::: warning
Copia ed emula soltanto chiavi di tua proprietà o che sei autorizzato a testare.
:::
