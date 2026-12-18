---
title: Impostazioni del Main Menu
order: 105
original: [https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/settings/main_menu_settings, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/applications/services/loader/loader_menu_config.h, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/system/menu_styles]
sources: [unleashed-src]
---
# Impostazioni del Main Menu

**Main Menu → Settings → Main Menu** ti permette di personalizzare il menu principale del Flipper: cambiare lo
**stile del menu**, scegliere come vengono ridimensionate le icone delle app esterne, **riordinare** o **nascondere**
le voci integrate e **fissare fino a 30 app `.fap` esterne** proprio accanto agli strumenti integrati.

::: tip Unleashed
Il firmware stock ha un menu principale fisso. **Menu Style** si trovava prima in `Settings → Desktop` ed è stato
spostato qui insieme alla modifica completa del layout del menu.
:::

## Panoramica

![Impostazioni di Main Menu con Style, Ext Icon, Reset to default e Add external app](/screens/settings/main_menu.png)

L'intestazione mostra **Main Menu** a sinistra e un suggerimento contestuale a destra (`◄ ►`, `Hold:Reset`, `OK:Add`,
`Hold:Hide`, `Hold:Show`, `Hold:Del`, `OK:Move` oppure `▲▼` mentre sposti una voce).

Le prime tre righe controllano le opzioni globali (separate dall'elenco delle voci da una linea tratteggiata):

| Riga | Valori / azione | Cosa fa |
|---|---|---|
| **Style** | `Default` + gli stili installati | Cambia lo stile visivo del menu principale (plugin `menu_style_*.fal` in `/ext/apps_data/loader/plugins/`). Mostra `Missing` se il file dello stile selezionato è stato eliminato, oppure `Unknown` se la scheda SD non può essere letta. Vedi [Stili del menu principale](/it/apps/menu-styles) |
| **Ext Icon** | `Zoom`, `Smooth`, `Frame`, `10px` | Come l'icona 10×10 di un'app `.fap` fissata viene renderizzata nello slot 14×14 del menu principale (vedi sotto) |
| **Reset to default** | **Tieni premuto <kbd>OK</kbd>** | Ripristina l'ordine predefinito del menu integrato, rende visibili tutte le app integrate, rimuove tutte le app `.fap` esterne fissate e reimposta **Style** su `Default` ed **Ext Icon** su `Zoom`. Una pressione breve di <kbd>OK</kbd> non fa nulla per evitare ripristini accidentali |
| **Add external app** | apre `/ext/apps/` | Sfoglia la scheda microSD e fissa qualsiasi app `.fap` nel menu principale (fino a 30 app fissate) |

Cambia **Style** o **Ext Icon** con <kbd>←</kbd> / <kbd>→</kbd> (oppure premi <kbd>OK</kbd> per passare al valore
successivo).

### Ridimensionamento delle icone delle app esterne (`Ext Icon`)

Le voci integrate del menu principale hanno icone 14×14, mentre i manifest dei `.fap` salvano icone 10×10. **Ext Icon**
sceglie come le icone delle `.fap` fissate vengono ridimensionate quando vengono salvate nella cache del menu principale:

| Modalità | Aspetto |
|---|---|
| `Zoom` | Ridimensionamento nearest-neighbour fino a 14×14 |
| `Smooth` | Ridimensionamento con media d'area fino a 14×14 |
| `Frame` | Icona 10×10 non scalata, centrata dentro una cornice arrotondata da 1 px |
| `10px` | Icona 10×10 non scalata, centrata senza cornice |

## Riordinare, nascondere e fissare app

Sotto `Add external app`, ogni voce del tuo menu principale è elencata in ordine numerato:

![Elenco di Main Menu settings che mostra un'app EXT fissata, un'app integrata visibile, un'app integrata nascosta e Settings bloccato](/screens/settings/main_menu_items.png)

### Indicatori delle righe

| Indicatore | Significato |
|---|---|
| Quadrato pieno (`■`) | L'app integrata è **visibile** nel menu principale |
| Quadrato vuoto (`□`) | L'app integrata è **nascosta** dal menu principale |
| Lucchetto (`🔒`) | **Settings** — può essere spostata in qualsiasi posizione, ma non può essere nascosta così puoi sempre annullare le modifiche |
| `EXT` | App `.fap` esterna fissata da `/ext/apps/` |
| `N/A` | `.fap` fissata che non è stato possibile leggere (spostata, eliminata o problema con la scheda SD); viene mantenuta con nome e icona nella cache finché non la rimuovi o ripristini il file |

### Comandi

| Azione | Come |
|---|---|
| **Riordinare una voce** | Premi <kbd>OK</kbd> su una voce numerata per prenderla (la riga si sposta a destra e l'intestazione mostra `▲▼`). Spostala con <kbd>↑</kbd> / <kbd>↓</kbd>, poi premi <kbd>OK</kbd> per rilasciarla — oppure premi <kbd>Back</kbd> per annullare e rimetterla dov'era |
| **Nascondere / mostrare un'app integrata** | **Tieni premuto <kbd>OK</kbd>** finché la barra di avanzamento non si riempie (una breve vibrazione conferma). Non si applica a `Settings` |
| **Fissare una `.fap` esterna** | Seleziona **Add external app** e premi <kbd>OK</kbd>, poi scegli una `.fap` da `/ext/apps/`. I nuovi fissaggi vengono inseriti alla posizione `1.` così puoi spostarli subito dove vuoi. Scegliere un'app già fissata porta direttamente alla sua voce esistente |
| **Rimuovere un'app esterna fissata** | **Tieni premuto <kbd>OK</kbd>** su una voce `EXT` o `N/A` finché la barra di avanzamento non si riempie |
| **Reset to default** | Seleziona **Reset to default** e **tieni premuto <kbd>OK</kbd>** finché la barra di avanzamento non si riempie (ripristina l'ordine delle voci integrate, le rende tutte visibili, rimuove le app fissate, reimposta `Style` su `Default` ed `Ext Icon` su `Zoom`) |
| **Salvare e applicare** | Premi <kbd>Back</kbd> per uscire da **Main Menu**; le modifiche vengono salvate automaticamente e il menu principale viene ricostruito quando esci da **Settings** |

## Dove viene salvato il layout

| Percorso | Contenuto |
|---|---|
| `/int/.main_menu.settings` | Ordine salvato del menu, flag delle voci nascoste, modalità `Ext Icon`, nomi in cache e icone 14×14 renderizzate per le app `.fap` fissate |
| `/ext/apps_data/loader/plugins/` | Plugin degli stili del menu (`menu_style_*.fal`) |

- Poiché i nomi delle app fissate e le icone 14×14 renderizzate sono salvati nella cache dentro `/int/.main_menu.settings`,
  l'apertura del menu principale resta istantanea senza dover analizzare i file `.fap`. Se un'app viene aggiornata con
  un nuovo nome o una nuova icona, aprire **Settings → Main Menu** ne aggiorna la voce nella cache.
- Qualsiasi nuova app integrata aggiunta da un aggiornamento del firmware viene inserita automaticamente (subito prima
  di `Settings` quando `Settings` è l'ultima voce, oppure alla fine negli altri casi).
- I salvataggi scrivono prima una copia di riserva (`/int/.main_menu.settings.tmp`) e controllano un marcatore `!end`
  così una scrittura interrotta non cancella mai il tuo layout. Se il file del layout dovesse danneggiarsi, l'app
  propone di recuperare ciò che è leggibile oppure di ripristinare il layout predefinito.

## Pagine correlate

- [Impostazioni](/it/start/settings) — elenco completo delle voci del menu Settings
- [Stili del menu principale](/it/apps/menu-styles) — tutti gli stili disponibili (PS4, Wii, DSi, C64, CoverFlow, Grid, 3D, Macintosh…)
- [Desktop](/it/start/desktop) — barra di stato, Quick Settings, Dummy Mode e app preferite
- [App sulla scheda SD (.fap)](/it/apps/sd-card-apps)
