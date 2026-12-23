---
title: Linear
area: connections
summary: Je Linear-issues, vermeldingen, reacties, reviews en deadlines. Reacties, status- en toewijzingswijzigingen en nieuwe issues wachten op je goedkeuring.
covers: connector:linear
code: connectors/linear.py, machine/sending/linear_writes.py
site: Sign in with Linear, Connect, More sources, Remove
translated: f8c3218a0db69def
---
## Wat het leest

Je eigen Linear-inbox en de issues die aan jou zijn toegewezen. Het haalt het volgende op:

- Issues die aan jou zijn toegewezen: nieuwe issues en issues waarvan de status, deadline of titel is gewijzigd. Als een issue in Linear is afgerond of geannuleerd, wordt de bijbehorende to-do automatisch gesloten. Met **Ongedaan maken** open je die weer.
- Vermeldingen van jou en reacties en antwoorden op issues die je volgt.
- Verzoeken om een review en issues die aan de triage zijn toegevoegd.
- Herinneringen voor deadlines.

Een item wordt alleen een to-do als het iets van je vraagt. Dat bepaalt The Machine op basis van de inhoud. Je eigen wijzigingen worden nooit opgehaald. De eerste synchronisatie gaat 7 dagen terug. Personen worden gekoppeld aan je [Graph](graph.md) via het e-mailadres dat Linear voor hen toont.

Wil je dit alleen gebruiken om dingen te doen, schakel dan **Issues lezen** uit onder **Details**.

## Wat het kan doen

Voor elk van deze acties vraagt The Machine eerst je goedkeuring via de bijbehorende to-do:

- Reageren op het issue waar de to-do over gaat, of antwoorden in een reactiethread. De reactie wordt namens jou geplaatst.
- De status van dat issue wijzigen in een van de statussen van het team.
- Het issue toewijzen aan iemand uit het team of aan jou.
- Een nieuw issue maken in een van je teams.

The Machine verwijdert, archiveert of verplaatst een issue nooit naar een ander team.

## Koppelen

1. In het dashboard: **Koppelingen**, **+ Toevoegen**, Linear. Of op de installatiepagina van een gehoste Machine, op app.themachine.computer/setup: **Meer bronnen**, Linear. Gebruik je je eigen computer, koppel dan eerst je account.
2. Klik op **Inloggen met Linear**, kies je werkruimte en geef toegang.
3. Terug in The Machine wordt meteen gecontroleerd of je bent ingelogd. Daarna wordt de naam van de werkruimte getoond.

Voeg Linear opnieuw toe om een andere werkruimte te koppelen. Kies **Werk** of **Privé**, net als bij elke andere koppeling.

## Een API-sleutel plakken

Klik onder **Of plak een API-sleutel** op **Je token ophalen**. Linear opent **Instellingen**, **Beveiliging en toegang**. Maak een persoonlijke API-sleutel aan, kopieer die, plak hem en klik op **Koppelen**. Op je eigen computer vraagt `assistant connect linear` er ook om.

## Verwijderen

- In het dashboard: **Koppelingen**, open Linear en kies **Details**. Klik daarna op **Ontkoppelen**. Wat al is opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** naast Linear op je installatiepagina klikken.

## De toegang in Linear intrekken

Ga in Linear naar **Instellingen**, **Beveiliging en toegang** en trek daar de toegang van The Machine in bij de geautoriseerde apps. Heb je een sleutel geplakt, trek die dan op dezelfde pagina in.
