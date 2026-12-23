---
title: Ključevi i prazni ključevi
order: 25
original: [https://github.com/DarkFlippers/unleashed-firmware/blob/dev/documentation/iButtonBlanks.md, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/lib/ibutton/protocols/blanks]
sources: [unleashed-docs, unleashed-src]
---
# iButton: Koji se ključ može zapisati na koji prazan ključ

iButton ključ (portafonski ili ključ za vrata) otvara bravu slanjem svog ID-a ili koda. Flipper može kopirati taj ID ili kôd na **prazan ključ (blank)** — ključ s mogućnošću ponovnog upisa koji se prodaje za izradu kopija. Prazan ključ radi samo s određenim vrstama ključeva, stoga provjerite tablicu prije kupnje ili pisanja.

## Pojmovi koji se ovdje koriste

- **Vrsta ključa**: tip ključa koji kopirate — Dallas, Cyfral ili Metakom. Flipper ga prikazuje nakon `iButton → Read`, primjerice `Dallas DS1990`. Rjeđi Dallas ključevi prikazuju se kao `Dallas (non-specific)`.
- **Obiteljski kôd**: prva dva znaka Dallas ID-a. Pokazuju model ključa: ID koji počinje s `01` jest DS1990.
- **Prazan ključ (blank)**: ključ na koji zapisujete. Pitajte prodavača za točan model jer je rijetko otisnut na samom ključu.
- **Protokol pisanja**: metoda kojom Flipper zapisuje prazan ključ. Jedan protokol može raditi za više modela praznih ključeva. Flipper sam pronalazi odgovarajući protokol, pa vam je ovaj naziv potreban samo za [postavke](#turn-write-protocols-on-and-off).

## Ključevi i prazni ključevi {#keys-and-blanks}

Pronađite svoju vrstu ključa na lijevoj strani. Bilo koji navedeni prazan ključ će odgovarati. Prije kupnje provjerite puni naziv modela: `RW057C+` i `RW057CM+`, primjerice, različiti su prazni ključevi.

Ako ćelija ima više redaka, prazan ključ i protokol pisanja u istom retku pripadaju zajedno.

| Vaš ključ | Prazni ključevi koje možete koristiti | Protokol pisanja | Napomene |
|---|---|---|---|
| Cyfral | RW057C+, RW057CM+, RW057CM3, RW057CM4, RW23 | RW057CM | |
| Cyfral | TM01A | TM01x | [Zaključan nakon pisanja](#tm01a) |
| Metakom | RW057CM+, RW057CM3, RW057CM4 | RW057CM | |
| Metakom | TM01A | TM01x | [Zaključan nakon pisanja](#tm01a) |
| DS1990 (obiteljski kôd `01`) | Arctic Bear<br>RW1990.1, TM08v2<br>RW1990.2<br>TM01A<br>TM2004 (RW2004) | Arctic Bear<br>RW1990.1<br>RW1990.2<br>TM01x<br>TM2004 | Najčešći Dallas ključ |
| DS1420 (obiteljski kôd `81`) | RW1990.1, TM08v2<br>RW1990.2<br>TM2004 (RW2004) | RW1990.1<br>RW1990.2<br>TM2004 | |
| DS1971 (`14`), DS1992 (`08`), DS1996 (`0C`) | TM2004 (RW2004) | TM2004 | [Kopira se samo ID](#keys-with-memory) |
| Ostali Dallas ključevi, prikazani kao `(non-specific)`, npr. DS1994 (`04`) | TM01A<br>TM2004 (RW2004) | TM01x<br>TM2004 | Kopira se samo ID |

::: warning
Nemojte pokušavati zapisati Cyfral ili Metakom ključ na prazan ključ RW1990.1 ili TM08v2. On ne može slati te kodove: pisanje nikada neće uspjeti, a ID pohranjen na praznom ključu može biti prepisan.
:::

## Kako zapisati prazan ključ

1. Očitajte svoj ključ putem `iButton → Read`, pritisnite **More** i odaberite **Save**. Sa spremljenim ključem možete pokušati ponovno ako kopija ne proradi.
2. Otvorite ga u `iButton → Saved` i odaberite **Write ID**.
3. Prislonite prazan ključ na iButton kontakte Flippera. Držite ga mirno dok se ne prikaže zaslon uspjeha koji pokazuje naziv **protokola pisanja**, a ne modela praznog ključa.
4. Odmaknite prazan ključ, zatim ga očitajte putem `iButton → Read`. Trebao bi prikazati isti ID ili kôd.

Ako pisanje ne uspije, Flipper ne prikazuje pogrešku: ostaje na zaslonu **Writing ID** i nastavlja pokušavati. Ako se ništa ne dogodi oko 30 sekundi, pritisnite <kbd>Back</kbd> i provjerite:

- je li prazan ključ naveden za vaš ključ u tablici;
- je li njegov protokol pisanja [uključen](#turn-write-protocols-on-and-off);
- da prazan ključ nije [zaključani TM01A](#tm01a).

## Uključivanje i isključivanje protokola pisanja {#turn-write-protocols-on-and-off}

Svaki protokol pisanja ima prekidač **ON**/**OFF** u `iButton → Settings → Write Blanks`. Svi su zadano uključeni i većina korisnika može ih ostaviti uključenima. Flipper isprobava jedan po jedan protokole koji odgovaraju vašem ključu.

Ako znate koji prazan ključ imate, možete ostaviti uključenim samo njegov protokol. Pisanje tada može biti brže, a prazan ključ ne prima naredbe namijenjene drugim vrstama. Ponovno uključite ostale protokole prije nego što upotrijebite drukčiji prazan ključ.

Ako Flipper prikaže `No enabled blank can write this key` ili `No blanks enabled`, uključite protokol naveden za vaš ključ u tablici.

## Napomene o praznim ključevima

### TM01A {#tm01a}

**Zašto ga treba brisati.** Pisanje Cyfral ili Metakom ključa zaključava prazan ključ. On radi kao ključ, ali se ne može ponovno zapisati. Najprije ga izbrišite ako želite na njega staviti drugi ključ ili ako ste zapisali pogrešan. Pisanje Dallas ključa ne zaključava ga, pa nema potrebe za brisanjem.

**Kako ga izbrisati:**

1. Otvorite `iButton → Extra Actions → Erase TM01x`.
2. Prislonite prazan ključ na iButton kontakte Flippera. Držite ga mirno dok se ne pojavi `Successfully erased!`.
3. Zapišite novi ključ pomoću **Write ID**. Izbrisani prazan ključ prihvaća bilo koji ključ naveden za TM01A u [tablici](#keys-and-blanks).

Ako vidite drugu poruku:

- **Nothing to Erase**: prazan ključ nije zaključan. Možete ga odmah zapisati.
- **Cannot Erase**: prazan ključ nije bio dobro prislonjen ili nije TM01x. Pritisnite <kbd>Back</kbd>, ponovno otvorite **Erase TM01x** i pokušajte opet.

### Prazni ključevi s protokolom RW057CM

- Jedno pisanje traje oko 3 sekunde.
- Mogu se ponovno zapisivati bez brisanja.

### RW1990.1 i TM08v2

- Nekima od ovih praznih ključeva potrebno je sporije pisanje koje traje oko 10 sekundi, a ponekad i dulje. Flipper se na njega prebacuje sam. Nastavite držati prazan ključ.

## Ključevi s memorijom {#keys-with-memory}

DS1971, DS1992 i DS1996 pohranjuju i dodatne podatke osim svog ID-a. Izbornik ključa za njih ima dvije radnje pisanja, a nijedna ne izrađuje potpunu kopiju:

- **Write ID** kopira samo ID, na prazan ključ TM2004 (RW2004).
- **Full Write on Same Type** kopira samo memoriju, na drugi ključ istog modela, primjerice s jednog DS1992 na drugi DS1992. Taj ključ zadržava vlastiti ID. Flipper ne provjerava model, stoga se pobrinite da se podudara. Postavke **Write Blanks** ovdje se ne primjenjuju.

## Povezano

- [Pisanje na prazne ključeve](/hr/ibutton/write) · [Podržani protokoli](/hr/ibutton/protocols) · [Čitanje ključeva](/hr/ibutton/read)
