---
title: Pisanje na prazne ključeve
order: 20
original: [https://docs.flipper.net/zero/ibutton/write, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/documentation/iButtonBlanks.md, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/main/ibutton, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/lib/ibutton, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/lib/ibutton/protocols/blanks]
sources: [unleashed-src, unleashed-docs, flipper-docs]
---
# Pisanje iButton ključeva na prazne ključeve

Originalni iButton ključevi imaju tvornički ID koji se ne može mijenjati. Za izradu kopije potreban vam je **prazan ključ (blank)** — ključ s mogućnošću ponovnog upisa čiji se ID može programirati. Flipper Zero ima dva načina pisanja:

- **Write ID** — zapisuje ID (ROM / kôd) na prazan ključ. Ovo je uobičajeno „napravi kopiju mog ključa od portafona“.
- **Full Write on Same Type** — samo za DS1992, DS1996 i DS1971: kopira sadržaj **memorije** na drugi originalni ključ iste vrste (DS1992 → DS1992). Ciljni ključ zadržava vlastiti ID.

## Podržani prazni ključevi

Pogledajte [Ključevi i prazni ključevi](/hr/ibutton/blanks) za potpunu tablicu kompatibilnosti ključeva i praznih ključeva prema komercijalnom modelu praznog ključa.

| Protokol pisanja (u postavkama) | Prazni ključevi | Zapisuje | Napomene |
|---|---|---|---|
| **RW1990.1** | RW1990.1, TM08v2 | ID-ove za DS1990, DS1420 | Invertirani bitovi; automatski prelazi na sporije pisanje u više prolaza (~10 s ili dulje) kod praznih ključeva kojima napon padne tijekom pisanja |
| **RW1990.2** | RW1990.2 | ID-ove za DS1990, DS1420 | Neinvertirana varijanta RW1990 |
| **Arctic Bear** | Arctic Bear | ID-ove za DS1990 (`01`) | Prepoznaje prazan ključ prije pisanja pa ostali prazni ključevi ostaju netaknuti |
| **TM2004** | TM2004 (RW2004) | ID-ove za DS1990, DS1420, DS1992, DS1996, DS1971 i generički 1-Wire | Zapisuje se samo ID, iako prazan ključ ima memoriju |
| **RW057CM** | RW057C+, RW057CM+, RW057CM3, RW057CM4, RW23 | **Cyfral** (svih 5 modela), **Metakom** (RW057CM+, RW057CM3, RW057CM4) | Traje ~3 s; može se ponovno zapisivati bez brisanja |
| **TM01x** | TM01A | DS1990, generički Dallas `(non-specific)`, **Cyfral**, **Metakom** | Cyfral/Metakom zaključava prazan ključ dok se ne izbriše putem **Extra Actions → Erase TM01x** |

Flipper isprobava svaki omogućeni protokol pisanja koji odgovara vašem ključu, pa ga obično ne morate birati ručno.

::: tip Unleashed
- **Settings → Write Blanks** omogućuje uključivanje i isključivanje svakog protokola pisanja (svih 6 zadano su uključeni — ON).
- Zaslon pisanja prikazuje koji se protokol pisanja isprobava, a zaslon uspjeha navodi protokol koji je prihvatio zapis (primjerice *Written to TM2004!*).
- **Cyfral i Metakom** mogu se zapisivati na prazne ključeve **RW057CM** (s mogućnošću ponovnog upisa) i **TM01x** (moguće ih je izbrisati putem **Extra Actions → Erase TM01x**).
- Podržani su i prazni ključevi **Arctic Bear** (za DS1990) te pisanje na **TM01x** za generičke Dallas `(non-specific)` ključeve.
:::

::: warning Nemojte pisati Cyfral / Metakom na RW1990.1 ili TM08v2
Nemojte prislanjati prazan ključ RW1990.1 ili TM08v2 tijekom pisanja ključa Cyfral ili Metakom. On ne može slati Cyfral/Metakom kodove, pa pisanje nikada neće uspjeti — a budući da RW057CM koristi naredbe pisanja za RW1990.1, ID već pohranjen na praznom ključu može biti prepisan.
:::

::: warning TM01x (TM01A) se zaključava nakon Cyfrala / Metakoma — izbrišite ga za ponovnu upotrebu
Za Cyfral i Metakom prazan ključ TM01x se zapisuje, ponovno očitava i uspoređuje, a zatim **zaključava** (finalizira) u način rada Cyfral ili Metakom. Dok je zaključan, radi kao ključ, ali se više ne odaziva kao 1-Wire uređaj i ne može se ponovno zapisati dok ga ne otključate putem `iButton → Extra Actions → Erase TM01x`. Ako provjera ne uspije, prazan ključ se ne zaključava i ostaje dostupan za pisanje. Dallas ID zapisan na TM01x ne zaključava ga.

Metakom ključevi s neispravnom parnošću odbijaju se (*Invalid Metakom key: odd parity in byte N*).
:::

## Write ID

1. Otvorite ključ: `Saved` → ključ → **Write ID** (ili **More → Write ID** nakon čitanja).

   ![Izbornik spremljenog ključa s opcijama Emulate, Write ID, Edit i Rename](/screens/ibutton/saved_menu.png)

2. Zaslon prikazuje **Writing ID**, `[Protocol]`, naziv ključa (ili *Unsaved Key*) i u zagradama protokol pisanja koji se isprobava — npr. `(RW1990.1)`.

   ![Zaslon Writing ID s protokolom [DS1990], nazivom ključa i praznim ključem koji se isprobava, (RW1990.1)](/screens/ibutton/write.png)

3. Prislonite prazan ključ na **ravni dio** kontakta (lijevi pin za podatke + srednja masa), baš kao pri čitanju. Držite mirno.
4. Flipper isprobava svaki omogućeni protokol pisanja koji može nositi taj ključ i provjerava rezultat.
5. **Written to RW1990.2!** (ili *Successfully written!*) — gotovo. Zaslon prikazuje naziv protokola pisanja, a ne nužno komercijalni model praznog ključa.
6. Odmaknite prazan ključ i očitajte ga putem `iButton → Read` kako biste potvrdili da prikazuje isti ID ili kôd.

Ako pisanje ne uspije, Flipper ne prikazuje pogrešku i ostaje na zaslonu **Writing ID**. Ako se ništa ne dogodi oko 30 sekundi, pritisnite <kbd>Back</kbd> i provjerite je li prazan ključ naveden u [Ključevi i prazni ključevi](/hr/ibutton/blanks), je li njegov protokol pisanja uključen (ON) u postavkama te (za TM01A) da prazan ključ nije zaključan.

## Brisanje zaključanog praznog ključa TM01x (TM01A) {#erase-tm01x}

Prazan ključ TM01A zaključan kao Cyfral ili Metakom mora se izbrisati prije pisanja drugog ključa na njega:

1. Otvorite `Main Menu → iButton → Extra Actions → Erase TM01x`.
2. Prislonite prazan ključ na **ravni dio** kontakta i držite mirno dok se ne pojavi **Successfully erased!**.
3. Zapišite novi ključ pomoću **Write ID**. Izbrisani TM01A prihvaća bilo koji ključ naveden za njega u [Ključevi i prazni ključevi](/hr/ibutton/blanks) (DS1990, generički Dallas, Cyfral ili Metakom).

Ostale poruke na zaslonu brisanja:

- **Nothing to Erase** (*This key already answers as Dallas*) — prazan ključ nije zaključan; zapišite ga izravno.
- **Cannot Erase** — loš kontakt, nije prazan ključ TM01x ili se prazan ključ nije otključao; pritisnite <kbd>Back</kbd>, ponovno otvorite **Erase TM01x** i pokušajte opet.
- **Erase TM01x missing. Update the SD resources** — ponovno instalirajte firmver s umetnutom SD karticom kako bi se dodatak instalirao.

## Full Write on Same Type

1. `Saved` → ključ DS1992 / DS1996 / DS1971 → **Full Write on Same Type**.
2. Zaslon prikazuje **Full Writing**. Prislonite originalni ključ **istog** modela (npr. DS1992 → DS1992).
3. Memorija se zapisuje; ciljni ključ zadržava vlastiti ID. Flipper ne provjerava ciljni model, stoga se pobrinite da se podudara. Ovaj način ne koristi postavke **Write Blanks**.

## Settings → Write Blanks

`Main Menu → iButton → Settings → Write Blanks` navodi **RW1990.1**, **RW1990.2**, **Arctic Bear**, **TM2004**, **RW057CM** i **TM01x** sa stanjem **ON**/**OFF** (svi su zadano ON). Prebacujte pomoću <kbd>OK</kbd>/<kbd>←</kbd>/<kbd>→</kbd>; postavka se sprema pri izlasku u `/ext/ibutton/.ibutton.settings`. CLI naredba `ikey write` koristi istu postavku.

Ako znate koji prazan ključ imate, ostavljanjem samo njegova protokola pisanja na ON možete ubrzati pisanje i izbjeći slanje naredbi namijenjenih drugim praznim ključevima. Ponovno uključite ostale prije upotrebe drukčijeg praznog ključa.

Ako stranica javi *Settings page missing. Update the SD resources*, ponovno instalirajte firmver s umetnutom SD karticom.

## Pogreške

| Zaslon | Značenje |
|---|---|
| **Cannot Write** — *No blanks enabled. Enable one in Settings* | Svi protokoli pisanja praznih ključeva su isključeni (OFF) |
| **Cannot Write** — *No enabled blank can write this key* | Npr. omogućen je samo RW1990 za ključ Metakom |
| **Cannot Write** — *This key cannot be written* (ili razlog protokola, npr. neparnost) | Podaci ključa nisu valjani za pisanje |
| Zaslon pisanja ostaje otvoren, LED treperi | Nijedan odgovarajući prazan ključ još nije uspio — provjerite kontakt, model praznog ključa, postavke Write Blanks ili je li TM01A zaključan |

## Rješavanje problema

- **Kontakt.** Središte praznog ključa mora dodirivati pin za podatke, a njegov rub pin za masu.
- **Sporo pisanje.** Pisanje RW057CM traje oko 3 sekunde; neki prazni ključevi RW1990.1 / TM08v2 automatski prelaze na sporije pisanje u više prolaza koje traje oko 10 sekundi ili dulje — nastavite mirno držati prazan ključ.
- **Nepoznata vrsta praznog ključa.** Provjerite [Ključevi i prazni ključevi](/hr/ibutton/blanks) i uvjerite se da je odgovarajući protokol uključen (ON). Neki jeftini prazni ključevi pripadaju vrstama koje Flipper ne može programirati.
- **„Success“, ali čitač odbija kopiju.** Neki čitači filtriraju prazne ključeve (provjeravaju ponašanje praznog ključa za pisanje) — tu Flipper ne može ništa učiniti.
- **Zaključani TM01x / TM01A.** TM01A zapisan kao Cyfral ili Metakom zaključan je i mora se otključati putem `iButton → Extra Actions → Erase TM01x` prije nego što se može ponovno zapisati.

## Povezano

- [Ključevi i prazni ključevi](/hr/ibutton/blanks) · [Čitanje](/hr/ibutton/read) · [Protokoli](/hr/ibutton/protocols) · [Ručno dodavanje](/hr/ibutton/add-manually)
