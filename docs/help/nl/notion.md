---
title: Notion
area: connections
summary: Je Notion-pagina's, opmerkingen, vermeldingen en taken die aan jou zijn toegewezen. Reacties, nieuwe pagina's, bewerkingen en taken als gedaan markeren wachten op je akkoord.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 676fcb14df724776
---
## Wat hij leest

De pagina's die je Notion-koppeling kan zien. Hij haalt het volgende op:

- Opmerkingen bij je pagina's, reacties in discussies waaraan je deelneemt en opmerkingen waarin je wordt genoemd. Als je ergens op moet reageren, wordt het een to-do.
- Database-items die aan jou zijn toegewezen, met hun deadline en status. Elk item wordt een to-do en de deadline verschijnt in **Agenda**. Zodra het item in Notion is afgerond, wordt de to-do automatisch gesloten. Met **Ongedaan maken** open je hem weer.
- Pagina's die je de afgelopen 2 dagen hebt geschreven of bewerkt, met hun tekst. Een niet-aangevinkt selectievakje, een actiepunt of een opvolgpunt na een meeting kan een to-do worden. De rest dient als context.
- Nieuwe pagina's die iemand anders toevoegt en die jij kunt zien, met hun tekst. In een database zijn dat alleen rijen die door een app zijn gemaakt, zoals een notitie-app.
- Meetingnotities: notities van Notion AI Meetings en transcriptpagina's die een notitie-app schrijft, bijvoorbeeld als rijen in een meetingdatabase. Ze verschijnen bij de meeting in **Agenda**, met het label **Van Notion**, net als notities van Zoom of Granola. Alleen actiepunten die voor jou zijn, worden to-do's. Aangevinkte vakjes en items voor anderen dienen als context.
- Een discreet seintje als iemand een pagina wijzigt waarvan je had gevraagd die aan te passen. Hij laat nooit een geluid horen.

Pagina's werken als notities in [Obsidian](obsidian.md). Als je een pagina bewerkt, wordt dezelfde pagina bijgewerkt. Als je Machine aan een to-do werkt, leest hij alleen de pagina's die daarvoor relevant zijn, en alleen in de omgeving van die to-do. Van een bestand op een pagina ziet hij alleen de naam. Hij zoekt pagina's op basis van hun titel, niet op basis van de bestanden erop.

Als een to-do verwijst naar iets wat je misschien hebt opgeschreven, zoals een beslissing, prijs of plan, doorzoekt je Machine je pagina's één keer. Hij doorzoekt ook oudere pagina's, op basis van hun titel.

De eerste synchronisatie gaat 7 dagen terug. Mensen worden aan je [Graph](graph.md) gekoppeld op basis van hun e-mailadres. Als Notion geen e-mailadres deelt, gebeurt dat alleen op basis van een volledige naam die precies één persoon in je Graph heeft.

Wil je Notion alleen gebruiken om dingen uit te voeren? Zet dan **Pagina's en opmerkingen lezen** uit onder **Details**.

## Wat hij kan doen

Als een to-do of meeting een andere pagina nodig heeft, leest je Machine die ene pagina, alleen terwijl hij eraan werkt. Van een bestand op een pagina ziet hij alleen de naam. Hij vindt pagina's op basis van hun titel, niet de bestanden erop.

Voor elk van deze acties wacht hij op je akkoord via de bijbehorende to-do:

- Reageren op een opmerking, in de bijbehorende discussie.
- Een nieuwe pagina maken. Die is privé totdat je hem deelt.
- Een pagina bewerken. Druk op **Wijzigingen nakijken** om elke alinea voor en na de wijziging te bekijken. Druk daarna op **Opslaan**. Hij schrijft alleen naar de pagina zoals jij die hebt gezien. Als iemand de pagina intussen heeft gewijzigd, wordt er niets opgeslagen en meldt de to-do dat.
- Een taak die aan jou is toegewezen als gedaan markeren. Alleen de status verandert.

Hij verwijdert, deelt of verplaatst nooit een pagina.

## Notion koppelen

1. Ga in het dashboard naar **Koppelingen**, **Documenten en bestanden** en Notion. Of ga op een gehoste Machine naar de installatiepagina op app.themachine.computer/setup en kies **Meer bronnen** en Notion. Koppel Notion op je eigen computer eerst aan je account.
2. Druk op **Inloggen met Notion**, kies je werkruimte en de pagina's die Notion mag zien en geef toegang.
3. Terug in The Machine controleert hij meteen je login en toont hij de naam van de werkruimte.

Voeg Notion opnieuw toe als je een andere werkruimte wilt koppelen.

## Een token plakken

Druk onder **Of plak een integratietoken** op **Je token ophalen**. Notion opent de pagina met integraties. Maak een interne integratie en geef toestemming om content en opmerkingen te lezen en toe te voegen, en gebruikersinformatie met e-mailadressen te lezen. Kopieer het token, plak het en druk op **Koppelen**.

Deel daarna in Notion je pagina's met de integratie via **Koppelingen** op elke pagina. Op je eigen computer vraagt `assistant connect notion` er ook om.

## Notion verwijderen

- Ga in het dashboard naar **Koppelingen**, open Notion en kies **Details** en daarna **Ontkoppelen**. Wat Notion al heeft opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** naast Notion op de installatiepagina drukken.

## Toegang in Notion intrekken

Ga in Notion naar **Instellingen** en **Koppelingen** en ontkoppel The Machine. Heb je een token geplakt? Verwijder dan de integratie op de integratiepagina.
