# AGENTS.md – ThreatLens

## Projektöversikt
ThreatLens analyserar nätverksloggar och jämför
käll- och destinations-IP-adresser mot hotindikatorer.

## Projektstruktur
- threatlens.py – analyslogik.
- network.log – simulerad nätverkstrafik.
- threatlist.txt – lokala hotindikatorer.
- results.txt – genererat analysresultat.
- README.md – användarinstruktioner.
- VISION.md – projektets framtida utveckling.
- AI-LOG.md – dokumentation av AI-stöd.
- .github/workflows/ – automatiserade kontroller.

## Kodstandard
- Använd tydliga variabelnamn och konsekvent indentering.
- Följ befintlig kodstruktur.
- Hantera fel med tydliga felmeddelanden och exit-koder.
- Undvik onödiga beroenden och ändringar utanför arbetsuppgiften.

## Säkerhet och begränsningar
- Använd endast syntetisk testdata.
- Publicera aldrig personuppgifter, lösenord eller nycklar.
- Skicka inte nätverksloggar till externa tjänster.
- Hämta endast extern hotinformation i onlineläget.
- Utför inte destruktiva ändringar utan godkännande.

## Testning
- Testa normal analys och felhantering.
- Verifiera träffar, loggrader och exit-koder.
- Använd separata testmiljöer vid ändring av testdata.
- Dokumentera faktiska testresultat.

## Arbetsflöde
- Utgå från ett issue och arbeta på en separat branch.
- Granska kodändringar före commit.
- Uppdatera AI-LOG.md med utfört AI-stöd.
- Skapa en PR med syfte, ändringar och testresultat.
- Låt en människa granska och godkänna före merge.

## Agent Skills

Projektet använder två återanvändbara Agent Skills:

- `skills/security-review/SKILL.md` – säkerhetsgranskning av kod.
- `skills/pr-verification/SKILL.md` – verifiering av tester och acceptanskriterier.

AI-agenten ska läsa och följa relevanta skills vid kodändringar
och granskning inför pull requests.

Tillämpade skills och verifierade resultat ska dokumenteras i PR:n.
Användaren ansvarar för slutlig granskning och godkännande.
