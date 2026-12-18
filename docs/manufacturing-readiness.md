# Manufacturing readiness checklist

**Revision:** P0.1
**Status:** PROTOTYPE CONCEPT — NOT FOR FABRICATION

## 1. Aktuálny stav artefaktov

| Artefakt | Stav v P0.1 | Čo chýba pre release |
|---|---|---|
| Používateľské požiadavky | Draft | Schválený rozsah, limity, prostredie a cieľová cena |
| Architektúra | Kandidát | Nezávislá review a vyriešenie B01–B10 |
| Elektrická schéma | Chýba | Kompletná schéma, pinout, hodnoty a ERC |
| Silové výpočty | Iba ilustratívny model | Účinnosť, straty, SOA, prúd, napätie, ochrany a rezervy |
| PCB layout | Chýba | Stackup, placement, routing, DRC a tepelný návrh |
| Gerbery / drill | Chýbajú | Výstup zo schváleného layoutu a výrobná kontrola |
| Assembly drawing | Chýba | Pick-and-place, orientácia, montáž a kontrola |
| Production BOM | Nekompletný candidate | Presné MPN, hodnoty, množstvá, náhrady a životný cyklus |
| Firmvér | Chýba | Integrovaný zdrojový kód, build, licencie a testy |
| PD protokolové testy | Chýbajú | Analyzátorové protokoly pre všetky stavy a prechody |
| Elektrické a poruchové testy | Chýbajú | Protokoly OVP/OCP/SCP/OTP/backfeed a brown-out |
| Tepelná validácia | Chýba | Merania najhoršieho bodu a schválené rezervy |
| EMC / bezpečnosť | Chýbajú | Posúdenie noriem, pre-compliance a prípadná certifikácia |
| Výrobná kontrola | Chýba | Testovacie body, programovanie, kalibrácia a release kriteriá |
| Schválenie | Neudelené | Zodpovedný hardware, firmware, safety a quality review |

## 2. Release gates

### G0 — Concept review

- Schváliť, či je aktívny sink+source prevodník vôbec vhodný pre požadovaný produkt.
- Rozhodnúť variantu A/B a prvý rozsah fixed PDO.
- Priradiť vlastníkov všetkým blok erom B01–B10.

### G1 — Feasibility evidence

- Overiť pomocné napájanie, PD časovanie, attach order a meranie na schválenom bench.
- Zdokumentovať, čo sa nepodarilo; nezakrývať neúspešné experimenty.
- Až po úspešnom G1 pokračovať custom schémou.

### G2 — Design review

- Kompletná schéma, výpočty, simulácie, PCB a production-candidate BOM.
- Nezávislá hardware a safety review.
- Až potom generovať a objednávať Gerbery.

### G3 — Integrated prototype verification

- Firmvér a hardvér majú rovnakú identifikovateľnú revíziu.
- Prejsť funkčné, limitné a základné poruchové testy.
- Všetky FAIL majú root cause a opravenú revíziu.

### G4 — Validation

- Tepelné, dlhodobé, EMC, kompatibilitné a bezpečnostné overenie.
- Kalibrácia a meracia neistota sú zdokumentované.
- Známe obmedzenia sú uvedené v používateľskej dokumentácii.

### G5 — Manufacturing release

- Schválené Gerbery, assembly drawing, production BOM, test postup a firmvér.
- Schválení zodpovední reviewer-i a sledovateľnosť revízií.
- **P0.1 nespĺňa G5 a nesmie sa použiť na výrobu.**

## 3. Zákaz skrátenia cesty

Nesmú sa vynechať silové výpočty, nezávislé ochrany, PD analyzátor, poruchové testy alebo tepelná validácia iba preto, že diely sú dostupné alebo že referenčný kit funguje v inom zapojení. Dostupnosť dielu nie je dôkaz vhodnosti návrhu.
