# USB-C PD Limiter — prototype specification

**Document:** USB-C-PD-Limiter / prototype specification
**Revision:** P0.1
**Date / price snapshot:** 2026-12-18 UTC
**Status:** PROTOTYPE CONCEPT — NOT FOR FABRICATION
**Language:** Slovak with English part numbers and technical terms

> **DÔLEŽITÉ:** Tento dokument je inžiniersky koncept a podklad na posúdenie uskutočniteľnosti. Nie je to schválená výrobná dokumentácia, návod na zostavenie ani potvrdenie bezpečnosti. Neobsahuje overenú schému, PCB, Gerbery, kompletný výrobný BOM, integrovaný firmvér ani výsledky tepelných, EMC a bezpečnostných skúšok. Nepripájajte podľa neho bežný spotrebný prístroj. Všetky napájacie a poruchové skúšky smie vykonávať iba kvalifikovaný pracovník s vhodným meracím vybavením.

## 1. Účel a rozsah

Požiadavkou je samostatný medzikus medzi bežnou USB-C PD nabíjačkou a bežným USB-C zariadením. Používateľ si má nastaviť maximálny výkon, ktorý môže zariadenie odoberať. Stačí nabíjanie, bez USB dát. Cieľová trieda je približne 60 W na vstupe.

Tento balík definuje kandidátsku architektúru, požiadavky, orientačný výkonový rozpočet, rozhrania, kandidátske diely, verejne dostupné cenové zdroje a plán overenia. Nevyhlasuje, že navrhovaná architektúra je už funkčný alebo bezpečný výrobok.

### 1.1 Prvý prototyp — plánovaný rozsah

- aktívny medzikus s dvoma samostatnými PD zmluvami: upstream sink a downstream source;
- iba fixed PDO profily; bez PPS, EPR, USB dát, Alternate Modes a proprietárnych rýchlonabíjacích protokolov;
- výstupné napätia 5 V, 9 V a 15 V; 20 V iba po samostatnom overení prúdovej obmedzenej bypass vetvy;
- začiatočný cieľ maximálne 45 W na výstupe; plánovací strop približne 50 W zo 60 W vstupu nie je garantovaný;
- nezávislé hardvérové OVP, OCP, OTP a ochrana proti spätnému prúdu;
- používateľské rozhranie: rotačný enkodér s tlačidlom, OLED displej a servisné rozhranie.

### 1.2 Čo dokument explicitne nesľubuje

- plynulú reguláciu ľubovoľného počtu wattov na výstupe;
- 60 W výstupu zo 60 W vstupu;
- kompatibilitu so všetkými nabíjačkami, káblami a zariadeniami;
- výrobnú, EMC alebo bezpečnostnú zhodu;
- hotový zostaviteľný prototyp podľa tohto PDF.

## 2. Prečo nestačí pasívny kábel alebo PD trigger

USB-C PD si zdroj a spotrebič dohadujú po CC vodičoch. Pasívny medzikus nemôže nezávisle zmeniť reklamované profily zdroja ani požiadavku spotrebiča. Wattmeter iba meria, PD trigger iba žiada profil ako sink a jednoduché odpojenie napájania nie je riadené PD obmedzenie. Požadovaná funkcia preto vyžaduje aktívny prevodník protokolu a riadenú silovú cestu.

| Riešenie | Čo vie | Prečo nesplní požiadavku |
|---|---|---|
| Pasívny USB-C kábel | Prenesie napájanie a signály | Nezmení PD kontrakt |
| PD trigger / sink modul | Vyžiada napätie pre vlastný výstup | Nie je downstream source pre bežné zariadenie |
| USB-C wattmeter | Meria V, A alebo W | Neobmedzí výkon podľa nastavenia |
| Aktívny inline prevodník | Má vlastný sink a source kontrakt | Kandidát; vyžaduje silový návrh, firmvér a validáciu |

## 3. Kandidátska architektúra

### 3.1 Varianta A — odporúčaná na posúdenie uskutočniteľnosti

- **Vstupný PD sink:** STUSB4500 alebo ekvivalent s externým riadeným power-path spínačom.
- **Silová cesta:** vstupná ochrana, meranie prúdu, programovateľný buck STPD01 a výstupný VBUS spínač s vybíjaním.
- **Výstupný PD source:** STM32G071 UCPD s TCPP02-M18 a príslušným ST stackom.
- **Supervízor:** STM32G071 alebo samostatný MCU; koordinácia oboch kontraktov, PDO politika, meranie, používateľské rozhranie a fault latch.
- **Meranie:** INA226 na vstupe a výstupe alebo ekvivalent; presný počet a rozsah bočníkov je TBD po návrhu.
- **Pomocné napájanie:** L7983PU50R kandidát na 5 V rail a vhodný 3,3 V regulátor; musí fungovať aj pri počiatočnom 5 V vstupe.
- **Ochrany:** TCPP02 na výstupe, vstupné TVS/prepólové a spätnoprúdové riešenie, nezávislé OVP/OCP/OTP obvody.
- **UI:** EC11-kompatibilný enkodér s tlačidlom, SSD1306 OLED, NTC snímače.

Varianta A znižuje nároky na downstream PD stack, ale STUSB4500 nie je kompletný inline limiter. Externý power path, pomocné napájanie a koordinácia s druhým PD portom zostávajú navrhovou úlohou.

### 3.2 Varianta B — alternatíva s vyšším rizikom firmvéru

Dva UCPD porty na vhodnom STM32, TCPP01/TCPP02 a externé silové prvky. Výhodou je jednotnejší PD stack; nevýhodou je integrácia sink+source role, časovanie, licencií a dostupnosť referenčného firmvéru. Nie je schválená ako východisková varianta.

### 3.3 Bloková schéma

```text
PD charger -> input protection -> STUSB4500 sink -> controlled input rail
                                                   |
                                            V/I + NTC sensing
                                                   |
                              STPD01 buck / bypass TBD
                                                   |
                         output VBUS switch + discharge -> TCPP02 -> USB-C load
                                                   |
STM32 supervisor <--> downstream UCPD/source <-----+
       |             |             |             |
     INA226        NTC           EC11          OLED

CC is required on both ports. USB data lines are intentionally unconnected.
No direct input-output VBUS connection except a separately validated,
current-limited bypass. All thresholds and component values are TBD.
```

Editovateľné diagramy sú v `docs/diagrams/architecture.svg` a `docs/diagrams/state-machine.svg`.

## 4. Otvorené technické blokery

Tieto body musia byť uzavreté pred kreslením výrobnej schémy alebo objednaním custom PCB.

| ID | Otvorený problém | Dôvod a požadovaný dôkaz |
|---|---|---|
| B01 | Koordinácia dvoch nezávislých PD kontraktov | Vstupný sink a výstupný source sa musia dohodnúť bez časových a napäťových kolízií; overiť PD analyzátorom. |
| B02 | Poradie pripojenia a dead-battery štart | Pomocný rail a MCU musia štartovať zo 5 V aj vyšších PDO; definovať bezpečný stav pri ľubovoľnom poradí pripojenia. |
| B03 | STPD01 je iba buck | Minimálne vstupné napätie je 6 V; nedokáže regulovať 20 V výstup z 20 V vstupu. 5 V vstup a 20 V bypass vyžadujú iný návrh. |
| B04 | Zníženie limitu počas aktívneho kontraktu | Výstup sa musí bezpečne vypnúť/vybiť, renegociovať a až potom znova povoliť; nesmie vzniknúť neriadený prepätíový alebo nadprúdový stav. |
| B05 | Prúdové obmedzenie a dynamika | STPD01 má programovateľný limit po 50 mA; treba overiť presnosť, reakciu, OCP a spoluprácu s PD RDO. |
| B06 | Kabeláž, e-marker a VCONN | Nad 3 A je potrebný vhodný 5 A e-marked kábel a správne riešenie VCONN; orientácia konektora a detekcia schopností sú TBD. |
| B07 | Spätný prúd a vybíjanie VBUS | Hardvér musí zabrániť napájaniu vstupu z výstupu a musí vybiť výstup podľa PD požiadaviek. |
| B08 | Tepelný a PCB návrh | Straty, medené plochy, chladenie, konektory a bočníky musia byť dimenzované a merané; zatiaľ nie sú výpočty ani layout. |
| B09 | ST stack a licencia | Referenčný firmvér pre adapter nie je automaticky použiteľný pre sink+source inline prevodník; treba posúdiť licencia a integračné body. |
| B10 | EMC, bezpečnosť a regulatórne požiadavky | Potrebné posúdenie pre konečný výrobok; tento balík neobsahuje certifikáciu ani pre-compliance výsledky. |

## 5. Elektrické požiadavky a rozhrania

Hodnoty označené TBD nie sú návrhové hodnoty na okamžité použitie.

| Parameter | Plánovaná požiadavka | Stav / overenie |
|---|---|---|
| Vstup | USB-C PD fixed PDO, prednostne 20 V; podpora 5/9/15/20 V podľa dostupnosti | Kandidát; PD analyzátor |
| Výstup | 5 V safe state a limited fixed PDO 5/9/15 V | Kandidát; 20 V iba po schválení bypassu |
| Vstupný výkon | Cieľová trieda 60 W | Nie garantovaný výstupný výkon |
| Výstupný výkon | Prvý prototyp do 45 W; plánovací strop okolo 50 W | Závisí od účinnosti, prúdu a tepelného návrhu |
| Nastavenie limitu | Používateľom voliteľné diskrétne úrovne; navrhnúť 15/30/45 W, prípadne 50 W | Presný rozsah a krok TBD |
| Meranie | Vstupné a výstupné V/I, výpočet W, NTC teplota | Kalibrácia a neistota TBD |
| USB data | Nepripojené v prvej verzii | CC zostáva povinné |
| OVP / OCP / SCP / OTP | Nezávislé hardvérové vypnutie a latch | Prahy a oneskorenia TBD |
| Spätný prúd | Blokovanie v oboch smeroch podľa stavu | Schéma a skúška chýbajú |
| Poruchový stav | Výstup OFF, VBUS discharge, signalizácia chyby | Presné PD časovanie TBD |
| Servis | SWD/UART, iba oddelené a bezpečné pripojenie | Pinout a izolácia TBD |

### 5.1 Pravidlá silovej cesty

1. Výstup je pri štarte, zmene profilu a poruche vypnutý a vybitý.
2. Vstupný a výstupný VBUS sa nesmú priamo spojiť; výnimkou môže byť iba samostatne validovaná prúdovo obmedzená bypass vetva.
3. Prepínanie zdrojov musí byť break-before-make; presné oneskorenia sa overia osciloskopom a PD analyzátorom.
4. OVP, OCP, OTP a spätnoprúdová ochrana nesmú závisieť iba od MCU alebo firmvéru.
5. Všetky prahy, zvlnenie, presnosť merania, teplotné rezervy a izolačné vzdialenosti sa doplnia po výpočtoch a meraniach.

## 6. Orientačný výkonový rozpočet

Použitý je zjednodušený model:

```text
P_in = P_out / η + P_aux
P_out,max ≈ η × (P_in − P_aux)
```

Ilustratívne predpoklady: `η = 0,88`, `P_aux = 2 W`. Nie sú to namerané hodnoty. Do skutočného návrhu treba pridať straty konektorov, bočníkov, cievky, spínačov, rezervu a tepelné obmedzenie.

| P_out | Vypočítané P_in pri η=0,88 a P_aux=2 W | Prúd pri 20 V vstupe | Poznámka |
|---:|---:|---:|---|
| 15 W | 19,05 W | 0,95 A | Ilustratívne |
| 30 W | 36,09 W | 1,80 A | Ilustratívne |
| 45 W | 53,14 W | 2,66 A | Prvý prototyp |
| 50 W | 58,82 W | 2,94 A | Bez rezervy; nie garantované |
| 60 W | 70,18 W | 3,51 A | Zo 60 W vstupu nerealizovateľné |

Z 60 W vstupu vychádza teoreticky približne 51 W podľa tohto zjednodušeného modelu. Pre prvý prototyp je preto rozumné hodnotiť 45 W a nie sľubovať 60 W výstupu. Strojovo čitateľný model je v [`power-budget.csv`](power-budget.csv).

## 7. PDO a prúdová politika

Konzervatívna ilustrácia pre programovateľný buck s krokom 50 mA:

```text
I = min(I_max, floor((P_limit / V) / 0,05) × 0,05)
```

Skutočný PD PDO/RDO kód môže mať iné rozlíšenie; pred implementáciou treba overiť 10 mA/50 mA kódovanie a rozsah konkrétneho kontrolera. Vždy sa zaokrúhľuje nadol, nie nahor.

| Nastavený limit | 5 V profil | 9 V profil | 15 V profil | 20 V profil* |
|---:|---:|---:|---:|---:|
| 15 W | 3,00 A / 15,00 W | 1,65 A / 14,85 W | 1,00 A / 15,00 W | 0,75 A / 15,00 W |
| 30 W | 3,00 A / 15,00 W | 3,00 A / 27,00 W | 2,00 A / 30,00 W | 1,50 A / 30,00 W |
| 45 W | 3,00 A / 15,00 W | 3,00 A / 27,00 W | 3,00 A / 45,00 W | 2,25 A / 45,00 W |
| 50 W | 3,00 A / 15,00 W | 3,00 A / 27,00 W | 3,00 A / 45,00 W | 2,50 A / 50,00 W |

\* 20 V výstup nie je v prvom prototypu povolený bez samostatne validovaného bypassu. Pri nižších napätiach nemusí byť nastavený wattážny limit dosiahnuteľný kvôli prúdovému stropu. Strojovo čitateľná tabuľka je v `docs/pdo-policy.csv`.

## 8. Požadovaný stavový automat

```text
OFF → INPUT_NEGOTIATE → INPUT_READY → OUTPUT_SAFE_5V → ADVERTISE
     → CONTRACT → POWER_TRANSITION → RUN
                                      ↓
                                    FAULT
```

| Stav | Povinné správanie | Podmienka prechodu |
|---|---|---|
| OFF | Vstupný a výstupný VBUS v bezpečnom stave; výstup vybitý | Pomocné napájanie a self-test v poriadku |
| INPUT_NEGOTIATE | Upstream sink žiada vhodný fixed PDO | Platný explicitný kontrakt a dostatočný rozpočet |
| INPUT_READY | Kontrola V/I, teploty a dostupného výkonu | Všetky vstupné podmienky splnené |
| OUTPUT_SAFE_5V | Iba bezpečný 5 V attach stav, ak je hardvér pripravený | Downstream source stack pripravený |
| ADVERTISE | Reklamovať iba vypočítané a povolené profily | Stabilný 5 V stav |
| CONTRACT | Overiť RDO, napätie, prúd a smer požiadavky | Platný kontrakt v rámci limitu |
| POWER_TRANSITION | VBUS OFF → nastaviť silový stupeň → čakať na stabilitu → VBUS ON | Merania a časovanie v tolerancii |
| RUN | Nepretržite merať V/I/teplotu a kontrolovať limit | Žiadna porucha |
| FAULT | Hardvérové vypnutie, discharge, latch a signalizácia | Iba kontrolovaný servisný reset po odstránení príčiny |

Zníženie limitu pod aktívny kontrakt vyžaduje `RUN → POWER_TRANSITION/OFF → renegotiation → RUN`; nesmie sa iba zmeniť číslo na displeji. Strata vstupu, OVP, OCP, SCP alebo OTP vyžaduje okamžitý riadený prechod do FAULT/OFF. Presné PD časovanie musí byť overené analyzátorom.

## 9. Podklady pre hardvérový návrh

Toto sú požiadavky na ďalší návrh, nie hotová schéma.

- dimenzovať konektory, káble, cievku, MOSFETy, bočníky a PCB na skutočný prúd vrátane rezervy;
- navrhnúť vstupnú TVS/istič/eFuse, ochranu proti prepólovaniu, spätnému prúdu a inrush;
- navrhnúť výstupný VBUS spínač, rýchle OCP/SCP, OVP, vybíjanie a nezávislý OTP;
- použiť Kelvinovo meranie a vhodné bočníky; kalibrovať INA226 alebo ekvivalent;
- navrhnúť pomocné 5 V a 3,3 V raily so štartom zo 5 V vstupu;
- vyriešiť CC orientáciu, VCONN a e-marker; nepredpokladať, že každý USB-C kábel zvládne 5 A;
- navrhnúť high-current loops, tepelné via, medené plochy a chladenie; posúdiť izoláciu a vzdialenosti podľa cieľového prostredia;
- dopracovať ESD/EMI filtráciu a pre-compliance meranie;
- uviesť presné hodnoty všetkých pasívnych súčiastok až po simulácii a výpočte.

## 10. BOM a ceny

Pozri `docs/bom.md`, `docs/bom.csv`, `docs/evaluation-bom.md`, `docs/evaluation-bom.csv` a `docs/price-sources.md`.

BOM má dve oddelené časti:

1. **Evaluation / feasibility hardware:** objednateľné vývojové dosky a moduly na laboratórne posúdenie; nie je to funkčný inline limiter a nie všetky položky sa majú kupovať naraz.
2. **Custom PCB candidate BOM:** hlavné kandidátske diely a explicitné TBD položky. Nie je kompletný ani výrobný.

Cenový snapshot je z 2026-12-18 UTC. Ceny pochádzajú z verejných produktových stránok alebo search snippetov, nie z live cenovej ponuky. Zachovávajú pôvodnú menu; DPH, doprava, sklad, minimálny odber a konečná cena v košíku sa musia overiť. Neexistuje zodpovedne spočítaná celková cena custom prototypu, pretože chýbajú hodnoty a presné MPN pasívnych a mechanických dielov.

## 11. Fázy prototypu a release gates

| Fáza | Práca | Výstup / exit kritérium |
|---|---|---|
| G0 — koncept | Táto dokumentácia | Schválené požiadavky a architektúra po technickej revízii |
| G1 — feasibility bench | Vývojové dosky, merania PD časovania a pomocných railov | Písomný dôkaz, že sink+source koordinácia je uskutočniteľná |
| G2 — custom design | Schéma, výpočty, simulácie, PCB a kompletný BOM | Nezávislá hardware review; až potom Gerbery |
| G3 — firmvér | Integrácia PD stackov, supervízor, fault handling | Testy na bench hardvéri; žiadne blocking volania v PD callbackoch |
| G4 — validácia | Test plan, tepelné, poruchové, EMC a kompatibilitné merania | Protokoly s nameranými hodnotami a neistotou |
| G5 — release | Výrobná dokumentácia a schválenie | Až po uzavretí všetkých blok erov; tento balík G5 nespĺňa |

## 12. Chýbajúce výrobné artefakty

- schválená elektrická schéma a pinout;
- výpočty silovej časti, ochrán, pomocného zdroja a tepelného návrhu;
- PCB layout, stackup, Gerbery, drill a pick-and-place;
- kompletný výrobný BOM s presnými MPN, hodnotami a schválenými náhradami;
- assembly drawing a overený montážny postup;
- integrovaný a testovaný firmvér vrátane licencií;
- výsledky PD, elektrických, poruchových, tepelných, EMC a bezpečnostných skúšok;
- schválenie na výrobu.

Detailný checklist je v `docs/manufacturing-readiness.md`. **Neobjednávajte custom PCB ani výrobnú dávku na základe revízie P0.1.**

## 13. Plán overenia

Pozri `docs/test-plan.md`. Plán obsahuje vstupné a výstupné PD testy, limity, zmenu limitu počas behu, stratu vstupu, spätný prúd, poruchy, teplotu, EMC a kompatibilitu. Poruchové a vysokovýkonnostné skúšky patria do laboratória s prúdovo obmedzeným zdrojom, elektronickou záťažou, vhodným istením a havarijným odpojením.

## 14. Referencie

- ST, STEVAL-2STPD01 schematic: https://www.st.com/resource/en/schematic_pack/steval-2stpd01_schematic.pdf
- ST, STEVAL-2STPD01 BOM: https://www.st.com/resource/en/bill_of_materials/steval-2stpd01_bom.pdf
- ST, STPD01 datasheet: https://www.st.com/resource/en/datasheet/stpd01.pdf
- ST, TCPP02-M18 datasheet: https://www.st.com/resource/en/datasheet/tcpp02-m18.pdf
- ST, X-CUBE-TCPP firmvér: https://github.com/STMicroelectronics/x-cube-tcpp
- ST, STUSB4500 firmvér: https://github.com/usb-c/STUSB4500
- USB Implementers Forum, USB Power Delivery: https://www.usb.org/documents

Referencie slúžia na ďalší inžiniersky návrh. Hodnoty z referenčného STEVAL dizajnu sa nesmú bez výpočtu skopírovať do inline limiteru.

## 15. Revízna história

| Revízia | Dátum | Popis |
|---|---|---|
| P0.1 | 2026-12-18 | Prvý prototype concept balík; bez výrobného release a bez hardvérovej validácie |
