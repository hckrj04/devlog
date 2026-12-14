# devlog

`devlog` är ett litet terminalprogram (CLI) i Python för att snabbt spara utvecklingsanteckningar.

Programmet är medvetet enkelt: en enda Python-fil, inga externa beroenden, och all data sparas lokalt i en JSON-fil.

## Vad programmet gör

- `add` sparar en anteckning med datum och tid
- `list` visar alla anteckningar (senaste först)
- `search` söker efter ett ord i anteckningarna
- Om du inte anger något kommando visas hjälptext

## Krav

- Python 3 installerat

Kontrollera att Python finns:

```bash
python --version
```

(På vissa system heter kommandot `python3` istället för `python`.)

## Så kör du programmet

Kör kommandona i projektmappen:

```bash
cd /home/hckrj/python/devlog
```

### Lägg till en anteckning

```bash
python devlog.py add "Fixade en bugg i inloggningen"
```

### Visa alla anteckningar

```bash
python devlog.py list
```

### Sök bland anteckningar

```bash
python devlog.py search bugg
```

### Visa hjälp

```bash
python devlog.py
```

## Hur data sparas

Anteckningar sparas i filen `devlog.json` i samma mapp som `devlog.py`.

- Filen skapas automatiskt första gången du använder `add`.
- Filen är lokal på din dator.
- Om du vill börja om kan du ta bort `devlog.json` (då försvinner dina sparade anteckningar).

## Kända begränsningar

- Ingen funktion för att redigera eller ta bort enskilda anteckningar
- Sökningen är enkel textmatchning (inte avancerade filter)
- Ingen taggning eller kategorisering
- Ingen synk mellan datorer

## Möjliga förbättringar

- Lägga till kommandon för att ta bort/redigera anteckningar
- Stöd för taggar (t.ex. `#python`, `#bugg`)
- Export till Markdown
- Bättre hjälptext och fler exempel
- Tester med `pytest`
