---
title: GitHub
area: connections
summary: Bekijk reviewverzoeken, vermeldingen, toewijzingen en mislukte CI-runs. Issues worden alleen aangemaakt nadat je bevestigt.
covers: connector:github
code: connectors/github.py, onboarding.py
site: Sign in with GitHub, More sources, Remove
translated: d58f37a28346ee35
---
## Wat het leest

Je GitHub-meldingen: reviewverzoeken, vermeldingen, toewijzingen, antwoorden en mislukte CI-runs. Het markeert ze nooit als gelezen.

## Wat het kan doen

Lezen verandert niets op GitHub. Als een to-do eindigt met een GitHub-stap, zoals een issue aanmaken, staat dat in de to-do. De stap wordt pas uitgevoerd nadat je op **Bevestigen** tikt of als je daar in de chat precies om hebt gevraagd. Screenshots worden toegevoegd via de browser van je Machine. Als GitHub niet is gekoppeld, staat in de to-do dat de browser wordt gebruikt en zie je **GitHub koppelen**.

## Koppelen

Op een gehoste Machine:

1. Open **Koppelingen**, kies **Code** en selecteer GitHub.
2. Kies **Werk** of **Privé** en tik op **Inloggen met GitHub**.
3. Tik op **GitHub openen ↗**, voer de weergegeven code in en geef toestemming. De koppeling wordt automatisch gemaakt.

Op je installatiepagina op app.themachine.computer/setup vind je dezelfde inlogoptie onder **Meer bronnen**.

Op je eigen computer:

1. Open **Koppelingen**, kies **Code** en selecteer GitHub.
2. Kies **Werk** met het bijbehorende bedrijf, of **Privé**, en tik op **Koppelen**.
3. Tik indien gevraagd op **GitHub openen ↗**, voer de code in en geef toestemming. De koppeling wordt automatisch gemaakt.

Je kunt ook `assistant connect github` uitvoeren en je GitHub-login bevestigen.

## Verwijderen

- Open **Koppelingen**, kies GitHub, **Details** en **Ontkoppelen**. De koppeling leest dan niets meer. Wat al is opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op je installatiepagina op **Verwijderen** ernaast tikken.

## Verwijderen op GitHub

Open op GitHub Instellingen, Toepassingen, Geautoriseerde OAuth-apps en trek de toegang van GitHub CLI in. Op je eigen computer word je met `gh auth logout` ook afgemeld.
