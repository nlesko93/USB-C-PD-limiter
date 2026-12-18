# Custom PCB candidate BOM — nekompletný

**Revision:** P0.1
**Price snapshot:** 2026-12-18 UTC
**Status:** PROTOTYPE CONCEPT — NOT FOR FABRICATION

> Tento zoznam nie je výrobný BOM. Obsahuje hlavné kandidátske diely a otvorené kategórie. Chýbajú konečné hodnoty, presné MPN, schválené náhrady, množstvá a výpočty pasívnych a silových súčiastok. Neobjednávajte custom PCB ani výrobnú dávku podľa tejto revízie.

Strojovo čitateľná verzia: [`bom.csv`](bom.csv). Laboratórne vývojové dosky sú oddelene v [`evaluation-bom.md`](evaluation-bom.md). Metodika a kvalita cenových zdrojov: [`price-sources.md`](price-sources.md).

## 1. Hlavné kandidátske diely

Ceny sú orientačné jednotkové ceny z verejných zdrojov v uvedený deň. „Direct page“ znamená, že bola dostupná produktová stránka; „search snippet“ znamená iba úryvok z výsledku vyhľadávania. Obidva typy treba pred objednávkou overiť v košíku.

| ID | Qty | Funkcia | Kandidát / špecifikácia | Orientačná cena | Kde kúpiť / zdroj | Stav a poznámka |
|---|---:|---|---|---:|---|---|
| C01 | 1 | Upstream PD sink | STUSB4500QTR | 2,22 USD | [DigiKey](https://www.digikey.com/en/products/detail/stmicroelectronics/STUSB4500QTR/9092189) | Direct page; stock 36 039; vyžaduje externý power path a firmvér |
| C02 | 1 | MCU / downstream UCPD source | STM32G071RBT6 | 3,94 USD | [DigiKey](https://www.digikey.com/en/products/detail/stmicroelectronics/STM32G071RBT6/9749146) | Search snippet; finálny MCU a pamäť TBD podľa stacku |
| C03 | 1 | Programovateľný buck | STPD01PUR | 2,32 EUR | [DigiKey BE](https://www.digikey.be/en/products/detail/stmicroelectronics/STPD01PUR/13592596) | Direct page; stock 1 842; nie je PD kontroler a nedokáže 20 V→20 V |
| C04 | 1 | Výstupná ochrana / VBUS switch driver | TCPP02-M18 | 1,79 USD | [DigiKey](https://www.digikey.com/en/products/detail/stmicroelectronics/TCPP02-M18/15295957) | Direct page; stock 14 836; externé MOSFETy a hodnoty TBD |
| C05 | 2 | Vstupné a výstupné V/I meranie | INA226AIDGSR | 3,19 USD/ks | [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/INA226AIDGSR/2687236) | Search snippet; bočníky, rozsah a kalibrácia TBD |
| C06 | 1 | Pomocný 5 V buck | L7983PU50R | 2,56 USD | [DigiKey](https://www.digikey.com/en/products/detail/stmicroelectronics/L7983PU50R/13536976) | Direct page; stock 3 677; cievka a pasíva TBD |
| C07 | 2 | USB-C receptacle | USB4085-GF-A | 0,91 USD/ks | [DigiKey](https://www.digikey.com/en/products/detail/gct/USB4085-GF-A/2073-USB4085-GF-ACT-ND/9859733) | Direct page; stock 134 673; prúdové a mechanické posúdenie TBD |
| C08 | 2 | ESD ochrana | ESDA25P35-1U1M | 0,54 USD/ks | [DigiKey](https://www.digikey.com/en/products/detail/stmicroelectronics/ESDA25P35-1U1M/6230124) | Direct page; stock 125 222; finálne umiestnenie a počet TBD |
| C09 | 2 | Výstupné N-MOSFET kandidáty | STL11N3LLH6 | 1,56 USD/ks | [DigiKey](https://www.digikey.com/en/products/detail/stmicroelectronics/STL11N3LLH6/2612166) | Agregátor/search snapshot; overiť cenu a dostupnosť; počet podľa topológie TBD |
| C10 | 1 | Referenčná silová cievka | XAL6060-103MEB, 10 µH / 7 A | TBD | [ST reference BOM](https://www.st.com/resource/en/bill_of_materials/steval-2stpd01_bom.pdf), [Mouser](https://www.mouser.com/c/passive-components/inductors/) | Hodnota je z STEVAL referencie, nie z custom výpočtu; dostupnosť obmedzená |
| C11 | 1 | Referenčná cievka pomocného zdroja | Würth 74404041470, 47 µH | TBD | [DigiKey](https://www.digikey.com/en/products?keywords=74404041470) | Iba referencia; related-product snippet na L7983 stránke ukázal 1,20 USD; exact product page a sklad sú TBD |
| C12 | 1 | Referenčná vstupná TVS | SMM4F28A-TR | 0,46 USD | [DigiKey](https://www.digikey.com/number/en/stmicroelectronics/497/SMM4F/62472) | Search snippet; napätie a energia sa musia prepočítať |
| C13 | 2 | Teplotné snímanie | 10 kΩ NTC; TNC0603FTD10K0F391 ako kandidát | 0,31 USD/ks | [Mouser NTC](https://www.mouser.com/c/passive-components/thermistors-ntc/?resistance=10+kOhms) | Search snippet; puzdro, B-hodnota, montáž a počet TBD |
| C14 | 1 | OLED modul | DFRobot DFR0650, SSD1306 0,96" 128×64 I²C | 12,50 EUR bez DPH | [Farnell FI](https://fi.farnell.com/en-FI/dfrobot/dfr0650/oled-display-mod-0-96-128x64-i2c/dp/4308186) | Search snippet; overiť napájanie, I²C adresu a dostupnosť |
| C15 | 1 | Používateľské nastavenie | EC11-kompatibilný enkodér s tlačidlom; exact MPN TBD | TBD | [TME EC11](https://www.tme.eu/en/katalog/encoders_113519/), [Mouser EC11](https://www.mouser.com/c/electromechanical/encoders/?series=EC11) | Pozorované rozpätie 2,62–5,31 USD nie je cenou vybraného MPN |
| C16 | 1 | Laboratórny USB-C kábel | 60 W USB-C cable; 5 A e-marker ak je potrebný | 8,98 USD | [Mouser USB cables](https://www.mouser.com/en/c/wire-cable/cable-assemblies/usb-cables-ieee-1394-cables/?connector+end+a=USB+Type+C) | Search snippet; nie je súčasťou custom PCB BOM; overiť skutočné parametre |
| C17 | 1 | 2-vrstvová PCB prototype | 100×100 mm, až po dokončení layoutu | od 5 USD | [PCBWay](https://www.pcbway.com/pcb_prototype/2_Layer_pcb/100x100mm.html) | Marketingová cena bez options/dopravy; **neobjednávať — Gerbery neexistujú** |

## 2. Chýbajúce položky — cena a MPN sú TBD

Nasledujúce riadky sú zámerne súčasťou BOM, aby bolo vidieť, čo ešte chýba. Nepredstavujú povolenie použiť ľubovoľnú náhradu.

| ID | Kategória | Čo musí byť definované pred kúpou | Cena / zdroj |
|---|---|---|---|
| C18 | Vstupné a výstupné kondenzátory | Dielektrikum, kapacita, napätie, ripple current, ESR, puzdro a počet | TBD po výpočte; referenčné hodnoty v [ST BOM](https://www.st.com/resource/en/bill_of_materials/steval-2stpd01_bom.pdf) |
| C19 | Bočníky a meracie rezistory | Hodnota, výkon, presnosť, TCR, Kelvinovo pripojenie a stratový výkon | TBD; vhodného dodávateľa vybrať po výpočte |
| C20 | Rezistory a malé kondenzátory | Kompletný zoznam podľa schémy, vrátane feedback, pull-up/down a RC filtrov | TBD; presné MPN chýbajú |
| C21 | 3,3 V regulátor | Prúd, drop-out, vstupný rozsah, tepelný odpor a pasíva | TBD; kandidát nebol schválený |
| C22 | Vstupný istiaci a spätnoprúdový prvok | Fuse/eFuse, ideal diode alebo MOSFET topológia, prahy a reakčný čas | TBD; nesmie sa nahradiť iba TVS |
| C23 | Vstupný power-path a bypass MOSFETy | Topológia, back-to-back zapojenie, gate drive, SOA a prúdové obmedzenie | TBD; 20 V bypass je samostatný release gate |
| C24 | Výstupný discharge obvod | Rezistor, MOSFET, výkon a PD časovanie | TBD |
| C25 | Gate/bootstrap a helper obvody | Hodnoty podľa zvolených MOSFETov a kontrolerov | TBD |
| C26 | EMI/EMC prvky | Ferity, filtre, tienenie a ESD stratégia podľa merania | TBD; bez EMC návrhu a testu |
| C27 | VCONN / e-marker podpora | Potrebný obvod a firmvér podľa cieľového prúdu a kabeláže | TBD |
| C28 | Servisný konektor | SWD/UART, mechanická ochrana a bezpečné oddelenie | TBD |
| C29 | Mechanika | Krabička, izolácia, chladič, prípadný ventilátor, montážne prvky | TBD; tepelný návrh chýba |
| C30 | PCB materiál a povrchová úprava | Stackup, hrúbka medi, Tg, povrch, impedance a výrobné pravidlá | TBD; cena PCBWay je iba marketingový východiskový bod |

## 3. Referenčný BOM nie je custom BOM

Oficiálny [STEVAL-2STPD01 BOM](https://www.st.com/resource/en/bill_of_materials/steval-2stpd01_bom.pdf) a [schéma](https://www.st.com/resource/en/schematic_pack/steval-2stpd01_schematic.pdf) obsahujú konkrétne hodnoty pre referenčný 24 V DC-input dual-source adaptér. Tento medzikus má odlišný vstup, topológiu a požiadavky. Referenčné order codes možno použiť ako východisko pre výpočet, nie ako hotový zoznam na zostavenie.

## 4. Cena a obstaranie

- Nesčítavajú sa USD a EUR do jednej sumy bez uvedeného dátumu a kurzu.
- Nie je uvedená celková cena prototypu: BOM je nekompletný a časť cien je iba zo snippetov.
- Pred objednávkou overiť exact MPN, puzdro, množstvo, sklad, MOQ, DPH, dopravu, clo a konečnú cenu v košíku.
- Pri C10 a ďalších silových dieloch nenahrádzať diel iba podľa podobnej kapacity alebo puzdra.
- Evaluation nákup je samostatné rozhodnutie po G0/G1 review; pozri [`evaluation-bom.md`](evaluation-bom.md).

## 5. Aritmetický medzisúčet iba známych cien

Nasledujúce sumy sú iba `quantity × listed unit price` pre vybrané ne-TBD riadky. **Nie sú to celkové ceny prototypu.** Neobsahujú C10, C11, C15, C17–C30, chýbajúce pasíva a mechaniku, dopravu, clo ani prípadnú DPH; niektoré vstupy sú iba search snippety alebo agregátor.

| Mena / rozsah | Zahrnuté ID | Aritmetický medzisúčet |
|---|---|---:|
| USD custom candidate | C01, C02, C04–C09, C12, C13 | 23,99 USD |
| EUR custom candidate | C03, C14 | 14,82 EUR |
| USD optional test accessory | C16 | 8,98 USD |

C17 (PCBWay „from 5 USD“) je zámerne vylúčené, pretože Gerbery neexistujú a ide iba o marketingovú východiskovú cenu. Evaluation položky sa nesčítavajú, pretože ide o alternatívy a niektoré kity obsahujú rovnaké dosky.
