# Verification and test plan

**Revision:** P0.1
**Status:** PROTOTYPE CONCEPT — NOT FOR FABRICATION
**Applies to:** future engineering prototype only

> Tento plán nie je povolenie pripojiť neoverený obvod k nabíjačke alebo spotrebnému zariadeniu. Silové a poruchové skúšky smie vykonávať iba kvalifikovaný pracovník. Použite prúdovo obmedzený zdroj, vhodnú elektronickú záťaž, istenie, izolované meranie podľa potreby a havarijné odpojenie. Nevykonávajte skratové ani prepätíové skúšky improvizovane.

## 1. Testovacie brány

| Gate | Predpoklad | Čo sa smie testovať | Exit kritérium |
|---|---|---|---|
| G0 | P0.1 dokumentácia | Iba papierová revízia a výpočty | Nezávislá technická revízia; uzavreté alebo priradené všetky blockery |
| G1 | Schválené evaluation hardware a laboratórium | Pomocné raily, izolované PD a meracie experimenty | Protokol o uskutočniteľnosti sink+source koordinácie |
| G2 | Overená schéma, PCB a kompletný BOM | Nízkovýkonnostné elektrické testy custom prototypu | Vizualita, kontinuita, napájacie raily a základné PD správanie v poriadku |
| G3 | Integrovaný firmvér a hardvérové ochrany | Plný funkčný a limitný test plan | Všetky povinné testy majú protokol a namerané hodnoty |
| G4 | Stabilný prototyp | Tepelné, dlhodobé, EMC a kompatibilitné skúšky | Uzavreté odchýlky a schválená validácia |
| G5 | Výrobná dokumentácia | Release review | Samostatné schválenie; P0.1 ho nespĺňa |

## 2. Potrebné vybavenie

| Vybavenie | Účel | Stav |
|---|---|---|
| Prúdovo obmedzený DC zdroj | Bezpečné napájanie a simulácia vstupu po schválení postupu | Model a cena TBD |
| Elektronická záťaž | Riadený odber a meranie V/I/W | Model a cena TBD |
| USB-C PD analyzátor | CC komunikácia, PDO/RDO, časovanie a VBUS | Model a cena TBD |
| Osciloskop a vhodné sondy | VBUS prechody, gate signály, discharge a zvlnenie | Model a cena TBD |
| Kalibrovaný DMM | Nezávislá kontrola napätí a prúdov | Model a cena TBD |
| Tepelná kamera / teplomery | Tepelné body a stabilizácia | Model a cena TBD |
| Istenie a havarijné odpojenie | Ochrana obsluhy a zariadenia | Musí byť schválené pred silovým testom |
| EMC pre-compliance vybavenie | Emisie a odolnosť podľa cieľového prostredia | Externé pracovisko TBD |

## 3. Test cases

### T01 — Dokumentačná a návrhová revízia

- **Vstup:** P0.1 alebo novšia revízia.
- **Kontrola:** požiadavky, architektúra, blockery, BOM, licencie, bezpečnostné predpoklady a testovateľnosť.
- **Acceptance:** každý blocker má vlastníka, dôkaz a uzavretý stav; žiadna časť nie je označená ako výrobná bez dôkazov.

### T02 — Vizuálna a elektrická kontrola custom PCB

- **Vstup:** až po G2 a schválenej assembly dokumentácii.
- **Kontrola:** exact MPN, orientácia, spoje, izolácia, chladenie, konektory, skraty a správnosť osadenia podľa schválenej schémy.
- **Acceptance:** žiadna nezrovnalosť; merania zodpovedajú schválenej revízii. Tento dokument neobsahuje pinout ani očakávané hodnoty.

### T03 — Pomocné napájacie raily a štart

- **Kontrola:** štart pri dostupných vstupných profilov, brown-out, reset MCU a poradie railov.
- **Meranie:** 5 V a 3,3 V raily, prúd, zvlnenie, čas štartu a správanie pri poklese vstupu.
- **Acceptance:** hodnoty a rezervy podľa budúcej schválenej schémy; výstup zostáva OFF pri neplatnom pomocnom napájaní.

### T04 — Vstupná PD negociácia

- **Kontrola:** dostupné fixed PDO, orientácia konektora, attach/detach, kabeláž a e-marker podľa cieľového prúdu.
- **Meranie:** PD analyzátorom zachytiť reklamované profily, RDO a VBUS.
- **Acceptance:** žiadne porušenie PD časovania; zvolený vstupný profil pokrýva výkonový rozpočet s rezervou.

### T05 — Výstupný safe 5 V a attach/detach

- **Kontrola:** výstup pred kontraktom, pripojenie pasívneho sinku a PD sinku, odpojenie a opätovné pripojenie.
- **Acceptance:** žiadny vyšší profil pred platným kontraktom; VBUS discharge a stavy zodpovedajú schválenej PD implementácii.

### T06 — Fixed PDO výstupné profily

- **Kontrola:** 5/9/15 V; 20 V iba ak existuje samostatne schválený bypass.
- **Meranie:** PDO/RDO, napätie bez záťaže a pri definovaných záťažiach, zvlnenie a prechodové javy.
- **Acceptance:** iba povolené profily; napätie a prúd neprekročia schválené limity; analyzátor nehlási protokolovú chybu.

### T07 — Overenie nastavených výkonových limitov

- **Kontrola:** navrhnuté úrovne 15/30/45 W; 50 W iba po schválení príslušnej silovej vetvy.
- **Meranie:** nezávislé vstupné a výstupné V/I/W, teplota a PD kontrakt pri statických aj definovaných dynamických záťažiach.
- **Acceptance:** výstupný výkon neprekročí nastavený limit po zohľadnení deklarovanej meracej neistoty; neistota a postup kalibrácie musia byť súčasťou protokolu.

### T08 — Zmena limitu počas aktívneho kontraktu

- **Kontrola:** zvýšenie aj zníženie limitu; zníženie pod práve aktívny kontrakt.
- **Acceptance:** najprv kontrolované vypnutie/discharge a renegotiation; žiadne ponechanie pôvodného vyššieho kontraktu; žiadny nedefinovaný VBUS prechod.

### T09 — Strata a obnovenie vstupu

- **Kontrola:** odpojenie nabíjačky, pokles vstupného napätia, brown-out a obnovenie.
- **Acceptance:** výstup prejde do definovaného OFF/FAULT stavu; po obnovení sa neobnoví vyšší profil bez platnej negociácie.

### T10 — Nadprúd a skrat — iba schválené laboratórium

- **Kontrola:** OCP/SCP podľa samostatne schválenej poruchovej procedúry.
- **Acceptance:** hardvérová ochrana vypne výstup nezávisle od MCU; žiadne poškodenie, požiar, nekontrolované zahrievanie ani nebezpečný spätný prúd. Prahy a časy sú TBD.

### T11 — Prepätie a poruchové vstupy — iba schválené laboratórium

- **Kontrola:** OVP a ďalšie poruchy iba podľa schválenej procedúry a limitov komponentov.
- **Acceptance:** nezávislé vypnutie a latch; žiadne prekročenie absolútnych maxím; protokol obsahuje použitý zdroj, istenie a namerané priebehy.

### T12 — Spätný prúd a backfeed

- **Kontrola:** napájanie/odber na výstupnej strane v definovaných stavoch podľa schválenej procedúry.
- **Acceptance:** vstupná strana sa nedostane do nedovoleného napájania; ochrana funguje aj pri resete alebo vypnutom MCU.

### T13 — Tepelná validácia

- **Kontrola:** najhorší schválený pracovný bod, dlhodobá záťaž a okolitá teplota podľa cieľového použitia.
- **Meranie:** teploty MCU, STPD01, cievky, MOSFETov, bočníkov, konektorov a PCB.
- **Acceptance:** všetky teploty pod limitmi komponentov so schválenou rezervou; OTP funguje pred dosiahnutím nebezpečnej teploty. Konkrétne rezervy sú TBD.

### T14 — EMC pre-compliance

- **Kontrola:** emisie a odolnosť podľa cieľového prostredia a použitej normy.
- **Acceptance:** výsledky externého alebo spôsobilého pracoviska; tento balík neobsahuje žiadne EMC meranie ani vyhlásenie zhody.

### T15 — Kompatibilitná matica

- **Kontrola:** až po G3; reprezentatívne PD nabíjačky, káble a sink zariadenia.
- **Meranie:** attach, kontrakt, nastavený limit, odpojenie a chybové stavy.
- **Acceptance:** zdokumentované podporované a nepodporované kombinácie; žiadne tvrdenie o univerzálnej kompatibilite bez dôkazu.

### T16 — Firmvér, watchdog a fault latch

- **Kontrola:** reset MCU, zaseknutý PD stack, neplatné meranie, strata komunikácie a servisný reset.
- **Acceptance:** hardvérové ochrany zostávajú funkčné; watchdog a fault latch vedú do bezpečného stavu; reset neodstráni poruchu bez kontrolovaných podmienok.

### T17 — Dlhodobý burn-in

- **Kontrola:** iba po úspešnom G3/G4; definovaný pracovný bod a doba v schválenom protokole.
- **Acceptance:** žiadny drift mimo kalibrácie, tepelná odchýlka, reset ani porucha; výsledky sa archivujú s revíziou hardvéru a firmvéru.

## 4. Minimálny obsah každého protokolu

- dátum, operátor, laboratórium a revízia dokumentu;
- exact hardvérová revízia, PCB revízia, BOM revízia a firmvér hash;
- použité nabíjačky, káble, záťaže a meracie prístroje vrátane kalibrácie;
- nastavený limit, PDO/RDO a vstupný/výstupný kontrakt;
- namerané V/I/W, teploty, časovanie a neistota merania;
- fotografie alebo zachytené priebehy podľa potreby;
- výsledok PASS/FAIL, odchýlky a podpis zodpovedného reviewer-a.

## 5. Stop kritériá

Test okamžite ukončite pri zápachu, dyme, viditeľnom poškodení, nečakanom zahrievaní, nekontrolovanom napätí/prúde, strate merania, poruche istenia alebo akomkoľvek odchýlení od schváleného postupu. Neobnovujte napájanie iba preto, že sa obvod „zdá byť v poriadku“.
