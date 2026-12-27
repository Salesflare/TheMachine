---
title: Notion
area: connections
summary: Je Notion-pagina's, opmerkingen, vermeldingen en taken die aan jou zijn toegewezen. Antwoorden, nieuwe pagina's, bewerkingen en taken als gedaan markeren wachten op jouw akkoord.
covers: connector:notion
code: connectors/notion.py, machine/sending/doc_writes.py, machine/todos/notion_heads_up.py, machine/meetings/meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 046715c134d0496a
---
## Wat hij leest

De pagina's die je Notion-koppeling kan zien. Hij haalt het volgende op:

- Opmerkingen bij je pagina's, antwoorden in discussies waaraan je deelneemt en opmerkingen waarin je wordt genoemd. Wat je aandacht nodig heeft, wordt een to-do.
- Database-items die aan jou zijn toegewezen, met hun deadline en status. Elk item wordt een to-do en de deadline staat in **Agenda**. Zodra je het item in Notion afrondt, wordt de to-do automatisch gesloten. Met **Ongedaan maken** open je hem opnieuw.
- Pagina's die je in de afgelopen 2 dagen hebt geschreven of bewerkt, met hun tekst. Een open selectievakje, actiepunt of follow-up na een meeting kan een to-do worden. De rest dient als context.
- Nieuwe pagina's die iemand anders toevoegt en die jij kunt zien, met hun tekst. In een database gaat het alleen om rijen die door een app zijn gemaakt, zoals een notitie-app.
- Meetingnotities: Notion AI-meetingnotities en transcriptpagina's die een notitie-app schrijft, bijvoorbeeld als rijen in een meetingdatabase. Ze staan bij de meeting in **Agenda**, met de aanduiding **Van Notion**, net als Zoom- of Granola-notities. Alleen actiepunten voor jou worden to-do's. Aangevinkte vakjes en items voor anderen dienen als context.
- Een stille melding wanneer iemand een pagina aanpast waarvan je had gevraagd die te wijzigen. Hij geeft nooit een geluidssignaal.

Pagina's werken net als [Obsidian](obsidian.md)-notities. Wanneer je een pagina bewerkt, wordt dezelfde pagina bijgewerkt. Wanneer je Machine aan een to-do werkt, leest hij alleen de pagina's die daarvoor relevant zijn, en alleen in het gebied van die to-do. Wanneer je voor het eerst koppelt, worden je pagina's alleen als context toegevoegd, zodat je to-do's niet vollopen.

Wanneer je een pagina verwijdert, naar de prullenbak verplaatst of niet langer met The Machine deelt, vergeet je Machine die bij een volgende controle: de tekst, eerdere versies en opmerkingen.

Wanneer een to-do iets aan de orde stelt dat je mogelijk hebt opgeschreven, zoals een beslissing, prijs of plan, doorzoekt je Machine één keer je pagina's. Ook oudere pagina's, op basis van hun titel.

De eerste synchronisatie gaat 7 dagen terug. Daarna worden oudere pagina's geleidelijk toegevoegd als [geschiedenis](history.md), standaard ongeveer een jaar terug, zodat je Machine ze op betekenis kan vinden. Ze worden nooit to-do's. Mensen worden aan je [Graph](graph.md) gekoppeld via hun e-mailadres. Als Notion geen e-mailadres deelt, gebeurt dat alleen op basis van een volledige naam die precies overeenkomt met die van één persoon in je Graph.

Wil je de koppeling alleen gebruiken om dingen te doen? Schakel dan **Pagina's en opmerkingen lezen** uit onder **Details**.

## Wat hij kan doen

Wanneer een to-do of meeting een andere pagina nodig heeft, leest je Machine die pagina alleen terwijl hij eraan werkt. Van een bestand op een pagina ziet hij alleen de naam. Hij zoekt pagina's op basis van hun titel, niet op basis van de bestanden erop.

Voor elk van deze acties wacht hij op jouw akkoord bij de bijbehorende to-do:

- Reageren op een opmerking, in de bijbehorende discussie.
- Een nieuwe pagina maken. Die is privé totdat je hem deelt.
- Een pagina bewerken. Klik op **Wijzigingen nakijken** om elke alinea voor en na de wijziging te bekijken en klik daarna op **Opslaan**. Hij schrijft alleen naar de pagina zoals jij die hebt gezien. Als iemand de pagina intussen heeft gewijzigd, wordt er niets geschreven en meldt de to-do dat.
- Een taak die aan jou is toegewezen als gedaan markeren. Alleen de status verandert.

Hij verwijdert, deelt of verplaatst nooit een pagina.

## Koppelen

1. In het dashboard: **Koppelingen**, **Documenten en bestanden**, Notion. Of op de installatiepagina van een gehoste Machine via app.themachine.computer/setup: **Meer bronnen**, Notion. Koppel je Machine op je eigen computer eerst aan je account.
2. Klik op **Inloggen met Notion**, kies je werkruimte en de pagina's die hij mag zien en geef toegang.
3. Terug in The Machine controleert hij de login meteen en toont hij de naam van de werkruimte.

Voeg Notion opnieuw toe om nog een werkruimte te koppelen.

## Een token plakken

Klik onder **Of plak een integratietoken** op **Je token ophalen**. Notion opent de integratiepagina. Maak een interne integratie en geef die toestemming om inhoud en opmerkingen te lezen en toe te voegen, en gebruikersgegevens met e-mailadressen te lezen. Kopieer het token, plak het en klik op **Koppelen**.

Deel daarna je pagina's met de integratie in Notion, via **Koppelingen** op elke pagina. De pagina's onder een gedeelde pagina worden ook meegenomen. Als hij bijna geen pagina's kan zien, staat dat op de kaart in **Koppelingen**. Op je eigen computer vraagt `assistant connect notion` er ook om.

## De koppeling verwijderen

- In het dashboard: **Koppelingen**, open Notion en kies **Details** en daarna **Ontkoppelen**. Wat hij al heeft opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** naast Notion klikken op je installatiepagina.

## Toegang intrekken in Notion

Ga in Notion naar **Instellingen**, **Koppelingen** en ontkoppel The Machine. Heb je een token geplakt? Verwijder dan de integratie op de integratiepagina.
