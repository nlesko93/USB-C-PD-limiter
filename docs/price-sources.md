# Price sources and procurement caveats

**Snapshot date:** 2026-12-18 UTC
**Status:** indicative public-web prices, not quotations

## 1. Metodika

- Ceny boli zachytené z verejných produktových stránok alebo z výsledkov vyhľadávania. Nie sú to live API ponuky ani rezervovaný sklad.
- `Direct page` znamená, že produktová stránka poskytla cenu a často aj sklad. `Search snippet` znamená nižšiu dôveryhodnosť a nutnosť opätovného overenia.
- Pôvodná mena sa zachováva. Nebola použitá žiadna konverzia ani zmiešaná celková suma.
- DPH, doprava, clo, MOQ, balenie, sklad a konečná cena v košíku sa môžu líšiť podľa krajiny a dátumu.
- Ceny slúžia na hrubé plánovanie feasibility fázy, nie na výrobný nákup.

## 2. Direct-page captures

| Part | Captured price | Captured stock | Source |
|---|---:|---:|---|
| STPD01PUR | 2,32 EUR | 1 842 | [DigiKey BE](https://www.digikey.be/en/products/detail/stmicroelectronics/STPD01PUR/13592596) |
| STUSB4500QTR | 2,22 USD | 36 039 | [DigiKey](https://www.digikey.com/en/products/detail/stmicroelectronics/STUSB4500QTR/9092189) |
| TCPP02-M18 | 1,79 USD | 14 836 | [DigiKey](https://www.digikey.com/en/products/detail/stmicroelectronics/TCPP02-M18/15295957) |
| L7983PU50R | 2,56 USD | 3 677 | [DigiKey](https://www.digikey.com/en/products/detail/stmicroelectronics/L7983PU50R/13536976) |
| USB4085-GF-A | 0,91 USD | 134 673 | [DigiKey](https://www.digikey.com/en/products/detail/gct/USB4085-GF-A/2073-USB4085-GF-ACT-ND/9859733) |
| NUCLEO-G071RB | 20,21 USD | 942 | [DigiKey](https://www.digikey.com/en/products/detail/stmicroelectronics/NUCLEO-G071RB/9739925) |
| X-NUCLEO-SNK1M1 | 28,58 USD | 72 | [DigiKey](https://www.digikey.com/en/products/detail/stmicroelectronics/X-NUCLEO-SNK1M1/13971814) |
| ESDA25P35-1U1M | 0,54 USD | 125 222 | [DigiKey](https://www.digikey.com/en/products/detail/stmicroelectronics/ESDA25P35-1U1M/6230124) |
| MIKROE-4328 USB-C Sink Click | 14,00 USD | manufacturer 0; page listed DigiKey 26 | [MikroE](https://www.mikroe.com/usb-c-sink-click) |
| MIKROE-5451 Buck 19 Click | 29,00 USD | manufacturer 0; page listed TME 0 | [MikroE](https://www.mikroe.com/buck-19-click) |

Stock je iba snapshot, nie rezervácia. Pri STPD01PUR sa daňový režim lokalizovanej stránky musí overiť v košíku; nepoužíva sa ako daňový výpočet.

## 3. Search-snippet alebo aggregator captures

| Item | Captured indication | Source | Required action |
|---|---:|---|---|
| 74404041470 | 1,20 USD related-product snippet; sklad neistý | [DigiKey L7983 page](https://www.digikey.com/en/products/detail/stmicroelectronics/L7983PU50R/13536976) | Iba referencia; exact inductor page a dostupnosť TBD |
| STM32G071RBT6 | 3,94 USD | [DigiKey](https://www.digikey.com/en/products/detail/stmicroelectronics/STM32G071RBT6/9749146) | Overiť direct page a exact MPN |
| TCPP01-M12 | 0,96 USD | [DigiKey](https://www.digikey.com/en/products/detail/stmicroelectronics/TCPP01-M12/10494923) | Iba alternatíva pre variantu B; nezarátavať do varianty A |
| INA226AIDGSR | 3,19 USD | [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/INA226AIDGSR/2687236) | Overiť direct page |
| INA226EVM | 70,60 USD | [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/INA226EVM/2749419) | Search snippet; direct open zlyhal; overiť exact EVM listing |
| STLINK-V3SET | 43,66 USD; iný listing 36,23 USD | [DigiKey](https://www.digikey.com/en/products/detail/stmicroelectronics/STLINK-V3SET/9636028) | Overiť obsah kita a cenu |
| STL11N3LLH6 | 1,56 USD aggregator | [DigiKey](https://www.digikey.com/en/products/detail/stmicroelectronics/STL11N3LLH6/2612166) | Overiť direct page; agregátor nie je ponuka |
| SMM4F28A-TR | 0,46 USD | [DigiKey](https://www.digikey.com/number/en/stmicroelectronics/497/SMM4F/62472) | Search snippet; automated direct access bol blokovaný; overiť ručne a elektrickú vhodnosť |
| X-NUCLEO-SRC1M1 | 27,05 USD | [ST eStore](https://estore.st.com/en/products/ecosystems/stm32-open-development-environment/stm32-nucleo-expansion-boards/stm32-ode-power-drive-hw/x-nucleo-src1m1.html) | Overiť availability notice a cenu |
| STEVAL-2STPD01 | `$158.61|2u` snippet | [ST eStore](https://estore.st.com/en/products/evaluation-tools/solution-evaluation-tools/psu-and-converter-solution-eval-boards/dc-dc-converter/steval-2stpd01.html) | Nejasná quantity/price syntax; overiť v košíku |
| DFR0650 OLED | 12,50 EUR bez DPH | [Farnell FI](https://fi.farnell.com/en-FI/dfrobot/dfr0650/oled-display-mod-0-96-128x64-i2c/dp/4308186) | Overiť DPH, dopravu a sklad |
| 10 kΩ NTC | 0,31 USD snippet | [Mouser](https://www.mouser.com/c/passive-components/thermistors-ntc/?resistance=10+kOhms) | Vybrať exact MPN a overiť cenu |
| EC11 varianty | 2,62–5,31 USD podľa MPN | [TME](https://www.tme.eu/en/katalog/encoders_113519/), [Mouser](https://www.mouser.com/c/electromechanical/encoders/?series=EC11) | Nie je cena jedného vybraného dielu |
| 60 W USB-C cable | 8,98 USD snippet | [Mouser](https://www.mouser.com/en/c/wire-cable/cable-assemblies/usb-cables-ieee-1394-cables/?connector+end+a=USB+Type+C) | Overiť prúd a e-marker |
| PCBWay 100×100 mm 2-layer | advertised from 5 USD | [PCBWay](https://www.pcbway.com/pcb_prototype/2_Layer_pcb/100x100mm.html) | Options/doprava extra; neobjednávať bez Gerberov |

## 4. Cena, ktorú nemožno uviesť

Celková cena custom prototypu je **TBD**. Chýbajú kompletné hodnoty a MPN pasívnych súčiastok, magnetík, ochrán, mechaniky a PCB stackupu. Uvedenie jednej „celkovej ceny“ by preto bolo zavádzajúce. Rovnako sa nespočítava evaluation nákup bez predchádzajúceho výberu architektúry, pretože niektoré dosky sú alternatívy a STEVAL kit už obsahuje NUCLEO.
