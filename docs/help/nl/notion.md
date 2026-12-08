---
title: Notion
area: connections
summary: Je Notion-pagina's, opmerkingen, vermeldingen en taken die aan jou zijn toegewezen. Antwoorden, nieuwe pagina's, bewerkingen en taken afronden wachten op je akkoord.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 6d9c5670e851266b
---
## Wat er wordt gelezen

De pagina's die je Notion-koppeling kan zien. Dit haalt hij op:

- Opmerkingen bij je pagina's, antwoorden in discussies waaraan je deelneemt en opmerkingen waarin je wordt genoemd. Een opmerking waarvoor jij iets moet doen, wordt een to-do.
- Database-items die aan jou zijn toegewezen, met hun deadline en status. Elk item wordt een to-do en de deadline staat in **Agenda**. Als het item in Notion is afgerond, wordt de to-do automatisch gesloten. **Ongedaan maken** opent hem opnieuw.
- Pagina's die je in de afgelopen 2 dagen hebt geschreven of bewerkt, inclusief de tekst. Een niet-aangevinkt selectievakje, een actiepunt of een vervolgactie na een meeting kan een to-do worden. De rest is context.
- Nieuwe pagina's die iemand anders toevoegt en die jij kunt zien, inclusief de tekst. In een database haalt hij alleen rijen op die een app heeft gemaakt, zoals een notitie-app.
- Meetingnotities: notities van Notion AI Meetings en transcriptpagina's die een notitie-app schrijft, bijvoorbeeld als rijen in een meetingdatabase. Ze staan bij de meeting in **Agenda**, met het label **Van Notion**, net als notities van Zoom of Granola. Alleen actiepunten die voor jou zijn, worden to-do's. Aangevinkte vakjes en items voor anderen zijn context.
- Een melding zonder geluid als iemand een pagina wijzigt waarvan je had gevraagd om die aan te passen. Hij trilt nooit.

Pagina's werken als notities in [Obsidian](obsidian.md). Als je een pagina bewerkt, wordt diezelfde pagina bijgewerkt. Wanneer je Machine aan een to-do werkt, leest hij alleen de pagina's die daarvoor relevant zijn, en alleen in het gebied van die to-do. Wanneer je voor het eerst koppelt, worden je pagina's alleen als context opgehaald, zodat je to-do's niet vollopen.

De eerste synchronisatie gaat 7 dagen terug. Mensen worden aan je [Graph](graph.md) gekoppeld via hun e-mailadres. Als Notion geen e-mailadres deelt, gebeurt dat alleen op basis van een volledige naam die precies overeenkomt met die van één persoon in je Graph.

Wil je Notion alleen gebruiken om dingen gedaan te krijgen, schakel dan **Pagina's en opmerkingen lezen** uit onder **Details**.

## Wat je ermee kunt doen

Als een to-do of meeting een andere pagina nodig heeft, leest je Machine die ene pagina alleen terwijl hij eraan werkt. Van een bestand op een pagina ziet hij alleen de naam. Hij zoekt pagina's op titel, niet op de bestanden die erop staan.

Voor elk van deze acties wacht hij op je akkoord bij de bijbehorende to-do:

- Antwoorden op een opmerking, in de bijbehorende discussie.
- Een nieuwe pagina maken. Die is privé totdat je hem deelt.
- Een pagina bewerken. Druk op **Wijzigingen nakijken** om elke alinea voor en na de wijziging te bekijken en druk daarna op **Opslaan**. Hij schrijft alleen naar de pagina zoals jij die hebt gezien. Als iemand de pagina intussen heeft gewijzigd, wordt er niets opgeslagen en staat dat in de to-do.
- Een taak die aan jou is toegewezen als afgerond markeren. Alleen de status verandert.

Hij verwijdert, deelt of verplaatst nooit een pagina.

## Koppelen

1. In het dashboard: **Koppelingen**, **Documenten en bestanden**, Notion. Of op de installatiepagina van een gehoste Machine: app.themachine.computer/setup, **Meer bronnen**, Notion. Koppel Notion op je eigen computer eerst aan je account.
2. Druk op **Inloggen met Notion**, kies je workspace en de pagina's die Notion mag zien en geef toegang.
3. Terug in The Machine controleert hij meteen de login en toont hij de naam van de workspace.

Wil je nog een workspace koppelen, voeg Notion dan opnieuw toe.

## Plak in plaats daarvan een token

Druk onder **Of plak een integratietoken** op **Je token ophalen**. Notion opent de pagina met integraties. Maak een interne integratie en geef toegang om content en opmerkingen te lezen en toe te voegen, en om gebruikersinformatie met e-mailadressen te lezen. Kopieer het token, plak het en druk op **Koppelen**.

Deel daarna je pagina's met de integratie in Notion, via **Koppelingen** op elke pagina. Op je eigen computer vraagt `assistant connect notion` er ook om.

## Verwijderen

- In het dashboard: **Koppelingen**, open Notion en kies **Details** en daarna **Ontkoppelen**. Wat al is opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op de installatiepagina naast Notion op **Verwijderen** drukken.

## Toegang intrekken in Notion

Ga in Notion naar **Instellingen**, **Koppelingen** en koppel The Machine los. Gebruik je een geplakt token, verwijder dan de integratie op de pagina met integraties.
