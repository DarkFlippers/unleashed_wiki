---
title: Sub-GHz Bruteforce
order: 150
original: [https://github.com/DarkFlippers/unleashed-firmware/blob/dev/ReadMe.md, https://github.com/derskythe/flipperzero-subbrute, https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute]
sources: [unleashed-readme, unleashed-src]
---
# Sub-GHz Bruteforce

**Sub-GHz Bruteforce** jest aplikacija za isprobavanje statičkih kodova grubom silom (brute force) koju je izradio tim Unleashed. Prolazi kroz moguće kodove protokola s fiksnim kodom i odašilje ih jedan za drugim. Možete upotrijebiti unaprijed konfigurirani protokol s popisa (CAME, NICE, Ansonic, Holtek HT12X, Chamberlain, Linear / Linear Delta 3, UNILARM, SMC5326, PT2260, PT2262) ili učitati vlastitu `.sub` datoteku i odabrati 1 ili 2 bajta za iteraciju.

::: warning
Koristite je samo na vlastitoj opremi ili uz izričito dopuštenje. Pokušaj pogađanja koda tuđih vrata ili rampe protuzakonit je u većini država.
:::

::: tip Unleashed
Aplikacija nije dio slike firmvera i ne nalazi se u stablu izvornog koda firmvera. Isporučuje se kao vanjska aplikacija (`.fap`) u paketu Unleashed Base pack, izgrađenom iz repozitorija [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins). Instalirajte paket (pogledajte [Aplikacije na SD kartici](/hr/apps/sd-card-apps)) i potražite je pod `Apps → Sub-GHz → Sub-GHz Bruteforcer`.
:::

## Kada ima smisla

- **Samo statički (fiksni) kôd.** Napad grubom silom radi samo kada prijamnik zauvijek prihvaća isti kôd, kao kod sustava CAME 12-bit, Nice Flo 12-bit, daljinskih upravljača tipa Princeton i sličnih daljinskih upravljača s DIP sklopkama. Prijamnik s promjenjivim kodom (KeeLoq, Nice Flor-S, CAME Atomo i drugi) nikada ne prihvaća pogođeni kôd, pa je ondje gruba sila beskorisna (pogledajte [Promjenjivi kodovi](/hr/subghz/rolling-codes)).
- **Izgubili ste daljinski upravljač vlastitog uređaja sa statičkim kodom** i ne znate njegov kôd, ili želite provjeriti koliko se brzo vaš vlastiti sustav s fiksnim kodom može pogoditi.

Ako još uvijek imate ispravan daljinski upravljač, daleko je brže jednostavno ga [očitati](/hr/subghz/read).

## Kako se koristi

### Unaprijed konfigurirani protokoli

1. Otvorite `Apps → Sub-GHz → Sub-GHz Bruteforcer`.
2. Odaberite protokol i frekvenciju tipkama <kbd>↑</kbd>/<kbd>↓</kbd> (zadano `CAME 12bit 433MHz`).
3. Po želji: prilagodite koliko se puta svaki kôd ponavlja tipkama <kbd>←</kbd>/<kbd>→</kbd> (`1`–`100`; promijenjene vrijednosti prikazuju se kao `xN` s desne strane).
4. Pritisnite <kbd>OK</kbd> za otvaranje zaslona napada, zatim ponovno pritisnite <kbd>OK</kbd> za početak odašiljanja. Držite Flipper blizu prijamnika dok ne reagira.

### Vlastita `.sub` datoteka

1. Najprije spremite signal ciljanog statičkog protokola, primjerice pomoću [Read](/hr/subghz/read) ili [Add Manually](/hr/subghz/add-manually).
2. U aplikaciji Sub-GHz Bruteforcer pomaknite se do **BF existing dump** na dnu popisa i odaberite svoju `.sub` datoteku.
3. Tipkama <kbd>←</kbd>/<kbd>→</kbd> označite bajt koji želite iterirati, a tipkom <kbd>↑</kbd> prebacujte između **One byte** (256 kodova) i **Two bytes** (65.536 kodova). Svi ostali bajtovi ostaju kakvi jesu u datoteci.
4. Pritisnite <kbd>OK</kbd> za otvaranje zaslona napada, zatim pritisnite <kbd>OK</kbd> za početak.

## Kontrole na zaslonu napada

Dok je napad **pauziran** (u mirovanju):

| Tipka | Radnja |
|---|---|
| <kbd>OK</kbd> | **Pokreće** pretragu grubom silom (dok traje, <kbd>OK</kbd> ili <kbd>Back</kbd> je zaustavlja) |
| <kbd>←</kbd> / <kbd>→</kbd> | Pomiče trenutačni kôd za `-1` / `+1` (držite za skok `-50` / `+50`) |
| <kbd>↓</kbd> | **Resend** — ručno ponovno šalje trenutačni kôd jednom |
| Kratak <kbd>↑</kbd> (`Save`) | Sprema trenutačni kôd kao `.sub` datoteku u `/ext/subghz/` |
| **Držite <kbd>↑</kbd>** | **Otvara izbornik Extra Settings** za trenutačni protokol |

## Dodatne postavke (držite <kbd>↑</kbd>) {#extra-settings}

Na zaslonu napada (dok ne odašilje), **držite <kbd>↑</kbd>** kako biste otvorili izbornik **Extra Settings** za pojedini protokol. Naznaka na zaslonu prikazuje samo `Save` za kratki pritisak, pa je držanje tipke <kbd>↑</kbd> lako previdjeti.

U početku izbornik prikazuje **TimeDelay** i **Show Extra**. Označite **Show Extra** i pritisnite <kbd>OK</kbd> kako biste prikazali ostatak postavki (ostaju proširene do kraja sesije). Bilo koju vrijednost mijenjajte tipkama <kbd>←</kbd>/<kbd>→</kbd>; pritisak na <kbd>Back</kbd> automatski sprema promjene **po protokolu** u `/ext/apps_data/subghz_bruteforcer/bruteforcer.settings`.

| Postavka | Raspon / zadano | Kada se prikazuje | Što radi |
|---|---|---|---|
| **TimeDelay** | `0`–`255` ms (zadano `6`) | Uvijek | Stanka između uzastopnih odaslanih kodova tijekom pretrage. `0` šalje bez pauze za najveću brzinu; veće vrijednosti sporijim prijamnicima daju vremena da dekodiraju svaki okvir umjesto da propuste pravi kôd. |
| **Show Extra** | Radnja (<kbd>OK</kbd>) | Dok se ne proširi | Proširuje izbornik kako bi za trenutačnu sesiju prikazao **Repeats**, **Te** (ako je podržano) i **PT2262Code** (za PT2262). |
| **Repeats** | `1`–`100` (zadano `3`–`5` ovisno o protokolu) | Nakon **Show Extra** | Koliko se puta svaki kôd šalje po koraku. Sinkronizirano s tipkama <kbd>←</kbd>/<kbd>→</kbd> na glavnom popisu protokola. Veći broj pomaže tvrdoglavim prijamnicima da pouzdano reagiraju, uz cijenu sporije pretrage. |
| **Te** | `100`–`600` µs (zadano za protokol) | Nakon **Show Extra**, na protokolima s vrijednošću `TE` (Holtek HT12X, UNILARM, SMC5326, PT2260, PT2262 ili učitana `.sub` datoteka s `TE`) | Zamjenjuje osnovno trajanje impulsa protokola (`TE`, u mikrosekundama). Korisno kada oscilator daljinskog upravljača odstupa od standardnog vremenskog takta (često kod klonova Princeton/PT2262). Sprema se po ugrađenom protokolu; za učitane `.sub` datoteke vrijedi samo za trenutačnu datoteku. |
| **PT2262Code** | `0001`, `0010`, `0100`, `1000`, `1100`, `0F00`, `00F0`, `F000`, `1001` (zadano `0001`) | Nakon **Show Extra**, samo na 24-bitnim **PT2262** protokolima | Bira 4-simbolni kôd tipke („otvori“) dodan nakon 8 trostupanjskih DIP sklopki, kako biste pogodili kanal tipke koji vaš prijamnik očekuje. Sprema se po utoru protokola PT2262. |

## Savjeti i česte pogreške

- **Pogrešna frekvencija ili modulacija**: prijamnik ne čuje ništa. Najprije provjerite pojas pomoću [Analizatora frekvencije](/hr/subghz/frequency-analyzer).
- **Prijamnik propušta kôd**: povećajte **Repeats** (tipkom <kbd>→</kbd> na popisu protokola ili u Extra Settings) i povećajte **TimeDelay** (držite <kbd>↑</kbd> na zaslonu napada) kako okviri ne bi stizali prebrzo jedan za drugim.
- **Daljinski upravljač PT2262 / s DIP sklopkama ne reagira**: držite <kbd>↑</kbd> → **Show Extra** i isprobajte drugi kanal tipke **PT2262Code**, ili fino podesite **Te** ako oscilator prijamnika odstupa od standardnog takta.
- **Traje dugo**: broj kodova raste eksponencijalno s brojem bitova. 12-bitni kodovi brzi su, dok dulji ključevi mogu trajati nepraktično dugo. Suzite pretragu pogađanjem samo nepoznatih 1–2 bajta vlastite `.sub` datoteke.
- **Odašiljanje je blokirano**: frekvencija je izvan dopuštenog raspona. Pogledajte [Frekvencije](/hr/subghz/frequencies).

## Povezane stranice

- [Sub-GHz Bruteforcer (unos u paketu aplikacija)](/hr/apps/pack/subghz_bruteforcer)
- [Podržani sustavi](/hr/subghz/supported-systems): koji su protokoli statički
- [Ručno dodavanje](/hr/subghz/add-manually)
- [Format .sub datoteke](/hr/subghz/file-format)
