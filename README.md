# USB-C PD Limiter

Prototypový projekt samostatného aktívneho USB-C Power Delivery medzikusu pre nabíjanie bez dátového prenosu. Cieľom je používateľom nastaviť horný limit výkonu odovzdávaného pripojenému USB-C spotrebiču.

## Stav projektu

Projekt je v ranom koncepčnom štádiu. Zatiaľ neobsahuje overenú výrobnú schému, PCB podklady ani odskúšaný firmware. Dokumentácia v tomto repozitári nesmie byť použitá ako samostatný návod na výrobu alebo pripojenie drahého spotrebiča.

Plánovaný prototyp používa dva nezávislé PD porty: vstupný sink a výstupný source, medzi ktorými je riadený výkonový stupeň s meraním a ochranami.

## Bezpečnosť

- Nepripájajte prototyp priamo k telefónu, notebooku ani inému drahému zariadeniu.
- Prvé testy vykonávajte s prúdovo obmedzeným laboratórnym zdrojom a elektronickou záťažou.
- 60 W výstup nie je možné trvalo získať zo 60 W vstupu po započítaní strát meniča a vlastnej spotreby.
- Výrobná verzia vyžaduje dokončený elektrický návrh, PCB layout, firmware, tepelné overenie a posúdenie zhody.

## Dokumentácia

Prototypová dokumentácia, BOM a PDF budú doplnené v samostatnej vetve a pull requeste.
