# ThreatLens

## Syfte

ThreatLens är ett Python-baserat verktyg som automatiserar jämförelsen av IP-adresser från nätverksloggar mot lokala och externa hotindikatorer (IoC).

Syftet är att identifiera potentiellt misstänkt nätverkstrafik och underlätta säkerhetsanalys.

Projektet är utvecklat inom kursen Applied Scripting.

## Funktioner

- Inläsning och validering av loggrader och IP-adresser.
- Automatisk hämtning av extern hotinformation i onlineläget.
- Identifiering och rödmarkering av matchande IP-adresser.
- Sammanställning och export av analysresultat.
- Felhantering av saknade filer och ogiltig indata.

## Flödesschema

```mermaid
flowchart TD
    A["network.log"] --> C["Läs in och bearbeta lokala filer"]
    B["threatlist.txt"] --> C
    C --> D{"Onlineläge?"}
    D -->|Ja| E["Hämta SSH-hotlista från Blocklist.de via curl"]
    E --> F["Validera och lägg till externa hotindikatorer"]
    D -->|Nej| G["Validera nätverksloggrader"]
    F --> G
    G --> H["Jämför käll- och destinations-IP mot hotlistan"]
    H --> I["Sammanställ träffar och analysstatistik"]
    I --> J["Terminalutskrift"]
    I --> K["results.txt"]
```
## Användning

Skriptet är utvecklat och testat i Kali Linux och kräver Python 3 samt curl för onlineläget.

**Offline:**

`python3 threatlens.py`

**Online:**

`python3 threatlens.py --online`

Kommandona körs från projektmappen.

## Flaggor

| Flagga | Beskrivning |
|---|---|
| `-h`, `--help` | Visar hjälptext. |
| `--version` | Visar versionsnummer. |
| `--online` | Hämtar extern SSH-hotlista från blocklist.de. |

Utan flaggor körs analysen lokalt.
Felaktiga flaggor ger ett felmeddelande och exit-kod 2.

## Projektfiler

| Fil | Beskrivning |
|---|---|
| threatlens.py | Huvudskript |
| network.log | Simulerad nätverkstrafik |
| threatlist.txt | Lokal hotlista |
| results.txt | Genererat analysresultat |
| AI-LOG.md | Utvecklingsprocess och AI-stöd |
| .gitignore | Undantar resultatfilen från Git |

## Datakällor

Den lokala nätverksloggen och hotlistan innehåller simulerad testdata.

Extern hotinformation hämtas från Blocklist.de via curl:

https://lists.blocklist.de/lists/ssh.txt

Analysen sker lokalt utan att nätverksloggen skickas till en extern tjänst.

## Testning

Skriptet har testats med och utan extern hotinformation, ogiltiga loggrader, ogiltiga IP-adresser, saknade filer samt loggrader med noll, en eller två matchande IP-adresser.

Samtliga genomförda testfall gav förväntat resultat.

## Begränsningar

En träff indikerar ett potentiellt hot, inte en bekräftad attack. Noll träffar innebär inte att trafiken garanterat är säker.

Skriptet är anpassat till projektets loggformat och räknar matchande loggrader, inte enskilda IP-adresser.

## Utvecklingsprocess

Projektet har utvecklats stegvis med versionshantering i Git och stöd från AI. Utvecklingsprocessen, förbättringarna och genomförda tester dokumenteras i AI-LOG.md.

