# Reference designs and evaluated alternatives

**Snapshot:** 2026-12-18 UTC
**Status:** engineering references only

## 1. ST reference material

- [STEVAL-2STPD01 schematic](https://www.st.com/resource/en/schematic_pack/steval-2stpd01_schematic.pdf)
- [STEVAL-2STPD01 bill of materials](https://www.st.com/resource/en/bill_of_materials/steval-2stpd01_bom.pdf)
- [STPD01 datasheet](https://www.st.com/resource/en/datasheet/stpd01.pdf)
- [TCPP02-M18 datasheet](https://www.st.com/resource/en/datasheet/tcpp02-m18.pdf)
- [X-CUBE-TCPP](https://github.com/STMicroelectronics/x-cube-tcpp)
- [STUSB4500 firmware](https://github.com/usb-c/STUSB4500)

STEVAL-2STPD01 je referenčný dual-source adaptér so 24 V DC vstupom. Obsahuje konkrétne hodnoty, napríklad XAL6060-103MEB 10 µH / 7 A a STL11N3LLH6, ale tieto hodnoty nie sú automaticky vhodné pre navrhovaný inline medzikus.

## 2. Dr. PD — vyhodnotené a zamietnuté ako základ

Repo: https://github.com/ucdevices/drpd

Dr. PD bol posúdený ako analyzátor/programovateľný sink. Neimplementuje požadované dva nezávislé PD kontrakty ani riadený inline power path medzi nabíjačkou a bežným downstream zariadením. Preto nie je použitý ako základ tohto návrhu.

## 3. Pravidlá použitia referencií

- Referenčná schéma nie je schválená schéma tohto projektu.
- Referenčný BOM nie je kompletný custom BOM.
- Referenčný firmvér nie je testovaný firmvér tohto projektu.
- Každá hodnota a integračný bod musí prejsť výpočtom, review a meraním na cieľovom hardvéri.
