# ThreatLens

## Syfte

ThreatLens är ett Python-baserat verktyg som automatiserar jämförelsen av IP-adresser från nätverksloggar mot lokala och externa hotindikatorer (IoC).

Syftet är att identifiera potentiellt misstänkt nätverkstrafik och underlätta säkerhetsanalys.

Projektet är utvecklat inom kursen Applied Scripting.

## Funktioner

- Miljökontroll av operativsystem och Pythonversion vid uppstart.
- Inläsning och validering av loggrader och IP-adresser.
- Automatisk hämtning av extern hotinformation i onlineläget.
- Identifiering och rödmarkering av matchande IP-adresser.
- Sammanställning och export av analysresultat.
- Valfri arkivering av resultat med `--archive`.
- Felhantering av saknade filer och ogiltig indata.
- Kontroll av att curl finns tillgängligt vid onlineanalys.
- Fortsatt lokal analys med varning om curl saknas.

## Flödesschema

```mermaid
flowchart TD
    S["Starta ThreatLens"] --> P{"Kontrollera flaggor"}
    P -->|--help eller --version| Q["Visa information och avsluta"]
    P -->|Ogiltig flagga| R["Felmeddelande och avsluta"]
    P -->|Normal körning, --online eller --archive| ENV{"Godkänd körmiljö?"}
    ENV -->|Nej| ERR["Felmeddelande och avsluta"]
    ENV -->|Ja| C["Läs in lokala filer"]
    A["network.log"] --> C
    B["threatlist.txt"] --> C
    C --> D{"Onlineläge?"}
    D -->|Ja| X{"Finns curl?"}
    X -->|Ja| E["Hämta extern hotlista via curl"]
    X -->|Nej| Y["Visa varning och fortsätt lokalt"]
    Y --> T
    E --> F["Validera och lägg till hotindikatorer"]
    D -->|Nej| T{"Finns hotindikatorer?"}
    F --> T
    T -->|Nej| U["Felmeddelande och avsluta"]
    T -->|Ja| G["Validera nätverksloggrader"]
    G --> H["Jämför käll- och destinations-IP mot hotlistan"]
    H --> I["Sammanställ träffar och analysstatistik"]
    I --> J["Terminalutskrift"]
    I --> K["Exportera till results.txt"]
    K --> L{"Lyckades exporten?"}
    L -->|Ja| V{"--archive?"}
    V -->|Ja| W["Spara separat fil i archive/"]
    W --> X2{"Lyckades arkiveringen?"}
    X2 -->|Ja| M["Bekräfta sparat resultat"]
    X2 -->|Nej| N
    V -->|Nej| M
    L -->|Nej| N["Felmeddelande och avsluta"]
```

## Installation

Klona projektet:

```bash
git clone https://github.com/sandracardani/threatlens.git
cd threatlens
```

Installera Python 3 och curl om de saknas. Curl behövs endast för hämtning av extern hotinformation:

```bash
sudo apt install python3 curl
```

Inga externa Python-paket krävs.

## Användning

Skriptet är utvecklat och testat i Kali Linux och kräver Python 3.7 eller senare. Vid uppstart kontrolleras operativsystem och Pythonversion. Miljökontrollen tillåter Linux, Windows och macOS, men skriptet har endast testats i Kali Linux.

Curl används för att hämta extern hotinformation. Om curl saknas vid onlineanalys visas en varning och analysen fortsätter lokalt.

**Offline:**

`python3 threatlens.py`

**Online:**

`python3 threatlens.py --online`

**Arkivera resultat (kan kombineras med `--online`):**

`python3 threatlens.py --archive`

Resultatet skrivs alltid till `results.txt`. Med `--archive` sparas dessutom
en kopia i `archive/` med tidsstämpel i filnamnet. Om tidsstämpeln redan finns
läggs ett löpnummer till; befintliga arkivfiler skrivs aldrig över.
Arkiveringsfel ger ett felmeddelande och exit-kod 1. `archive/` ignoreras av Git.

Kommandona körs från projektmappen.

## Exempel på körning

Nedan visas en lokal analys med syntetiska testdata.

![ThreatLens i körning](screenshot.png)

## Flaggor

| Flagga | Beskrivning |
|---|---|
| `-h`, `--help` | Visar hjälptext. |
| `--version` | Visar versionsnummer. |
| `--online` | Hämtar extern SSH-hotlista från blocklist.de. |
| `--archive` | Sparar även resultatet som en separat tidsstämplad fil i `archive/`. |

Utan flaggor körs analysen lokalt.
Felaktiga flaggor ger ett felmeddelande och exit-kod 2.

## Projektfiler

| Fil | Beskrivning |
|---|---|
| threatlens.py | Huvudskript |
| network.log | Simulerad nätverkstrafik |
| threatlist.txt | Lokal hotlista |
| results.txt | Genererat analysresultat |
| archive/ | Tidsstämplade analysresultat (ignoreras av Git) |
| screenshot.png | Exempel på körning med syntetiska testdata |
| README.md | Projektdokumentation och användarinstruktioner |
| AGENTS.md | Riktlinjer för kod, säkerhet och AI-agenter |
| VISION.md | Projektets mål och framtida utveckling |
| AI-LOG.md | Utvecklingsprocess och AI-stöd |
| .gitignore | Undantar resultatfilen och arkivet från Git |

## Datakällor

Den lokala nätverksloggen och hotlistan innehåller simulerad testdata.

Extern hotinformation hämtas från Blocklist.de via curl:

https://lists.blocklist.de/lists/ssh.txt

Analysen sker lokalt utan att nätverksloggen skickas till en extern tjänst.

## Testning

Skriptet har testats med och utan extern hotinformation,
ogiltiga loggrader, ogiltiga IP-adresser, saknade filer
samt loggrader med noll, en eller två matchande IP-adresser.

Ytterligare tester har genomförts för:

- Miljökontroll vid normal offline- och onlinekörning.
- Simulerat operativsystem som inte stöds.
- Simulerad Pythonversion som inte uppfyller minimikravet.
- Kontroll av att hjälp- och versionsflaggorna fortfarande fungerar.
- Okända och förkortade flaggor.
- Simulerad avsaknad av curl.
- Katalog istället för loggfil.
- Ogiltig UTF-8-kodning.
- Fel vid export av analysresultat.

Samtliga genomförda testfall gav förväntat resultat.
Testerna dokumenteras i AI-LOG.md.

### Exit-koder

| Exit-kod | Betydelse |
|---|---|
| 0 | Lyckad körning |
| 1 | Fel vid miljökontroll, inläsning, export eller arkivering |
| 2 | Ogiltiga kommandoradsargument |

## Begränsningar

En träff indikerar ett potentiellt hot, inte en bekräftad attack. Noll träffar innebär inte att trafiken garanterat är säker.

Skriptet är anpassat till projektets loggformat och räknar matchande loggrader, inte enskilda IP-adresser.

## Utvecklingsprocess

Projektet har utvecklats stegvis med versionshantering i Git och stöd från AI. Utvecklingsprocessen, förbättringarna och genomförda tester dokumenteras i AI-LOG.md.

## Automatiserade säkerhetskontroller (CI)

GitHub Actions kör automatiskt funktionstester och tre säkerhetskontroller vid pull requests och push till main:

- **Bandit** – säkerhetsanalys av Python-koden.
- **Gitleaks** – söker efter API-nycklar, tokens och andra hemligheter.
- **ClamAV** – skannar efter skadlig kod.

Samtliga kontroller har verifierats. Historik över både lyckade och misslyckade körningar finns under Actions i GitHub.
