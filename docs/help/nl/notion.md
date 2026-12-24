---
title: Notion
area: connections
summary: Je Notion-pagina's, opmerkingen, vermeldingen en taken die aan jou zijn toegewezen. Reacties, nieuwe pagina's, bewerkingen en taken afronden wachten op jouw akkoord.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, machine/meetings/meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: df62086ee292d86b
---
## Wat hij leest

De pagina's die je Notion-koppeling kan zien. Hij haalt het volgende op:

- Opmerkingen bij je pagina's, reacties in discussies waaraan je deelneemt en opmerkingen waarin je wordt genoemd. Een opmerking waarvoor je iets moet doen, wordt een to-do.
- Database-items die aan jou zijn toegewezen, met hun deadline en status. Elk item wordt een to-do en de deadline verschijnt in **Agenda**. Zodra het item in Notion is afgerond, wordt de to-do automatisch gesloten. Met **Ongedaan maken** open je de to-do opnieuw.
- Pagina's die je de afgelopen 2 dagen hebt geschreven of bewerkt, met hun tekst. Een niet-aangevinkt selectievakje, een actiepunt of een follow-up na een meeting kan een to-do worden. De rest dient als context.
- Nieuwe pagina's die iemand anders toevoegt en die jij kunt zien, met hun tekst. In een database zijn dat alleen rijen die een app heeft gemaakt, zoals een notitie-app.
- Meetingnotities: meetingnotities van Notion AI en transcriptpagina's die een notitie-app schrijft, bijvoorbeeld als rijen in een meetingdatabase. Ze verschijnen bij de meeting in **Agenda**, met de aanduiding **Van Notion**, net als notities van Zoom of Granola. Alleen actiepunten voor jou worden to-do's. Aangevinkte vakjes en items voor anderen dienen als context.
- Een melding zonder geluid als iemand een pagina wijzigt waarvan je had gevraagd die aan te passen. Je krijgt nooit een meldingstoon.

Pagina's werken net als notities in [Obsidian](obsidian.md). Wanneer je een pagina bewerkt, wordt dezelfde pagina bijgewerkt. Wanneer je Machine aan een to-do werkt, leest hij alleen de pagina's die relevant zijn voor die to-do, en alleen in het gebied ervan. Wanneer je voor het eerst koppelt, worden je pagina's alleen als context toegevoegd, zodat je to-do's niet vollopen.

Als je een pagina verwijdert, naar de prullenbak verplaatst of niet langer deelt met The Machine, vergeet je Machine die pagina bij een volgende controle, inclusief de tekst, eerdere versies en opmerkingen.

Als een to-do verwijst naar iets wat je misschien hebt genoteerd, zoals een beslissing, prijs of plan, zoekt je Machine één keer in je pagina's, ook in oudere pagina's op basis van hun titel.

De eerste synchronisatie gaat 7 dagen terug. Daarna worden oudere pagina's geleidelijk toegevoegd als [geschiedenis](history.md), standaard tot ongeveer een jaar terug, zodat je Machine ze op betekenis kan vinden. Ze worden nooit to-do's. Personen worden aan je [Graph](graph.md) gekoppeld via hun e-mailadres. Als Notion dat niet deelt, gebeurt dat alleen op basis van een volledige naam die precies één persoon in je Graph heeft.

Wil je Notion alleen gebruiken om dingen te doen? Zet dan **Pagina's en opmerkingen lezen** uit onder **Details**.

## Wat hij kan doen

Als een to-do of meeting een andere pagina nodig heeft, leest je Machine die pagina alleen terwijl hij eraan werkt. Van een bestand op een pagina ziet hij alleen de naam. Hij vindt pagina's op basis van hun titel, niet op basis van de bestanden die erop staan.

Voor elk van deze acties vraagt hij eerst je akkoord bij de bijbehorende to-do:

- Reageren op een opmerking, in de bijbehorende discussie.
- Een nieuwe pagina maken. Die blijft privé totdat je hem deelt.
- Een pagina bewerken. Druk op **Wijzigingen nakijken** om elke alinea voor en na de wijziging te bekijken en druk daarna op **Opslaan**. Hij schrijft alleen naar de pagina zoals jij die hebt gezien. Als iemand de pagina intussen heeft gewijzigd, wordt er niets opgeslagen en meldt de to-do dat.
- Een taak die aan jou is toegewezen als afgerond markeren. Alleen de status wordt gewijzigd.

Hij verwijdert, deelt of verplaatst nooit een pagina.

## Koppelen

1. In het dashboard: **Koppelingen**, **Documenten en bestanden**, Notion. Of op de installatiepagina van een gehoste Machine via app.themachine.computer/setup: **Meer bronnen**, Notion. Op je eigen computer koppel je Notion eerst aan je account.
2. Druk op **Inloggen met Notion**, kies je werkruimte en de pagina's die Notion mag zien, en geef toegang.
3. Terug in The Machine controleert hij meteen de login en toont hij de naam van de werkruimte.

Voor een andere werkruimte voeg je Notion opnieuw toe.

## Een token plakken

Druk onder **Of plak een integratietoken** op **Je token ophalen**. Notion opent de pagina met integraties. Maak een interne integratie en geef toestemming om inhoud en opmerkingen te lezen en toe te voegen, en om gebruikersinformatie met e-mailadressen te lezen. Kopieer de token, plak hem en druk op **Koppelen**.

Deel je pagina's daarna in Notion met de integratie, onder **Koppelingen** op elke pagina. Op je eigen computer vraagt `assistant connect notion` er ook om.

## Verwijderen

- In het dashboard: **Koppelingen**, open Notion en kies **Details** en daarna **Ontkoppelen**. Wat al is opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op de installatiepagina op **Verwijderen** naast Notion drukken.

## Toegang intrekken in Notion

Ga in Notion naar **Instellingen**, **Koppelingen** en ontkoppel The Machine. Als je een token hebt geplakt, verwijder je de integratie op de integratiepagina.
