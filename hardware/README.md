# Hardware

**Status: PROTOTYPE CONCEPT — NOT FOR FABRICATION**

V tejto revízii nie je elektrická schéma, pinout, PCB layout, stackup, Gerber, drill, pick-and-place ani assembly drawing. Adresár obsahuje iba projektové podklady a odkazy na blokové diagramy v `../docs/diagrams/`.

## Čo musí vzniknúť pred výrobou

- schválená schéma s presnými hodnotami a pinoutom;
- výpočty silovej cesty, pomocného zdroja, ochrán, merania a tepelných strát;
- simulácie a nezávislá hardware review;
- PCB layout s DRC, stackupom, high-current routingom a tepelným návrhom;
- Gerbery, drill, pick-and-place a assembly drawing;
- kompletný production BOM s exact MPN a schválenými náhradami;
- overené testovacie body a výrobný test postup.

## Referencie

- [Prototype specification](../docs/prototype-specification.md)
- [Candidate BOM](../docs/bom.md)
- [Manufacturing readiness](../docs/manufacturing-readiness.md)
- [STEVAL-2STPD01 schematic](https://www.st.com/resource/en/schematic_pack/steval-2stpd01_schematic.pdf)
- [STEVAL-2STPD01 BOM](https://www.st.com/resource/en/bill_of_materials/steval-2stpd01_bom.pdf)

Referenčný STEVAL je 24 V DC-input dual-source riešenie, nie hotový inline limiter. Neobjednávajte PCB podľa revízie P0.1.
