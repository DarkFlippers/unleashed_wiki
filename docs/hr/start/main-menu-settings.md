---
title: Postavke glavnog izbornika
order: 105
original: [https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/settings/main_menu_settings, https://github.com/DarkFlippers/unleashed-firmware/blob/dev/applications/services/loader/loader_menu_config.h, https://github.com/DarkFlippers/unleashed-firmware/tree/dev/applications/system/menu_styles]
sources: [unleashed-src]
---
# Postavke glavnog izbornika

**Main Menu → Settings → Main Menu** omogućuje prilagodbu Flipperovog glavnog izbornika: promjenu **stila izbornika**, odabir
načina skaliranja ikona vanjskih aplikacija, **promjenu redoslijeda** ili **skrivanje** ugrađenih stavki te **prikvačivanje do 30 vanjskih `.fap` aplikacija**
izravno uz ugrađene alate.

::: tip Unleashed
Tvornički firmver ima fiksni glavni izbornik. **Menu Style** se ranije nalazio u `Settings → Desktop`, a premješten je ovamo
zajedno s potpunim uređivanjem rasporeda izbornika.
:::

## Pregled

![Postavke glavnog izbornika s prikazanim stavkama Style, Ext Icon, Reset to default i Add external app](/screens/settings/main_menu.png)

Zaglavlje prikazuje **Main Menu** s lijeve strane i kontekstni savjet s desne strane (`◄ ►`, `Hold:Reset`, `OK:Add`, `Hold:Hide`,
`Hold:Show`, `Hold:Del`, `OK:Move` ili `▲▼` dok premještate stavku).

Prva tri retka upravljaju općim opcijama (odvojena od popisa stavki isprekidanom crtom):

| Redak | Vrijednosti / radnja | Što radi |
|---|---|---|
| **Style** | `Default` + instalirani stilovi | Mijenja vizualni stil glavnog izbornika (dodaci `menu_style_*.fal` u `/ext/apps_data/loader/plugins/`). Prikazuje `Missing` ako je odabrana datoteka stila izbrisana ili `Unknown` ako SD kartica nije mogla biti pročitana. Pogledajte [Stilovi glavnog izbornika](/hr/apps/menu-styles) |
| **Ext Icon** | `Zoom`, `Smooth`, `Frame`, `10px` | Način prikaza 10×10 ikone prikvačene `.fap` aplikacije unutar 14×14 okvira ikone glavnog izbornika (pogledajte u nastavku) |
| **Reset to default** | **Zadržite <kbd>OK</kbd>** | Vraća zadani redoslijed ugrađenog izbornika, ponovno prikazuje sve ugrađene aplikacije, uklanja sve prikvačene vanjske `.fap` aplikacije te vraća **Style** na `Default` i **Ext Icon** na `Zoom`. Kratki pritisak na <kbd>OK</kbd> ne čini ništa kako bi se spriječilo slučajno resetiranje |
| **Add external app** | otvara `/ext/apps/` | Pregledajte microSD karticu i prikvačite bilo koju `.fap` aplikaciju u glavni izbornik (do 30 prikvačenih aplikacija) |

Promijenite **Style** ili **Ext Icon** pomoću <kbd>←</kbd> / <kbd>→</kbd> (ili pritisnite <kbd>OK</kbd> za prelazak na sljedeću vrijednost).

### Skaliranje ikona vanjskih aplikacija (`Ext Icon`)

Ugrađene stavke glavnog izbornika imaju ikone veličine 14×14, dok manifesti `.fap` aplikacija pohranjuju ikone veličine 10×10. **Ext Icon** bira kako se
prikvačene `.fap` ikone skaliraju pri predmemoriranju za glavni izbornik:

| Način | Izgled |
|---|---|
| `Zoom` | Skaliranje metodom najbližeg susjeda na 14×14 |
| `Smooth` | Skaliranje uprosječivanjem površine na 14×14 |
| `Frame` | Neskalirana 10×10 ikona centrirana unutar zaobljenog okvira od 1 px |
| `10px` | Neskalirana 10×10 ikona centrirana bez okvira |

## Promjena redoslijeda, skrivanje i prikvačivanje aplikacija

Ispod stavke `Add external app` svaka je stavka u vašem glavnom izborniku navedena brojčanim redoslijedom:

![Popis postavki glavnog izbornika koji prikazuje prikvačenu EXT aplikaciju, prikazanu ugrađenu aplikaciju, skrivenu ugrađenu aplikaciju i zaključani Settings](/screens/settings/main_menu_items.png)

### Oznake redaka

| Oznaka | Značenje |
|---|---|
| Puni kvadrat (`■`) | Ugrađena aplikacija je **prikazana** u glavnom izborniku |
| Prazni kvadrat (`□`) | Ugrađena aplikacija je **skrivena** iz glavnog izbornika |
| Lokot (`🔒`) | **Settings** — može se premjestiti na bilo koje mjesto, ali se ne može sakriti kako biste uvijek mogli poništiti promjene |
| `EXT` | Prikvačena vanjska `.fap` aplikacija iz `/ext/apps/` |
| `N/A` | Prikvačena `.fap` aplikacija koju nije bilo moguće pročitati (premještena, izbrisana ili problem sa SD karticom); čuva se s predmemoriranim nazivom i ikonom dok je ne uklonite ili ne vratite datoteku |

### Kontrole

| Radnja | Kako |
|---|---|
| **Promjena redoslijeda stavke** | Pritisnite <kbd>OK</kbd> na numeriranoj stavci da biste je podigli (redak se pomiče udesno, a zaglavlje prikazuje `▲▼`). Pomaknite je pomoću <kbd>↑</kbd> / <kbd>↓</kbd>, zatim pritisnite <kbd>OK</kbd> za spuštanje — ili pritisnite <kbd>Back</kbd> za odustajanje i vraćanje na staro mjesto |
| **Skrivanje / prikazivanje ugrađene aplikacije** | **Zadržite <kbd>OK</kbd>** dok se traka napretka ne ispuni (kratka vibracija potvrđuje radnju). Ne vrijedi za `Settings` |
| **Prikvačivanje vanjske `.fap` aplikacije** | Odaberite **Add external app** i pritisnite <kbd>OK</kbd>, zatim odaberite `.fap` iz `/ext/apps/`. Novo prikvačene aplikacije stavljaju se na poziciju `1.` kako biste ih odmah mogli premjestiti kamo želite. Odabir aplikacije koja je već prikvačena skače na njezin postojeći unos |
| **Uklanjanje prikvačene vanjske aplikacije** | **Zadržite <kbd>OK</kbd>** na stavci s oznakom `EXT` ili `N/A` dok se traka napretka ne ispuni |
| **Reset to default** | Odaberite **Reset to default** i **zadržite <kbd>OK</kbd>** dok se traka napretka ne ispuni (vraća ugrađeni redoslijed, ponovno prikazuje sve stavke, uklanja prikvačene aplikacije te vraća `Style` na `Default` i `Ext Icon` na `Zoom`) |
| **Spremanje i primjena** | Pritisnite <kbd>Back</kbd> za izlaz iz **Main Menu**; promjene se automatski spremaju, a glavni izbornik se ponovno gradi kad napustite **Settings** |

## Gdje je raspored pohranjen

| Putanja | Sadržaj |
|---|---|
| `/int/.main_menu.settings` | Spremljeni redoslijed izbornika, zastavice skrivanja, način `Ext Icon` te predmemorirani nazivi i iscrtane 14×14 ikone za prikvačene `.fap` aplikacije |
| `/ext/apps_data/loader/plugins/` | Dodaci za stilove izbornika (`menu_style_*.fal`) |

- Budući da su nazivi prikvačenih aplikacija i iscrtane 14×14 ikone predmemorirani unutar `/int/.main_menu.settings`, otvaranje glavnog
  izbornika ostaje trenutačno bez raščlanjivanja `.fap` datoteka. Ako se aplikacija ažurira s novim nazivom ili ikonom, otvaranje
  **Settings → Main Menu** osvježava njezin predmemorirani unos.
- Svaka nova ugrađena aplikacija dodana ažuriranjem firmvera umeće se automatski (odmah prije `Settings` kada je `Settings`
  na kraju, ili na sam kraj inače).
- Pri spremanju se najprije zapisuje pričuvna kopija (`/int/.main_menu.settings.tmp`) i provjerava oznaka `!end` kako prekinuto pisanje
  nikada ne bi obrisalo vaš raspored. Ako se datoteka rasporeda ikada ošteti, aplikacija nudi oporavak onoga što se može pročitati ili vraćanje
  na zadani raspored.

## Povezane stranice

- [Postavke](/hr/start/settings) — potpuni popis stavki izbornika Settings
- [Stilovi glavnog izbornika](/hr/apps/menu-styles) — svi dostupni stilovi (PS4, Wii, DSi, C64, CoverFlow, Grid, 3D, Macintosh…)
- [Radna površina](/hr/start/desktop) — statusna traka, Quick Settings, Dummy Mode i omiljene aplikacije
- [Aplikacije na SD kartici (.fap)](/hr/apps/sd-card-apps)
