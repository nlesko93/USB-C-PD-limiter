# USB-C PD Limiter

Prototypový projekt samostatného aktívneho USB-C Power Delivery medzikusu pre nabíjanie bez dátového prenosu. Cieľom je používateľom nastaviť horný limit výkonu odovzdávaného pripojenému USB-C spotrebiču.

> **STAV: PROTOTYPE CONCEPT — NOT FOR FABRICATION**
>
> Tento repozitár obsahuje inžiniersky koncept a prototypový balík, nie výrobnú dokumentáciu. Neobsahuje overenú schému, PCB/Gerbery, kompletný production BOM, integrovaný firmvér ani tepelné/EMC/bezpečnostné výsledky. Nepoužívajte ho ako samostatný návod na zostavenie alebo pripojenie drahého spotrebiča.

## Dokumentácia a PDF

- **[Hlavný PDF balík](docs/USB-C-PD-Limiter-prototype.pdf)** — špecifikácia, architektúra, výkonový rozpočet, PDO tabuľka, BOM, cenové zdroje a test plan.
- [Index dokumentácie](docs/README.md)
- [Prototype specification](docs/prototype-specification.md)
- [Custom candidate BOM](docs/bom.md) · [CSV](docs/bom.csv)
- [Evaluation / feasibility BOM](docs/evaluation-bom.md) · [CSV](docs/evaluation-bom.csv)
- [Cenové zdroje a obmedzenia](docs/price-sources.md)
- [PDO politika](docs/pdo-policy.csv) · [Výkonový rozpočet](docs/power-budget.csv)
- [Test plan](docs/test-plan.md)
- [Firmware integration plan](docs/firmware-integration.md)
- [Manufacturing readiness checklist](docs/manufacturing-readiness.md)
- [Referenčné dizajny](docs/reference-designs.md)
- [Blokové diagramy](docs/diagrams/)

## Čo je hotové a čo nie

**Hotové v revízii P0.1:** požiadavky, kandidátska architektúra, ilustratívny výkonový model, PDO politika, stavový automat, kandidátske hlavné diely, verejné cenové snapshoty, evaluation zoznam a plán overenia.

**Nie je hotové:** schválená schéma a pinout, silové výpočty, PCB/Gerbery, kompletný výrobný BOM, assembly postup, firmvér, PD/elektrické/poruchové/tepelné/EMC merania a release schválenie. Custom PCB sa preto nesmie objednať podľa tejto revízie.

## Architektúra v skratke

Požadovaná funkcia vyžaduje aktívny prevodník s dvoma nezávislými PD kontraktmi: vstupný sink a výstupný source, medzi ktorými je riadený silový stupeň, meranie a nezávislé ochrany. Pasívny kábel, wattmeter alebo PD trigger túto funkciu neposkytnú.

Prvý plánovaný rozsah je fixed PDO, nabíjanie bez USB dát, výstup 5/9/15 V a maximálne 45 W. 20 V výstup vyžaduje samostatne validovaný prúdovo obmedzený bypass. Približne 50 W zo 60 W vstupu je iba plánovací cieľ, nie garantovaný výsledok; 60 W výstupu zo 60 W vstupu nie je realizovateľné po započítaní strát.

## BOM a ceny

BOM je zámerne rozdelený na **evaluation/feasibility hardware** a **nekompletný custom PCB candidate BOM**. Ceny sú snapshot z **2026-12-18 UTC** z verejných produktových stránok alebo search snippetov; nie sú live ponuky. Zachovávajú pôvodnú menu a pred kúpou treba overiť exact MPN, sklad, DPH, dopravu a cenu v košíku. Celková cena custom prototypu je TBD, pretože chýbajú konečné hodnoty a MPN viacerých dielov.

## Bezpečnosť

- Nepripájajte neoverený prototyp k telefónu, notebooku ani inému drahému zariadeniu.
- Silové a poruchové testy smie vykonávať iba kvalifikovaný pracovník s prúdovo obmedzeným zdrojom, elektronickou záťažou, vhodným istením a havarijným odpojením.
- CC vodiče sú pre PD povinné; USB data sú v prvej verzii zámerne nepripojené.
- OVP, OCP, OTP a ochrana proti spätnému prúdu musia fungovať nezávisle od MCU.
- Výrobná verzia vyžaduje dokončený elektrický návrh, PCB layout, firmvér, tepelné overenie a posúdenie zhody.

## Ďalšie kroky

1. Nezávislá technická revízia a rozhodnutie o architektúre A/B.
2. Uzavretie blok erov B01–B10 v [špecifikácii](docs/prototype-specification.md).
3. Schválený evaluation bench a dôkaz uskutočniteľnosti pred custom PCB.
4. Až potom schéma, výpočty, layout, kompletný BOM, firmvér a validácia.

Podrobné release gates sú v [manufacturing readiness](docs/manufacturing-readiness.md).
