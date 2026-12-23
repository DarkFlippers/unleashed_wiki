---
title: Chiavi e chiavi vergini
order: 25
original: [https://github.com/DarkFlippers/unleashed-firmware/blob/dev/documentation/iButtonBlanks.md, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/lib/ibutton/protocols/blanks]
sources: [unleashed-docs, unleashed-src]
---
# iButton: quale chiave si può scrivere su quale vergine

Una chiave iButton (chiave per citofono o porta) apre una serratura inviando il proprio ID o codice. Il Flipper può copiare quell'ID o codice su una **vergine** (*blank*) — una chiave riscrivibile venduta per fare copie. Ogni vergine funziona solo con determinati tipi di chiave, quindi consulta la tabella prima di comprarne o scriverne una.

## Termini usati qui

- **Tipo di chiave**: il genere di chiave che stai copiando — Dallas, Cyfral o Metakom. Il Flipper lo mostra dopo `iButton → Read`, per esempio `Dallas DS1990`. Le chiavi Dallas meno comuni appaiono come `Dallas (non-specific)`.
- **Family code**: i primi due caratteri di un ID Dallas. Indicano il modello della chiave: un ID che inizia con `01` è una DS1990.
- **Vergine**: la chiave su cui scrivi. Chiedi il modello al venditore, perché raramente è stampato sulla chiave.
- **Protocollo di scrittura**: il metodo usato dal Flipper per scrivere una vergine. Uno stesso protocollo può funzionare per diversi modelli di vergine. Il Flipper trova da solo quello giusto, quindi questo nome ti serve solo per le [impostazioni](#turn-write-protocols-on-and-off).

## Chiavi e chiavi vergini {#keys-and-blanks}

Trova il tipo della tua chiave a sinistra. Qualunque vergine elencata per essa andrà bene. Controlla il nome completo del modello prima di acquistare: `RW057C+` e `RW057CM+`, per esempio, sono vergini diverse.

Se una cella ha più righe, la vergine e il protocollo di scrittura sulla stessa riga vanno insieme.

| La tua chiave | Vergini che puoi usare | Protocollo di scrittura | Note |
|---|---|---|---|
| Cyfral | RW057C+, RW057CM+, RW057CM3, RW057CM4, RW23 | RW057CM | |
| Cyfral | TM01A | TM01x | [Bloccata dopo la scrittura](#tm01a) |
| Metakom | RW057CM+, RW057CM3, RW057CM4 | RW057CM | |
| Metakom | TM01A | TM01x | [Bloccata dopo la scrittura](#tm01a) |
| DS1990 (family code `01`) | Arctic Bear<br>RW1990.1, TM08v2<br>RW1990.2<br>TM01A<br>TM2004 (RW2004) | Arctic Bear<br>RW1990.1<br>RW1990.2<br>TM01x<br>TM2004 | La chiave Dallas più diffusa |
| DS1420 (family code `81`) | RW1990.1, TM08v2<br>RW1990.2<br>TM2004 (RW2004) | RW1990.1<br>RW1990.2<br>TM2004 | |
| DS1971 (`14`), DS1992 (`08`), DS1996 (`0C`) | TM2004 (RW2004) | TM2004 | [Viene copiato solo l'ID](#keys-with-memory) |
| Altre chiavi Dallas, mostrate come `(non-specific)`, per esempio DS1994 (`04`) | TM01A<br>TM2004 (RW2004) | TM01x<br>TM2004 | Viene copiato solo l'ID |

::: warning
Non provare a scrivere una chiave Cyfral o Metakom su una vergine RW1990.1 o TM08v2. Non può inviare questi codici: la scrittura non riesce mai e l'ID già memorizzato sulla vergine può venire sovrascritto.
:::

## Come scrivere una vergine

1. Leggi la tua chiave con `iButton → Read`, premi **More** e scegli **Save**. Con una chiave salvata potrai riprovare se la copia non funziona.
2. Aprila in `iButton → Saved` e scegli **Write ID**.
3. Appoggia la vergine ai contatti iButton del Flipper. Tienila ferma fino alla schermata di successo, che mostra il nome del **protocollo di scrittura**, non del modello della vergine.
4. Solleva la vergine, poi leggila con `iButton → Read`. Dovrebbe mostrare lo stesso ID o codice.

Se la scrittura fallisce, il Flipper non mostra alcun errore: resta su **Writing ID** e continua a provare. Se non succede nulla per circa 30 secondi, premi <kbd>Back</kbd> e verifica che:

- la vergine sia elencata per la tua chiave nella tabella;
- il suo protocollo di scrittura sia [attivo](#turn-write-protocols-on-and-off);
- la vergine non sia una [TM01A bloccata](#tm01a).

## Attivare e disattivare i protocolli di scrittura {#turn-write-protocols-on-and-off}

Ogni protocollo di scrittura ha un interruttore **ON**/**OFF** in `iButton → Settings → Write Blanks`. Sono tutti attivi per impostazione predefinita, e la maggior parte degli utenti può lasciarli così. Il Flipper prova uno dopo l'altro quelli adatti alla tua chiave.

Se sai quale vergine hai, puoi lasciare attivo solo il suo protocollo. In questo modo la scrittura può risultare più rapida e la vergine non riceve comandi pensati per altri tipi. Riattiva gli altri prima di usare una vergine diversa.

Se il Flipper mostra `No enabled blank can write this key` o `No blanks enabled`, attiva un protocollo elencato per la tua chiave nella tabella.

## Note sulle vergini

### TM01A {#tm01a}

**Perché va cancellata.** Una scrittura Cyfral o Metakom blocca la vergine. Funziona come chiave, ma non può più essere riscritta. Cancellala prima se vuoi metterci un'altra chiave, oppure se hai scritto quella sbagliata. Una scrittura Dallas non la blocca, quindi non c'è nulla da cancellare.

**Come cancellarla:**

1. Apri `iButton → Extra Actions → Erase TM01x`.
2. Appoggia la vergine ai contatti iButton del Flipper. Tienila ferma fino a `Successfully erased!`.
3. Scrivi la nuova chiave con **Write ID**. Una vergine cancellata accetta qualsiasi chiave elencata per la TM01A nella [tabella](#keys-and-blanks).

Se compare un altro messaggio:

- **Nothing to Erase**: la vergine non è bloccata. Puoi scriverla subito.
- **Cannot Erase**: la vergine non era appoggiata bene oppure non è una TM01x. Premi <kbd>Back</kbd>, riapri **Erase TM01x** e riprova.

### Vergini con il protocollo RW057CM

- Una scrittura richiede circa 3 secondi.
- Possono essere riscritte senza cancellazione.

### RW1990.1 e TM08v2

- Alcune di queste vergini richiedono una scrittura più lenta, che impiega circa 10 secondi e a volte di più. Il Flipper vi passa automaticamente. Continua a tenere ferma la vergine.

## Chiavi con memoria {#keys-with-memory}

DS1971, DS1992 e DS1996 memorizzano dati oltre al proprio ID. Il menu della chiave ha due azioni di scrittura per loro, e nessuna crea una copia completa:

- **Write ID** copia solo l'ID, su una vergine TM2004 (RW2004).
- **Full Write on Same Type** copia solo la memoria, su un'altra chiave dello stesso modello, per esempio da una DS1992 a un'altra DS1992. Quella chiave conserva il proprio ID. Il Flipper non controlla il modello, quindi assicurati che corrisponda. Le impostazioni **Write Blanks** qui non si applicano.

## Pagine correlate

- [Scrittura su chiavi vergini](/it/ibutton/write) · [Protocolli supportati](/it/ibutton/protocols) · [Lettura delle chiavi](/it/ibutton/read)
