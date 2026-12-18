# Verification tools

`verify_sources.py` používa iba Python štandardnú knižnicu:

```bash
python3 tools/verify_sources.py
```

Kontroluje konzistenciu `power-budget.csv` a `pdo-policy.csv`, unikátne ID a povinné polia BOM, lokálne Markdown odkazy a XML platnosť SVG diagramov. Neoveruje elektrickú bezpečnosť, schému, PCB, firmvér ani fyzický prototyp.

PDF sa generuje z Markdown/CSV zdrojov v `docs/`. Pri zmene zdrojov treba PDF znovu vygenerovať a skontrolovať text, diakritiku, odkazy a varovanie na každej strane.
