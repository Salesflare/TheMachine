---
title: Linear
area: connections
summary: Je Linear-issues, vermeldingen, reacties, reviews en deadlines. Reacties, status- en toewijzingswijzigingen en nieuwe issues wachten op je goedkeuring.
covers: connector:linear
code: connectors/linear.py, linear_writes.py
site: Sign in with Linear, Connect, More sources, Remove
translated: 6176859bb522b662
---
## Wat het leest

Je eigen Linear-inbox en de issues die aan jou zijn toegewezen. Het haalt het volgende op:

- Issues die aan jou zijn toegewezen: nieuwe issues en issues waarvan de status, deadline of titel is gewijzigd. Als een issue in Linear is afgerond of geannuleerd, wordt de bijbehorende to-do automatisch gesloten. **Ongedaan maken** opent hem opnieuw.
- Vermeldingen van jou en reacties en antwoorden op issues die je volgt.
- Verzoeken om issues te reviewen en issues die aan de triage zijn toegevoegd.
- Herinneringen voor deadlines.

Elk item wordt pas een to-do als er op basis van de inhoud iets van je nodig is. Je eigen wijzigingen worden nooit opgehaald. De eerste synchronisatie gaat 7 dagen terug. Personen worden aan je [Graph](graph.md) gekoppeld op basis van het e-mailadres dat Linear voor ze toont.

Als je dit alleen wilt gebruiken om acties uit te voeren, schakel je **Issues lezen** uit onder **Details**.

## Wat het kan doen

Voor elk van deze acties vraagt het eerst om je goedkeuring via de bijbehorende to-do:

- Een reactie plaatsen op het issue waar de to-do over gaat, of antwoorden in de thread van een reactie. De reactie wordt namens jou geplaatst.
- De status van dat issue wijzigen naar een van de statussen van het team.
- Het issue toewijzen aan iemand uit het team of aan jou.
- Een nieuw issue maken in een van je teams.

Het verwijdert of archiveert een issue nooit en verplaatst het nooit naar een ander team.

## Koppelen

1. In het dashboard: **Koppelingen**, **+ Toevoegen**, Linear. Of op de installatiepagina van een gehoste Machine op app.themachine.computer/setup: **Meer bronnen**, Linear. Koppel The Machine op je eigen computer eerst aan je account.
2. Druk op **Inloggen met Linear**, kies je werkruimte en geef toegang.
3. The Machine controleert de login zodra je terug bent en toont de naam van de werkruimte.

Voeg Linear opnieuw toe voor een andere werkruimte. Kies **Werk** of **Privé**, net als bij elke andere koppeling.

## Plak liever een API-sleutel

Druk onder **Of plak een API-sleutel** op **Je token ophalen**. Linear opent **Instellingen**, **Beveiliging en toegang**. Maak een persoonlijke API-sleutel, kopieer die, plak hem en druk op **Koppelen**. Op je eigen computer vraagt `assistant connect linear` er ook om.

## Verwijderen

- In het dashboard: **Koppelingen**, open Linear en kies **Details**. Druk daarna op **Ontkoppelen**. Wat al is opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** naast Linear op je installatiepagina drukken.

## Toegang intrekken in Linear

Ga in Linear naar **Instellingen**, **Beveiliging en toegang** en trek de toegang van The Machine in bij de geautoriseerde applicaties. Heb je een sleutel geplakt? Trek die dan op dezelfde pagina in.
