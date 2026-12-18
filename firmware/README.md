# Firmware

**Status: PROTOTYPE CONCEPT — NOT FOR FABRICATION**

V tejto revízii nie je integrovaný firmvér, binary ani build systém. Pozri [`../docs/firmware-integration.md`](../docs/firmware-integration.md) pre integračný plán.

## Kandidátske referencie

- [ST X-CUBE-TCPP](https://github.com/STMicroelectronics/x-cube-tcpp)
- [STUSB4500](https://github.com/usb-c/STUSB4500)
- [STM32G071 Nucleo PD aplikácie](https://github.com/STMicroelectronics/x-cube-tcpp/tree/main/Projects/STM32G071RB-Nucleo/Applications)

Pred implementáciou treba schváliť hardvérovú architektúru, pinout, licencie ST stackov a sink+source integračný prístup. Referenčný source adaptér alebo sink aplikácia samy o sebe nevytvárajú bezpečný inline limiter.

## Minimálne budúce moduly

- upstream PD sink driver;
- downstream PD source stack;
- jediný supervízor silových prechodov;
- PDO politika so zaokrúhľovaním nadol;
- meranie, kalibrácia a plauzibilita;
- nezávislý fault latch a watchdog;
- EC11/OLED používateľské rozhranie;
- unit testy PDO politiky a protokolové testy na PD analyzátore.

Žiadny z týchto modulov nie je v P0.1 implementovaný ani testovaný.
