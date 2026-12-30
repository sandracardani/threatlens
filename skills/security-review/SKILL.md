---
name: security-review
description: Säkerhetsgranskning av kod och ändringar i ThreatLens.
---

# Security Review

## Syfte
Identifiera potentiella säkerhetsrisker innan kod godkänns.

## Instruktioner
1. Granska ändringarna med git diff.
2. Kontrollera validering av indata och felhantering.
3. Granska externa kommandon och beroenden.
4. Kontrollera att inga hemligheter eller personuppgifter exponeras.
5. Kör Bandit och bedöm eventuella varningar.
6. Föreslå åtgärder och motivera eventuella undantag.

## Resultat
Sammanställ identifierade risker, testresultat och rekommendationer.

## Mänsklig kontroll
Ändringar och säkerhetsundantag måste granskas och godkännas av användaren innan commit och merge.
