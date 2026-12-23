---
title: Sub-GHz Bruteforce
order: 150
original: [https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md, https://github.com/derskythe/flipperzero-subbrute, https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute]
sources: [unleashed-readme, unleashed-src]
---
# Sub-GHz Bruteforce

**Sub-GHz Bruteforce** è un'app di brute-force per codici statici realizzata dal team Unleashed. Scorre i codici possibili di un protocollo a codice fisso e li trasmette uno dopo l'altro. Puoi usare un protocollo preconfigurato dal suo elenco (CAME, NICE, Ansonic, Holtek HT12X, Chamberlain, Linear / Linear Delta 3, UNILARM, SMC5326, PT2260, PT2262), oppure caricare un tuo file `.sub` e scegliere 1 o 2 byte da iterare.

::: warning
Usala solo su apparecchiature di tua proprietà o con un permesso esplicito. Fare brute-force sul cancello o sulla sbarra di qualcun altro è illegale nella maggior parte dei paesi.
:::

::: tip Unleashed
L'app non fa parte dell'immagine del firmware e non è nell'albero dei sorgenti del firmware. Viene distribuita come app esterna (`.fap`) nel pacchetto Base di Unleashed, compilata da [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins). Installa il pacchetto (vedi [App sulla scheda SD](/it/apps/sd-card-apps)) e cercala in `Apps → Sub-GHz → Sub-GHz Bruteforcer`.
:::

## Quando ha senso

- **Solo codici statici (fissi).** Il brute-force funziona solo quando il ricevitore accetta per sempre lo stesso codice, come con i telecomandi CAME 12 bit, Nice Flo 12 bit, in stile Princeton e simili a dip switch. Un ricevitore a codice rolling (KeeLoq, Nice Flor-S, CAME Atomo e altri) non accetta mai un codice indovinato, quindi lì il brute-force è inutile (vedi [Codici rolling](/it/subghz/rolling-codes)).
- **Hai perso il telecomando del tuo dispositivo a codice statico** e non conosci il suo codice, oppure vuoi provare quanto rapidamente il tuo sistema a codice fisso può essere indovinato.

Se hai ancora un telecomando funzionante, è molto più rapido semplicemente [leggerlo](/it/subghz/read).

## Come si usa

### Protocolli preconfigurati

1. Apri `Apps → Sub-GHz → Sub-GHz Bruteforcer`.
2. Scegli un protocollo e una frequenza con <kbd>↑</kbd>/<kbd>↓</kbd> (predefinito `CAME 12bit 433MHz`).
3. Facoltativo: regola quante volte viene ripetuto ogni codice con <kbd>←</kbd>/<kbd>→</kbd> (`1`–`100`; i valori modificati compaiono come `xN` sulla destra).
4. Premi <kbd>OK</kbd> per aprire la schermata di attacco, poi premi di nuovo <kbd>OK</kbd> per avviare la trasmissione. Tieni il Flipper vicino al ricevitore finché non reagisce.

### Un tuo file `.sub`

1. Salva prima un segnale del protocollo statico bersaglio, per esempio con [Read](/it/subghz/read) o
   [Add Manually](/it/subghz/add-manually).
2. In Sub-GHz Bruteforcer, scorri fino a **BF existing dump** in fondo all'elenco e seleziona il tuo file `.sub`.
3. Usa <kbd>←</kbd>/<kbd>→</kbd> per evidenziare il byte che vuoi iterare e premi <kbd>↑</kbd> per passare da **One byte** (256 codici) a **Two bytes** (65.536 codici). Tutti gli altri byte restano come sono nel file.
4. Premi <kbd>OK</kbd> per aprire la schermata di attacco, poi premi <kbd>OK</kbd> per avviare.

## Controlli della schermata di attacco

Mentre l'attacco è **in pausa** (inattivo):

| Pulsante | Azione |
|---|---|
| <kbd>OK</kbd> | **Avvia** la scansione brute-force (mentre è in corso, <kbd>OK</kbd> o <kbd>Back</kbd> la ferma) |
| <kbd>←</kbd> / <kbd>→</kbd> | Sposta il codice corrente di `-1` / `+1` (tieni premuto per saltare di `-50` / `+50`) |
| <kbd>↓</kbd> | **Resend**: ritrasmette manualmente il codice corrente una volta |
| Pressione breve di <kbd>↑</kbd> (`Save`) | Salva il codice corrente come file `.sub` in `/ext/subghz/` |
| **Tieni premuto <kbd>↑</kbd>** | **Apre il menu Extra Settings** per il protocollo corrente |

## Impostazioni extra (tieni premuto <kbd>↑</kbd>) {#extra-settings}

Nella schermata di attacco (mentre non trasmette), **tieni premuto <kbd>↑</kbd>** per aprire il menu **Extra Settings** del protocollo corrente. Il suggerimento a schermo mostra solo `Save` per la pressione breve, quindi tenere premuto <kbd>↑</kbd> è facile da non notare.

All'inizio il menu mostra **TimeDelay** e **Show Extra**. Evidenzia **Show Extra** e premi <kbd>OK</kbd> per rivelare il resto delle impostazioni (restano espanse per il resto della sessione). Modifica qualsiasi valore con <kbd>←</kbd>/<kbd>→</kbd>; premendo <kbd>Back</kbd> le modifiche vengono salvate automaticamente **per protocollo** in `/ext/apps_data/subghz_bruteforcer/bruteforcer.settings`.

| Impostazione | Intervallo / predefinito | Quando appare | Cosa fa |
|---|---|---|---|
| **TimeDelay** | `0`–`255` ms (predefinito `6`) | Sempre | Pausa tra codici trasmessi consecutivi durante una scansione. `0` trasmette senza pause alla massima velocità; valori più alti danno ai ricevitori lenti il tempo di decodificare ogni frame invece di perdere il codice giusto. |
| **Show Extra** | Azione (<kbd>OK</kbd>) | Finché non espanso | Espande il menu per mostrare **Repeats**, **Te** (se supportato) e **PT2262Code** (per PT2262) per la sessione corrente. |
| **Repeats** | `1`–`100` (predefinito `3`–`5` a seconda del protocollo) | Dopo **Show Extra** | Quante volte ogni codice viene inviato a ogni passo. Sincronizzato con <kbd>←</kbd>/<kbd>→</kbd> nell'elenco principale dei protocolli. Valori più alti aiutano i ricevitori ostinati ad attivarsi in modo affidabile, al costo di una scansione più lenta. |
| **Te** | `100`–`600` µs (predefinito del protocollo) | Dopo **Show Extra**, sui protocolli con valore `TE` (Holtek HT12X, UNILARM, SMC5326, PT2260, PT2262 o un file `.sub` caricato con `TE`) | Sovrascrive la durata base dell'impulso del protocollo (`TE`, in microsecondi). Utile quando l'oscillatore di un telecomando deriva rispetto alla temporizzazione standard (comune sui cloni Princeton/PT2262). Salvato per protocollo integrato; per i file `.sub` caricati si applica solo al file corrente. |
| **PT2262Code** | `0001`, `0010`, `0100`, `1000`, `1100`, `0F00`, `00F0`, `F000`, `1001` (predefinito `0001`) | Dopo **Show Extra**, solo sui protocolli **PT2262** a 24 bit | Seleziona il codice pulsante ("apertura") a 4 simboli aggiunto dopo gli 8 dip switch tri-state, permettendo di abbinare il canale del pulsante atteso dal ricevitore. Salvato per singolo slot del protocollo PT2262. |

## Consigli ed errori comuni

- **Frequenza o modulazione sbagliate**: il ricevitore non sente nulla. Controlla prima la banda con il
  [Frequency Analyzer](/it/subghz/frequency-analyzer).
- **Il ricevitore perde il codice**: aumenta **Repeats** (con <kbd>→</kbd> nell'elenco dei protocolli o in Extra Settings) e alza **TimeDelay** (tieni premuto <kbd>↑</kbd> nella schermata di attacco) così che i frame non arrivino troppo ravvicinati.
- **Il telecomando PT2262 / DIP non si attiva**: tieni premuto <kbd>↑</kbd> → **Show Extra** e prova un altro canale pulsante in **PT2262Code**, oppure rifinisci **Te** se l'oscillatore del ricevitore si discosta dalla temporizzazione standard.
- **Va avanti a lungo**: il numero di codici cresce esponenzialmente con il numero di bit. I codici a 12 bit sono
  rapidi, mentre chiavi più lunghe possono richiedere tempi impraticabili. Restringi la ricerca facendo brute-force
  solo sugli 1–2 byte sconosciuti di un tuo file `.sub`.
- **La trasmissione è bloccata**: la frequenza è fuori dall'intervallo consentito. Vedi
  [Frequenze e portata](/it/subghz/frequencies).

## Pagine correlate

- [Sub-GHz Bruteforcer (voce dell'App Pack)](/it/apps/pack/subghz_bruteforcer)
- [Sistemi supportati](/it/subghz/supported-systems): quali protocolli sono statici
- [Add Manually](/it/subghz/add-manually)
- [Formato dei file .sub](/it/subghz/file-format)
