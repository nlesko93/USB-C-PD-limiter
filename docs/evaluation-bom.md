# Evaluation / feasibility BOM

**Revision:** P0.1
**Price snapshot:** 2026-12-18 UTC
**Status:** PROTOTYPE CONCEPT — NOT FOR FABRICATION

> Toto je zoznam možných laboratórnych vývojových prostriedkov, nie návod na zostavenie inline limiteru. Jednotlivé dosky sú alternatívy alebo súčasti rôznych referenčných riešení. Ich prepojenie podľa tohto dokumentu nie je overené a nemusí byť bezpečné.

Strojovo čitateľná verzia: [`evaluation-bom.csv`](evaluation-bom.csv).

## 1. Možné evaluation položky

| ID | Qty | Položka | Účel | Orientačná cena | Zdroj | Dôležitá poznámka |
|---|---:|---|---|---:|---|---|
| E01 | 1 | NUCLEO-G071RB | STM32G071 vývojová doska | 20,21 USD | [DigiKey](https://www.digikey.com/en/products/detail/stmicroelectronics/NUCLEO-G071RB/9739925) | Direct page; stock 942 |
| E02 | 1 | X-NUCLEO-SNK1M1 | STUSB4500 sink evaluation | 28,58 USD | [DigiKey](https://www.digikey.com/en/products/detail/stmicroelectronics/X-NUCLEO-SNK1M1/13971814) | Direct page; stock 72; sink expansion, nie inline limiter |
| E03 | 1 | X-NUCLEO-SRC1M1 | Source expansion pre UCPD/TCPP02 | 27,05 USD | [ST eStore](https://estore.st.com/en/products/ecosystems/stm32-open-development-environment/stm32-nucleo-expansion-boards/stm32-ode-power-drive-hw/x-nucleo-src1m1.html) | Search snippet; stránka uvádzala availability notice |
| E04 | 1 | STEVAL-2STPD01 | Dual-source STPD01 referencia | 158,61 USD | [ST eStore](https://estore.st.com/en/products/evaluation-tools/solution-evaluation-tools/psu-and-converter-solution-eval-boards/dc-dc-converter/steval-2stpd01.html) | Search snippet `$158.61|2u`; cena a množstvo overiť; kit obsahuje NUCLEO-G071RB, preto E01 nepripočítavať duplicitne |
| E05 | 1 | STLINK-V3SET | SWD programovanie a ladenie | 43,66 USD | [DigiKey](https://www.digikey.com/en/products/detail/stmicroelectronics/STLINK-V3SET/9636028) | Search snippet; iný listing ukázal 36,23 USD; overiť exact kit a cenu |
| E06 | 1 | INA226EVM | Meranie V/I na bench | 70,60 USD | [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/INA226EVM/2749419) | Search snippet; optional; nie je integrovaný merací subsystém |
| E07 | 1 | MIKROE-4328 USB-C Sink Click | Alternatívny STUSB4500 modul | 14,00 USD | [MikroE](https://www.mikroe.com/usb-c-sink-click) | Direct page; výrobca uvádza no longer in stock; stránka uvádzala DigiKey 26 ks za 14,00 USD; overiť |
| E08 | 1 | MIKROE-5451 Buck 19 Click | Alternatívny STPD01 modul | 29,00 USD | [MikroE](https://www.mikroe.com/buck-19-click) | Direct page; výrobca uvádza no longer in stock; stránka uvádzala TME 28,62 USD a 0 ks; overiť |
| E09 | 1 | 60 W USB-C test cable | Laboratórne pripojenie | 8,98 USD | [Mouser USB cables](https://www.mouser.com/en/c/wire-cable/cable-assemblies/usb-cables-ieee-1394-cables/?connector+end+a=USB+Type+C) | Search snippet; pre >3 A overiť 5 A e-marker |
| E10 | 1 | EC11 encoder + SSD1306 OLED | UI feasibility | TBD | [TME](https://www.tme.eu/en/katalog/encoders_113519/), [Farnell OLED](https://fi.farnell.com/en-FI/dfrobot/dfr0650/oled-display-mod-0-96-128x64-i2c/dp/4308186) | Vybrať exact moduly; ceny sú v custom candidate BOM |

## 2. Meracie vybavenie — nie je zahrnuté v cene dielov

Pred akýmkoľvek silovým testom treba zabezpečiť aspoň:

- prúdovo obmedzený laboratórny DC zdroj a vhodnú elektronickú záťaž;
- USB-C PD analyzátor schopný zachytiť CC komunikáciu a VBUS;
- osciloskop s vhodnými sondami a diferenciálnym meraním podľa potreby;
- kalibrovaný DMM, tepelnú kameru alebo teplomery;
- istenie, havarijné odpojenie a vhodné vedenie pre vysoký prúd;
- prípadne externé EMC pre-compliance pracovisko.

Presné modely a ceny sú **TBD**. Neboli overené a nie je bezpečné nahradiť ich nešpecifikovaným lacným vybavením.

## 3. Rozhodnutie pred nákupom

1. Schváliť architektúru A alebo B a zoznam skutočne potrebných dosiek.
2. Odstrániť duplicitné MCU dosky; STEVAL-2STPD01 už NUCLEO-G071RB obsahuje.
3. Overiť licencie a dostupnosť PD stackov pre zamýšľanú sink+source úlohu.
4. Pripraviť laboratórny test plan a bezpečnostné opatrenia.
5. Až potom objednať vybrané evaluation položky. Žiadna kombinácia tu uvedených dosiek nie je hotový alebo validovaný inline limiter.
