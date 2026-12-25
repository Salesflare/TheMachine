---
title: GitHub
area: connections
summary: Bekijk reviewverzoeken, vermeldingen, toewijzingen en reacties. Maakt alleen issues aan als je dat bevestigt.
covers: connector:github
code: connectors/github.py, onboarding.py
site: Sign in with GitHub, More sources, Remove
translated: c8e25b1286741b48
---
## Wat hij leest

Je GitHub-meldingen: reviewverzoeken, vermeldingen, toewijzingen en reacties. Hij markeert ze nooit als gelezen.

## Mislukte checks

Mislukte checks (GitHub Actions) komen alleen binnen als je een [routine](routines.md) hebt die erop reageert, zoals ‘Laat me weten wat er misging en waarom als een check op main in GitHub mislukt’. Ze gaan alleen naar die routine en worden nooit vanzelf to-do's.

- Waar hij kijkt: de standaardbranch van de repositories waar je in de afgelopen twee weken naartoe hebt gepusht, tot maximaal 20. Noem een repository of branch in de routine om daar te kijken. Hij ziet wat je GitHub-login ziet, zonder extra toegangsrechten.
- Wat meetelt: één bericht per commit, ongeacht hoeveel checks daarop zijn mislukt. Als een mislukte check opnieuw wordt uitgevoerd, komt er niets extra's binnen. Checks op pull requests tellen niet mee.
- Wanneer: hij kijkt elke 10 minuten en leest het einde van het logboek van de mislukte check om te vertellen waarom die mislukte. Pauzeer of stop de routine en hij stopt met kijken.

## Wat hij kan doen

Lezen verandert niets op GitHub. Als een to-do eindigt met een GitHub-stap, zoals een issue aanmaken, staat dat in de to-do. De stap wordt pas uitgevoerd nadat je op **Bevestigen** tikt, of als je dat precies zo hebt gevraagd in de chat. Screenshots worden via de browser van je Machine toegevoegd. Als GitHub niet is gekoppeld, staat in de to-do dat de browser wordt gebruikt en zie je **GitHub koppelen**.

## Koppelen

Op een gehoste Machine:

1. Open **Koppelingen**, ga naar **Code** en kies GitHub.
2. Kies **Werk** of **Privé** en druk op **Inloggen met GitHub**.
3. Druk op **GitHub openen ↗**, voer de getoonde code in en geef toestemming. De koppeling wordt automatisch gemaakt.

Op je installatiepagina op app.themachine.computer/setup vind je dezelfde inlogoptie onder **Meer bronnen**.

Op je eigen computer:

1. Open **Koppelingen**, ga naar **Code** en kies GitHub.
2. Kies **Werk** met de naam van je bedrijf, of **Privé**, en druk op **Koppelen**.
3. Druk indien gevraagd op **GitHub openen ↗**, voer de code in en geef toestemming. De koppeling wordt automatisch gemaakt.

Je kunt ook `assistant connect github` uitvoeren en je GitHub-login bevestigen.

## Ontkoppelen

- Open **Koppelingen**, ga naar GitHub, **Details** en **Ontkoppelen**. Hij leest dan niets meer. Wat al is binnengehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** naast GitHub op je installatiepagina drukken.

## De installatie op GitHub ongedaan maken

Open op GitHub Settings, Applications, Authorized OAuth Apps en trek de toestemming van GitHub CLI in. Op je eigen computer word je ook afgemeld als je `gh auth logout` uitvoert.
