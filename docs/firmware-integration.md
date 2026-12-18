# Firmware integration plan

**Revision:** P0.1
**Status:** PROTOTYPE CONCEPT — NOT FOR FABRICATION

> V tomto balíku nie je integrovaný ani testovaný firmvér. Nasledujúci text je integračný plán a zoznam overených referenčných bodov, nie hotový zdrojový kód pre inline limiter.

## 1. Cieľová softvérová architektúra

| Modul | Zodpovednosť | Požiadavka |
|---|---|---|
| Upstream PD sink driver | STUSB4500 konfigurácia, PDO, negociácia a stav vstupu | Nečakať blokujúco v PD callbackoch |
| Downstream PD source stack | UCPD/TCPP02, source capabilities, RDO a VBUS kontrol | Iba povolené fixed PDO; správne PD časovanie |
| Power supervisor | Stavový automat, power budget, prechody a renegotiation | Výstup OFF počas neistých prechodov |
| PDO policy | Výpočet profilov a prúdov z používateľského limitu | Zaokrúhľovať nadol; overiť kódovanie kontrolera |
| Measurement | INA226/NTC, filtrácia, kalibrácia a plauzibilita | Detekcia neplatných hodnôt a straty komunikácie |
| Fault manager | OVP/OCP/OTP/backfeed hlásenia, latch a servisný reset | Hardvérové ochrany nezávislé od tohto modulu |
| UI | EC11, OLED, nastavenie a zobrazenie chyby | Nastavenie nesmie priamo prepínať silový stupeň |
| Service/logging | SWD/UART diagnostika a verzovanie | Bezpečne oddelené servisné rozhranie; pinout TBD |

## 2. Referenčné zdroje a integračné body

Nasledujúce body boli identifikované v referenčných repozitároch. Nie sú zárukou kompatibility s finálnym hardvérom.

### ST X-CUBE-TCPP

Repo: https://github.com/STMicroelectronics/x-cube-tcpp

- `Projects/STM32G071RB-Nucleo/Applications/USBPD_Sink_1Port` — sink aplikácia a `USBPD_PWR_IF_ReadVA` ako orientačný bod pre meranie.
- `Projects/STM32G071RB-Nucleo/Applications/USBPD_2Ports_Source_Sink` — dvojportová source/sink referencia; `PORT0_PDO_ListSRC`, `USBPD_PWR_IF_SetProfile`, `BSP_USBPD_PWR_VBUSSetVoltage_Fixed`, `BSP_USBPD_PWR_VBUSOn` a `BSP_USBPD_PWR_VBUSOff` sú kandidátske integračné body.
- `Drivers/BSP/X-NUCLEO-SRC1M1` — TCPP02/source board support; treba overiť exact board revíziu a pin mapping.
- Referenčný dual-source adaptér nie je dôkazom, že rovnaký stack zvládne aj požadovaný inline sink+source power path.

### STUSB4500

Repo: https://github.com/usb-c/STUSB4500

- `Update_PDO`, `Update_Valid_PDO_Number` a `Negotiate_5V` sú orientačné body pre PDO konfiguráciu a negociáciu.
- `SW_reset_by_Reg` je orientačný bod pre softvérový reset; reset nesmie obísť hardvérový fault latch.
- Treba overiť I²C adresu, interrupted/alert správanie, napájanie a externý power-path v konkrétnom návrhu.

### STEVAL-2STPD01

- Schéma: https://www.st.com/resource/en/schematic_pack/steval-2stpd01_schematic.pdf
- BOM: https://www.st.com/resource/en/bill_of_materials/steval-2stpd01_bom.pdf
- Referenčný dizajn je 24 V DC-input dual-source riešenie. Nie je drop-in inline limiter a jeho hodnoty sa nesmú nekriticky preniesť.

## 3. PDO politika — referenčný pseudokód

```text
on_limit_changed(new_limit):
    request_controlled_output_disable_and_discharge()
    profiles = calculate_fixed_profiles(new_limit, measured_input_budget)
    remove_profiles_above_input_budget()
    request_pd_renegotiation()
    wait_for_valid_contract_and_stable_measurements()
    enable_output_only_if_all_hardware_checks_pass()

calculate_current(power_limit, voltage):
    raw = power_limit / voltage
    quantized = floor(raw / current_step) * current_step
    return min(quantized, controller_and_cable_current_max)
```

`current_step`, maximálny prúd, PDO kódovanie a povolené profily sa doplnia podľa konkrétnych kontrolerov. Pseudokód nie je implementácia a nemá sa kompilovať ako production firmvér.

## 4. Stavový automat a konkurencia

Povinné stavy: `OFF`, `INPUT_NEGOTIATE`, `INPUT_READY`, `OUTPUT_SAFE_5V`, `ADVERTISE`, `CONTRACT`, `POWER_TRANSITION`, `RUN`, `FAULT`.

- PD stack callbacky majú byť krátke a neblokujúcne; dlhé operácie sa odložia do supervízora.
- Vstupný a výstupný kontrakt majú vlastný stav, ale silový supervízor má jedinú autoritu nad VBUS spínačmi.
- Zmena limitu, detach, reset a porucha sa serializujú; nesmú súbežne meniť PDO a silový stupeň.
- Pri znížení limitu pod aktívny kontrakt sa výstup vypne a renegociuje; samotná zmena reklamovaného PDO nestačí.
- Všetky časové limity, retry počty a debounce hodnoty sú TBD a musia sa overiť PD analyzátorom.
- Watchdog a nezávislé hardvérové ochrany musia viesť do bezpečného stavu aj pri zlyhaní firmvéru.

## 5. Definition of done pre firmvér

- [ ] Schválená licencia a integračná revízia ST stackov.
- [ ] Pinout, clock tree, I²C adresy a board support zodpovedajú skutočnému PCB.
- [ ] Sink+source negociácia prejde PD analyzátorom vrátane attach order prípadov.
- [ ] PDO politika má unit testy pre hranice, zaokrúhľovanie nadol a neplatné vstupy.
- [ ] Všetky stavy a prechody majú testy; žiadne blocking volania v callbackoch.
- [ ] Hardvérové OVP/OCP/OTP/backfeed testy prešli aj pri resete alebo vypnutom MCU.
- [ ] Meranie má kalibráciu, neistotu a detekciu neplatných hodnôt.
- [ ] Sú zdokumentované verzia, hash, build postup a známe obmedzenia.
- [ ] Neexistuje tvrdenie o production readiness bez výsledkov G4 validácie.
