---
title: Scrittura su chiavi vergini
order: 20
original: [https://docs.flipper.net/zero/ibutton/write, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/documentation/iButtonBlanks.md, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/main/ibutton, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/lib/ibutton, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/lib/ibutton/protocols/blanks]
sources: [unleashed-src, unleashed-docs, flipper-docs]
---
# Scrivere chiavi iButton su vergini

Le chiavi iButton originali hanno un ID di fabbrica che non può essere modificato. Per copiarne una serve una
**vergine** (*blank*) — una chiave riscrivibile il cui ID può essere programmato. Flipper Zero offre due modalità di
scrittura:

- **Write ID** — scrive l'ID (ROM / codice) su una vergine. È il classico "fammi una copia della chiave del citofono".
- **Full Write on Same Type** — solo per DS1992, DS1996 e DS1971: copia il contenuto della **memoria** su un'altra
  chiave autentica dello stesso tipo (DS1992 → DS1992). La chiave di destinazione conserva il proprio ID.

## Vergini supportate

Vedi [Chiavi e chiavi vergini](/it/ibutton/blanks) per la tabella completa di compatibilità tra chiavi e modelli commerciali di vergini.

| Protocollo di scrittura (in Settings) | Vergini | Scrive | Note |
|---|---|---|---|
| **RW1990.1** | RW1990.1, TM08v2 | ID di DS1990, DS1420 | Bit invertiti; passa automaticamente a una scrittura multi-passaggio più lenta (~10 s o più) sulle vergini che subiscono cali di tensione durante la scrittura |
| **RW1990.2** | RW1990.2 | ID di DS1990, DS1420 | Variante RW1990 non invertita |
| **Arctic Bear** | Arctic Bear | ID di DS1990 (`01`) | Identifica la vergine prima di scrivere così da non alterare altre vergini |
| **TM2004** | TM2004 (RW2004) | ID di DS1990, DS1420, DS1992, DS1996, DS1971 e 1-Wire generico | Viene scritto solo l'ID, anche se la vergine ha memoria |
| **RW057CM** | RW057C+, RW057CM+, RW057CM3, RW057CM4, RW23 | **Cyfral** (tutti e 5 i modelli), **Metakom** (RW057CM+, RW057CM3, RW057CM4) | Richiede ~3 s; riscrivibile senza cancellazione |
| **TM01x** | TM01A | DS1990, Dallas generico `(non-specific)`, **Cyfral**, **Metakom** | Cyfral/Metakom blocca la vergine finché non viene cancellata con **Extra Actions → Erase TM01x** |

Il Flipper prova ogni protocollo di scrittura abilitato adatto alla tua chiave, quindi di solito non è necessario sceglierne uno a mano.

::: tip Unleashed
- **Settings → Write Blanks** permette di attivare e disattivare ogni protocollo di scrittura (tutti e 6 sono su ON per impostazione predefinita).
- La schermata di scrittura mostra quale protocollo di scrittura viene tentato, e la schermata di successo indica il protocollo che ha funzionato (per esempio *Written to TM2004!*).
- **Cyfral e Metakom** possono essere scritti su vergini **RW057CM** (riscrivibili) e **TM01x** (cancellabili tramite **Extra Actions → Erase TM01x**).
- Sono supportate anche le vergini **Arctic Bear** (per DS1990) e la scrittura **TM01x** per chiavi Dallas generiche `(non-specific)`.
:::

::: warning Non scrivere Cyfral / Metakom su RW1990.1 o TM08v2
Non appoggiare una vergine RW1990.1 o TM08v2 durante una scrittura Cyfral o Metakom. Non può trasmettere codici Cyfral/Metakom, quindi la scrittura non riesce mai — e poiché RW057CM usa i comandi di scrittura di RW1990.1, l'ID già memorizzato sulla vergine può essere sovrascritto.
:::

::: warning TM01x (TM01A) si blocca dopo Cyfral / Metakom — cancellala per riutilizzarla
Per Cyfral e Metakom, la vergine TM01x viene scritta, riletta e confrontata, e poi **bloccata** (finalizzata) in modalità Cyfral o Metakom. Finché è bloccata, funziona come chiave ma non risponde più a 1-Wire e non può essere riscritta finché non la sblocchi con `iButton → Extra Actions → Erase TM01x`. Se la verifica fallisce, la vergine non viene bloccata e resta scrivibile. Un ID Dallas scritto su una TM01x non la blocca.

Le chiavi Metakom con parità errata vengono rifiutate (*Invalid Metakom key: odd parity in byte N*).
:::

## Write ID

1. Apri la chiave: `Saved` → chiave → **Write ID** (oppure **More → Write ID** dopo la lettura).

   ![Menu della chiave salvata con Emulate, Write ID, Edit e Rename](/screens/ibutton/saved_menu.png)

2. Lo schermo mostra **Writing ID**, `[Protocol]`, il nome della chiave (o *Unsaved Key*) e, tra parentesi, il
   protocollo di scrittura in prova — per esempio `(RW1990.1)`.

   ![Schermata Writing ID con il protocollo [DS1990], il nome della chiave e la vergine in prova, (RW1990.1)](/screens/ibutton/write.png)

3. Appoggia la vergine alla **parte piatta** della piazzola (pin dati di sinistra + massa centrale), come in lettura.
   Tienila ferma.
4. Il Flipper prova ogni protocollo di scrittura abilitato adatto a questa chiave e verifica il risultato.
5. **Written to RW1990.2!** (oppure *Successfully written!*) — operazione completata. Lo schermo mostra il nome del protocollo di scrittura, non necessariamente il modello commerciale della vergine.
6. Solleva la vergine e leggila con `iButton → Read` per confermare che mostri lo stesso ID o codice.

Se la scrittura fallisce, il Flipper non mostra errori e rimane su **Writing ID**. Se non accade nulla per circa 30 secondi, premi <kbd>Back</kbd> e verifica che la vergine sia elencata in [Chiavi e chiavi vergini](/it/ibutton/blanks), che il suo protocollo di scrittura sia su ON in Settings e (per TM01A) che la vergine non sia bloccata.

## Cancellare una vergine TM01x (TM01A) bloccata {#erase-tm01x}

Una vergine TM01A bloccata come Cyfral o Metakom va cancellata prima di scrivervi un'altra chiave:

1. Vai su `Main Menu → iButton → Extra Actions → Erase TM01x`.
2. Appoggia la vergine alla **parte piatta** della piazzola e tienila ferma finché non compare **Successfully erased!**.
3. Scrivi la nuova chiave con **Write ID**. Una TM01A cancellata accetta qualsiasi chiave elencata per essa in [Chiavi e chiavi vergini](/it/ibutton/blanks) (DS1990, Dallas generico, Cyfral o Metakom).

Altri messaggi sulla schermata di cancellazione:

- **Nothing to Erase** (*This key already answers as Dallas*) — la vergine non è bloccata; scrivila direttamente.
- **Cannot Erase** — contatto scarso, non è una vergine TM01x oppure la vergine non si è sbloccata; premi <kbd>Back</kbd>, riapri **Erase TM01x** e riprova.
- **Erase TM01x missing. Update the SD resources** — reinstalla il firmware con la scheda SD inserita in modo da installare il plugin.

## Full Write on Same Type

1. `Saved` → chiave DS1992 / DS1996 / DS1971 → **Full Write on Same Type**.
2. Lo schermo mostra **Full Writing**. Appoggia una chiave autentica dello **stesso** modello (per esempio DS1992 → DS1992).
3. La memoria viene scritta; l'ID della chiave di destinazione resta il suo. Il Flipper non controlla il modello di destinazione, quindi assicurati che corrisponda. Questa modalità non usa le impostazioni **Write Blanks**.

## Settings → Write Blanks

`Main Menu → iButton → Settings → Write Blanks` elenca **RW1990.1**, **RW1990.2**, **Arctic Bear**, **TM2004**, **RW057CM** e **TM01x** con **ON**/**OFF** (tutti su ON per impostazione predefinita). Si commutano con <kbd>OK</kbd>/<kbd>←</kbd>/<kbd>→</kbd>; l'impostazione viene salvata all'uscita in `/ext/ibutton/.ibutton.settings`. Il comando CLI `ikey write` usa la stessa impostazione.

Se sai quale vergine hai, lasciare su ON solo il suo protocollo di scrittura può velocizzare la scrittura ed evitare di inviare comandi pensati per altre vergini. Riattiva gli altri prima di usare una vergine diversa.

Se la pagina segnala *Settings page missing. Update the SD resources*, reinstalla il firmware con la scheda SD inserita.

## Errori

| Schermata | Significato |
|---|---|
| **Cannot Write** — *No blanks enabled. Enable one in Settings* | Tutti i protocolli di scrittura sono su OFF |
| **Cannot Write** — *No enabled blank can write this key* | Per esempio solo RW1990 abilitata per una chiave Metakom |
| **Cannot Write** — *This key cannot be written* (o il motivo del protocollo, es. parità dispari) | I dati della chiave non sono validi per la scrittura |
| La schermata di scrittura resta attiva, il LED lampeggia | Nessuna vergine compatibile è ancora riuscita — controlla contatto, modello di vergine, impostazioni Write Blanks o se una TM01A è bloccata |

## Risoluzione dei problemi

- **Contatto.** Il centro della vergine deve toccare il pin dati e la sua corona il pin di massa.
- **Scrittura lenta.** Le scritture RW057CM richiedono circa 3 secondi; alcune vergini RW1990.1 / TM08v2 passano automaticamente a una scrittura multi-passaggio più lenta che impiega circa 10 secondi o più — continua a tenere ferma la vergine.
- **Tipo di vergine sconosciuto.** Controlla [Chiavi e chiavi vergini](/it/ibutton/blanks) e assicurati che il protocollo corrispondente sia su ON. Alcune vergini economiche sono di tipi che il Flipper non riesce a programmare.
- **"Successo" ma il lettore rifiuta la copia.** Alcuni lettori filtrano le vergini (ne riconoscono il comportamento) — su questo il Flipper non può fare nulla.
- **TM01x / TM01A bloccata.** Una TM01A scritta come Cyfral o Metakom è bloccata e deve essere sbloccata con `iButton → Extra Actions → Erase TM01x` prima di poterla riscrivere.

## Pagine correlate

- [Chiavi e chiavi vergini](/it/ibutton/blanks) · [Lettura](/it/ibutton/read) · [Protocolli](/it/ibutton/protocols) · [Aggiunta manuale](/it/ibutton/add-manually)
