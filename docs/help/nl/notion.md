---
title: Notion
area: connections
summary: Reacties, vermeldingen en taken die aan je zijn toegewezen in Notion. Antwoorden, nieuwe pagina's, wijzigingen en taken als gedaan markeren wachten op je goedkeuring.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 5f2725ec4c9b760a
---
## Wat er wordt gelezen

De pagina's die je Notion-koppeling kan bekijken. Hij haalt het volgende op:

- Reacties op je pagina's, antwoorden in discussies waaraan je deelneemt en reacties waarin je wordt genoemd. Een reactie die actie van je vraagt, wordt een to-do.
- Database-items die aan je zijn toegewezen, met hun deadline en status. Elk item wordt een to-do en de deadline verschijnt in **Agenda**. Zodra het item in Notion is afgerond, wordt de to-do automatisch gesloten. Met **Ongedaan maken** open je hem opnieuw.
- Nieuwe pagina's die iemand anders toevoegt en die je kunt bekijken.
- Een stille melding wanneer iemand een pagina wijzigt die je hebt gevraagd aan te passen. Hij maakt nooit geluid.

De eerste synchronisatie gaat 7 dagen terug. Mensen worden aan je [Graph](graph.md) gekoppeld op basis van hun e-mailadres. Als Notion geen e-mailadres deelt, gebeurt dat alleen op basis van een volledige naam die precies overeenkomt met die van één persoon in je Graph.

Wil je Notion alleen gebruiken om dingen te doen, schakel dan **Reacties en vermeldingen lezen** uit onder **Details**.

## Wat ermee kan

Wanneer een to-do of meeting de tekst van een pagina nodig heeft, leest je Machine die pagina terwijl hij eraan werkt. Van een bestand op die pagina ziet hij alleen de naam. Hij zoekt pagina's op titel, niet op de bestanden die erop staan.

Voor elk van deze acties wacht je to-do op je goedkeuring:

- Reageren op een reactie in de bijbehorende discussie.
- Een nieuwe pagina maken. Die is privé totdat je hem deelt.
- Een pagina wijzigen. Druk op **Wijzigingen nakijken** om elke alinea voor en na de wijziging te bekijken en druk daarna op **Opslaan**. Je Machine schrijft alleen naar de pagina zoals jij die hebt gezien. Als iemand de pagina intussen heeft gewijzigd, wordt er niets opgeslagen en geeft de to-do dat aan.
- Een taak die aan je is toegewezen als gedaan markeren. Alleen de status verandert.

Je Machine verwijdert, deelt of verplaatst nooit een pagina.

## Koppelen

1. In het dashboard: **Koppelingen**, **Documenten en bestanden**, Notion. Of op de installatiepagina van een gehoste Machine op app.themachine.computer/setup: **Meer bronnen**, Notion. Koppel Notion op je eigen computer eerst aan je account.
2. Druk op **Inloggen met Notion**, kies je werkruimte en de pagina's die Notion mag bekijken en geef toegang.
3. Terug in The Machine controleert hij meteen de login en toont hij de naam van de werkruimte.

Voeg Notion opnieuw toe als je een andere werkruimte wilt koppelen.

## Plak in plaats daarvan een token

Druk onder **Of plak een integratietoken** op **Je token ophalen**. Notion opent de pagina met integraties. Maak een interne integratie, geef die toestemming om inhoud en reacties te lezen en toe te voegen, en gebruikersgegevens met e-mailadressen te lezen. Kopieer het token, plak het en druk op **Koppelen**.

Deel daarna je pagina's in Notion met de integratie, onder **Koppelingen** op elke pagina. Op je eigen computer vraagt `assistant connect notion` er ook om.

## Verwijderen

- In het dashboard: open **Koppelingen**, open Notion, ga naar **Details** en druk op **Ontkoppelen**. Wat al is opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op de installatiepagina op **Verwijderen** naast Notion drukken.

## Toegang intrekken in Notion

Ga in Notion naar **Instellingen**, **Koppelingen** en ontkoppel The Machine. Heb je een token geplakt, verwijder dan de integratie op de pagina met integraties.
