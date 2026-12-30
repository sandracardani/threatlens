# Dokumentation av AI-stöd

## 2026-12-20 – Projektstart

AI användes som stöd vid planering av projektstrukturen
och för att förklara Git-kommandon.

Jag synkroniserade mitt repository med GitHub,
skapade en utvecklingsbranch och en separat projektmapp.
Jag kontrollerade resultatet med git status.

## 2026-12-20 – Testdata

AI hjälpte mig att ta fram simulerad nätverkstrafik
och en lista med hotindikatorer.

Jag skapade network.log och threatlist.txt.
Syftet är att kunna testa skriptet under kontrollerade
förhållanden utan att använda känsliga uppgifter.

Förväntat resultat är två träffar av fyra loggrader.

## 2026-12-20 – Inläsning av data

AI gav kodförslag och förklarade hur with open(),
read(), splitlines() och len() fungerar.

Jag testade skriptet i Kali och kontrollerade att båda
hotindikatorerna och samtliga fyra loggrader lästes in.

Testet lyckades utan felmeddelanden.

## 2026-12-20 – Jämförelse av IP-adresser

AI gav kodförslag och repeterade för mig hur for-loopar,
listindex, if-satser och operatorerna in och or fungerar.

Skriptet går igenom nätverksloggen rad för rad och
jämför källans och destinationens IP-adresser med
hotlistan.

Testet gav två av fyra förväntade träffar.

## 2026-12-20 – Sammanställning av träffar

AI hjälpte mig att implementera en räknare och
förklarade hur hits += 1 och indrag fungerar.

Jag lade till en räknare som ökar vid varje matchande
loggrad. Totalsumman skrivs ut efter avslutad analys.

Testet visade två träffar, vilket stämmer med testdatan.

## 2026-12-20 – Resultatfil

AI gav kodförslag för att spara matchande loggrader
i en lista och skriva analysresultatet till en textfil.

Jag testade skriptet och verifierade innehållet i
results.txt med kommandot cat.

En .gitignore skapades för att undvika att genererade
analysresultat av misstag laddas upp till GitHub.


## 2026-12-20 – Felhantering och felsökning

AI hjälpte mig att implementera en kontroll av antalet
fält i varje loggrad.

Jag fick ett SyntaxError på grund av felaktig syntax
i jämförelseoperatorn != och korrigerade detta.

Felhanteringen testades genom att lägga till en
felaktig loggrad. Skriptet hoppade över raden och
fortsatte analysen med två korrekta träffar.

## 2026-12-20 – Felhantering av saknade filer & tomma loggrader

Med hjälp av AI anpassade jag felhanteringen till
skriptet genom att använda try och except vid
inläsning av filer.

Jag testade felhanteringen genom att tillfälligt byta
namn på hotlistan. Skriptet identifierade att filen
saknades och avslutades med ett tydligt felmeddelande.

Jag upptäckte även att tomma rader i network.log gav
onödiga felmeddelanden.

Med kodstöd från AI anpassade jag inläsningen med
strip() för att filtrera bort tomma rader innan
analysen påbörjas.

## 2026-12-20 – Extern Threat Intelligence

Tanken från början var att använda Feodo Tracker som
extern datakälla, men eftersom hotlistorna för tillfället
är tomma valde jag istället Blocklist.de.

Med hjälp av AI implementerade jag automatisk hämtning
av hotinformation med curl och subprocess.

Jag lade även till --online för att kunna välja om
skriptet ska använda extern hotinformation eller
endast den lokala hotlistan.

Vid testkörningen hämtades 4657 rader från Blocklist.de.
Jag kontrollerade även att skriptet fungerade offline.

## 2026-12-20 – Validering av externa hotindikatorer

Med kodstöd från AI använde jag ipaddress för att
validera externa IP-adresser innan de läggs till i
hotlistan.

För att testa funktionen skapade jag en tillfällig
testmiljö utanför mitt repository. Jag lade till en
simulerad loggrad med en IP-adress från Blocklist.de.

Testet gav två träffar offline och tre träffar online,
vilket bekräftar att den externa hotinformationen
används i analysen.

På så sätt kunde jag testa funktionen utan att ändra
projektets ursprungliga testdata.

## 2026-12-20 – Visuell förbättring av analysresultatet

Jag uppmärksammade att det inte var tillräckligt
tydligt vilken IP-adress som matchade hotlistan.

Med kodstöd från AI implementerade jag därför
rödmarkering av matchande IP-adresser och antalet
träffar med hjälp av ANSI-färgkoder.

Jag delade även upp utskriften i separata sektioner
för att göra analysresultatet mer lättläst.

Testkörningen visade att färgmarkeringen fungerade
och att analysen fortfarande gav två korrekta träffar.

## 2026-12-20 – Validering av IP-adresser i nätverksloggen

Vid kodgranskningen upptäckte vi att skriptet
kontrollerade loggradens struktur men inte om
IP-adresserna var giltiga.

Med kodstöd från AI utökade jag valideringen med
ipaddress och felhantering genom try och except.

Jag testade funktionen genom att lägga till en
loggrad med en ogiltig IP-adress. Skriptet hoppade
över raden och gav fortfarande två korrekta träffar.

## 2026-12-20 – Förbättrad validering och resultatsammanställning

Jag utökade valideringen till att även omfatta den
lokala hotlistan, så att endast giltiga IP-adresser
används i analysen.

Jag upplevde att antalet loggrader i utskriften var
otydligt. Med kodstöd från AI lade jag därför till
separata räknare för analyserade och ogiltiga loggrader.

Jag delade även upp koden i tydligare sektioner med
kommentarer för att göra den mer lättläst.

Vid testkörningen användes avsiktligt felaktig indata.
Av sex inlästa loggrader analyserades fyra, två
identifierades som ogiltiga och två gav korrekta träffar.

Jag kompletterade även results.txt med samma räknare
som visas i terminalen och verifierade exporten.

## 2026-12-20 – Avslutande funktionstester

Jag skapade en tillfällig testmiljö med kopior av
projektfilerna för att kunna testa olika scenarier
utan att påverka originalfilerna.

Med stöd från AI genomförde jag två kompletterande
testfall:

- En loggrad utan matchande IP-adresser gav noll träffar.
- En loggrad där både käll- och destinationsadressen
  matchade hotlistan gav en träff och båda adresserna
  rödmarkerades.

Jag verifierade även att onlineläget fortfarande
fungerade efter de senaste ändringarna.

Samtliga genomförda tester gav förväntat resultat.

## 2026-12-21 – Separat repository och GitHub Actions

Jag flyttade ThreatLens till ett eget repository med
hjälp av git-filter-repo och kontrollerade att samtliga
15 commits och deras ursprungliga tidpunkter bevarades.

Med stöd från AI anpassade jag GitHub Actions till
den nya projektstrukturen (issue #3).

Jag testade ändringarna lokalt och fick förväntat
resultat på samtliga kontroller.

## 2026-12-23 – AGENTS.md och VISION.md

Med stöd från AI tog jag fram AGENTS.md och VISION.md
utifrån kurskraven och projektets struktur.

Jag granskade innehållet och kontrollerade att
instruktioner, säkerhetsbegränsningar och framtida
mål är anpassade till ThreatLens.

Arbetet genomfördes utifrån issue #5.

## 2026-12-23 – Granskning och flagghantering

Med AI-stöd granskade och testade jag PR #7 i en
separat worktree. PR #4 och PR #7 mergades till main.

Utifrån issue #6 tog jag hjälp av AI för att förstå
och implementera argparse med --help och --version
samt felhantering av okända flaggor.

Testade i Kali:
- Hjälp- och versionsflagga: exit-kod 0.
- Felstavad och förkortad flagga: exit-kod 2.
- Lokal analys: två träffar, exit-kod 0.
- Onlineanalys: två träffar, exit-kod 0.

Samtliga tester gav förväntat resultat.
README uppdaterades med information om flaggorna.

## 2026-12-23 – Felhantering vid export av resultat

Med OpenCode och GPT-6 Sol tog jag fram och skapade issue #10 efter egen granskning och godkännande.

AI-agenten föreslog och implementerade felhantering vid skrivning till results.txt. Jag granskade och godkände kodändringen.

Testerna genomfördes med syntetiska data i en separat testmiljö. Jag upprepade sedan testerna själv i Kali.

- Normal analys: exit-kod 0.
- Fel vid öppning av resultatfil: exit-kod 1.
- Simulerat fel under skrivning: exit-kod 1.
- Inga Python-tracebacks eller missvisande sparbekräftelser vid skrivfel.

Samtliga tester gav förväntat resultat. Ändringar och terminalkommandon godkändes av mig enligt principen Human in the Loop.

## 2026-12-27 – Ny PR i Patrics projekt

Gjorde om min tidigare PR så att flaggorna `--help` och `--output` fungerar med Patrics uppdaterade skript.

**AI-stöd:**
- Hjälp med Git, brancher och kodändringar.
- Förslag på testfall.
- Stöd vid dokumentation.

**Eget arbete:**
- Genomförde och granskade kodändringarna.
- Utförde åtta tester i Kali.
- Skapade en ny PR mot `main`.

**Resultat:**
Alla tester fungerade som förväntat och Patrics befintliga funktionalitet behölls.

## 2026-12-28 – Komplettering av README (issue #12)

### Genomfört arbete
- Lagt till installationsinstruktioner.
- Verifierat att Python 3 och curl finns installerade.
- Kört ThreatLens med syntetiska testdata.
- Tagit en skärmdump av analysresultatet.
- Uppdaterat flödesschemat utifrån tidigare kodändringar.
- Kompletterat projektöversikten med AGENTS.md och VISION.md.

### AI-stöd
ChatGPT användes som stöd vid formulering av
installationsinstruktioner, uppdatering av flödesschemat,
Markdown-formatering och Git-hantering.

### Egen insats
Genomförde körningen i Kali, tog skärmdumpen,
uppdaterade README och granskade ändringarna med
git diff och git diff --check.

## 2026-12-28 – Förbättrad felhantering och beroendekontroll (issue #13)

### Ändringar
- Lagt till kontroll av att curl finns tillgängligt vid onlineanalys.
- Vid saknad curl visas en varning och analysen fortsätter med lokal hotinformation.
- Utökad felhantering med OSError och UnicodeError.
- Felmeddelanden vid inläsning skickas till stderr.

### Testning
Samtliga tester genomfördes i en separat testmiljö i Kali Linux med syntetiska testdata.

| Testfall | Resultat | Exit-kod |
|---|---|---|
| Normal offlineanalys | Godkänt | 0 |
| Normal onlineanalys | Godkänt | 0 |
| Saknad curl | Godkänt | 0 |
| Saknad indatafil | Godkänt | 1 |
| Katalog istället för fil | Godkänt | 1 |
| Felaktig teckenkodning | Godkänt | 1 |

Samtliga sex tester gav förväntat resultat utan okontrollerade krascher.

### AI-stöd
ChatGPT användes som stöd vid kodändringar, förklaring av felhantering, framtagning av testfall och dokumentation. Jag genomförde själv kodändringarna, testerna och granskningen av resultatet.

### 2026-12-28 – Verifiering efter merge-konflikt (PR #16)

Efter att merge-konflikterna lösts genomförde jag följande tester på nytt i Kali Linux:

| Test | Exit-kod | Resultat |
|---|---:|---|
| Hjälpflagga (--help) | 0 | Godkänt |
| Versionsflagga (--version) | 0 | Godkänt |
| Okänd flagga | 2 | Godkänt |
| Förkortad flagga (--on) | 2 | Godkänt |
| Offlineanalys | 0 | Godkänt |
| Onlineanalys | 0 | Godkänt |
| Simulerad avsaknad av curl | 0 | Godkänt |
| Katalog istället för loggfil | 1 | Godkänt |

Samtliga åtta tester godkändes. AI användes som stöd vid konfliktlösning och framtagning av testkommandon. Jag genomförde själv testerna och verifierade resultaten.

Testet av felaktig indata genomfördes i en separat testmiljö för att inte påverka projektets originalfiler.

## 2026-12-28 – Slutlig uppdatering av README (PR #15)

### Genomfört arbete
- Löste merge-konflikter i README.md och AI-LOG.md.
- Uppdaterade flödesschemat med kontroll av curl.
- Förtydligade funktioner, installation och användning.
- Kompletterade dokumentationen med testfall och exit-koder.
- Kontrollerade ändringarna med git diff och git diff --check.

### AI-stöd
ChatGPT användes som stöd vid konfliktlösning,
formulering av dokumentation och uppdatering av flödesschemat.

### Egen insats
Genomförde ändringarna, löste konflikterna och
granskade dokumentationen.

## 2026-12-30 – Miljökontroll

**Syfte:** Komplettera skriptet med miljökontroll enligt kurskrav 2b.

**Ändringar:**
- Importerat modulen `platform`.
- Lagt till kontroll av operativsystem och Pythonversion.
- Lagt till felmeddelanden och exitkod 1 vid en körmiljö som inte uppfyller systemkraven.
- Uppdaterat README och flödesschemat.

**AI-användning:**
ChatGPT användes som stöd för kodförslag, förståelse av modulen platform, framtagning av testfall och dokumentation. Jag implementerade själv ändringarna, granskade koden och genomförde testerna i Kali Linux.

**Genomförda tester:**

| Testfall | Exitkod | Resultat |
|---|---|---|
| Offlinekörning | 0 | Godkänt |
| Onlinekörning | 0 | Godkänt |
| Simulerat operativsystem som inte stöds | 1 | Godkänt |
| Simulerad för gammal Pythonversion | 1 | Godkänt |
| Hjälpflagga | 0 | Godkänt |
| Versionsflagga | 0 | Godkänt |

Samtliga testfall gav förväntat resultat. Windows och macOS har inte testats i respektive miljö.

## 2026-12-30 – Automatiserade säkerhetskontroller

Med stöd av ChatGPT konfigurerade jag GitHub Actions med Bandit, Gitleaks och ClamAV.

Bandit identifierade tre varningar. Med AI-stöd förbättrade jag sökvägshanteringen för curl och lade till två motiverade undantag efter granskning.

Jag testade offline- och onlineläget samt körde Bandit lokalt. Samtliga kontroller passerade därefter i GitHub Actions.

AI bidrog med kodförslag, förklaringar och felsökning. Jag genomförde ändringarna, testerna och verifierade resultaten.

## 2026-12-30 – Agent Skills och mänsklig kontroll

Med stöd av ChatGPT skapade jag två Agent Skills: `security-review` och `pr-verification`.

OpenCode tillämpade båda vid granskning av PR #21. Åtta isolerade testfall passerade och säkerhetskontrollerna verifierades.

Jag godkände agentens kommandon stegvis, granskade testresultaten och godkände de två motiverade Bandit-undantagen. Agenten gjorde inga ändringar i projektfilerna.

## 2026-12-30 – Retroaktiv PR-granskning

OpenCode tillämpade `security-review` och `pr-verification` på tio tidigare mergade PR:er.

Historiska kodversioner granskades med Bandit och isolerade funktionstester med syntetiska testdata. Testresultat och kvarstående begränsningar dokumenterades individuellt i respektive PR.

Jag godkände kommandon stegvis, granskade resultaten och godkände kommentarerna innan OpenCode publicerade dem.

ChatGPT användes som stöd vid instruktioner, granskning och verifiering. Inga historiska commits eller projektfiler ändrades under granskningen.

## 2026-12-30 – Arkivering av analysresultat (issue #23)

OpenCode/GPT-6 Sol lade till `--archive` på branchen `feat/archive-results`.
Normal export till `results.txt` behölls. Vid arkivering skapas en separat
tidsstämplad fil i `archive/` med exklusiv öppning och löpnummer vid kollision.
README och `.gitignore` uppdaterades. Inga commits, pushes eller PR:er skapades.

I en separat tillfällig miljö (`/tmp/opencode`) med enbart syntetiska loggrader
och hotindikatorer verifierades nio testfall: hjälptext (exit 0), normal körning
(exit 0, tre inlästa, två analyserade, en ogiltig och en träff), arkivering
(exit 0, identiskt innehåll), två upprepade tidsstämpelkollisioner (exit 0,
tidigare filer oförändrade), fel vid arkivmapp (exit 1, tydligt fel och
`results.txt` bevarad), befintligt exportfel (exit 1), saknad indata (exit 1)
och okänd flagga (exit 2). Alla nio testfall passerade.

Agent Skills `security-review` och `pr-verification` tillämpades: `git diff`
och `git diff --check` granskades, liksom indata, felhantering, beroenden och
risken för att resultatfiler innehåller känsliga uppgifter. Arkivet ignoreras
av Git och nätverksloggen skickas inte externt i offlineläget. Lokal Bandit
körde utan säkerhetsfynd (exit 0), men varnade för formatet i två redan
befintliga `nosec`-kommentarer. GitHub Actions har inte körts för denna
opushade branch. Användaren granskar och godkänner ändringarna innan commit.

Jag granskade kodändringarna manuellt och körde skriptet två gånger med
--archive i Kali. Båda körningarna gav exit-kod 0, fyra analyserade
loggrader och två träffar. Två unika arkivfiler skapades utan överskrivning.
Jag godkände kodändringarna och testresultaten innan commit.
