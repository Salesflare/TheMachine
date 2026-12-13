---
title: Notion
area: connections
summary: Je Notion-pagina's, opmerkingen, vermeldingen en taken die aan jou zijn toegewezen. Reacties, nieuwe pagina's, bewerkingen en taken als gedaan markeren wachten op je goedkeuring.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 9dad02ca9db240c6
---
## Wat er wordt gelezen

De pagina's die je Notion-koppeling kan zien. Deze gegevens worden opgehaald:

- Opmerkingen bij je pagina's, reacties in discussies waaraan je deelneemt en opmerkingen waarin je wordt genoemd. Een opmerking waarvoor je iets moet doen, wordt een to-do.
- Database-items die aan jou zijn toegewezen, inclusief deadline en status. Elk item wordt een to-do en de deadline wordt weergegeven in **Kalender**. Zodra het item in Notion is afgerond, wordt de to-do automatisch gesloten. Met **Ongedaan maken** open je de to-do opnieuw.
- Pagina's die je de afgelopen 2 dagen hebt geschreven of bewerkt, met de tekst erbij. Een niet-aangevinkt selectievakje, actiepunt of follow-up na een meeting kan een to-do worden. De rest dient als context.
- Nieuwe pagina's die iemand anders toevoegt en die jij kunt zien, inclusief de tekst. In een database gaat het alleen om rijen die door een app zijn gemaakt, zoals een notitie-app.
- Meetingnotities: Notion AI-meetingnotities en transcriptpagina's die een notitie-app schrijft, bijvoorbeeld als rijen in een meetingdatabase. Ze worden bij de meeting in **Kalender** weergegeven, met het label **Van Notion**, net als notities van Zoom of Granola. Alleen actiepunten die voor jou zijn, worden to-do's. Aangevinkte vakjes en actiepunten voor anderen dienen als context.
- Een stille melding wanneer iemand een pagina wijzigt die je had gevraagd aan te passen. Je Machine geeft nooit een meldingstonen.

Pagina's werken net als [Obsidian](obsidian.md)-notities. Wanneer je een pagina bewerkt, wordt dezelfde pagina bijgewerkt. Als je Machine aan een to-do werkt, leest hij alleen de pagina's die daarvoor relevant zijn, en alleen in het gebied van die to-do. Van een bestand op een pagina ziet hij alleen de naam. Hij zoekt pagina's op basis van de titel, niet op basis van de bestanden die erop staan.

Wanneer je een pagina verwijdert, naar de prullenbak verplaatst of niet langer met The Machine deelt, vergeet je Machine die pagina bij een volgende controle: de tekst, eerdere versies en opmerkingen.

Als een to-do betrekking heeft op iets wat je mogelijk hebt opgeschreven, zoals een beslissing, prijs of plan, doorzoekt je Machine je pagina's één keer. Daarbij doorzoekt hij ook oudere pagina's op basis van hun titel.

De eerste synchronisatie gaat 7 dagen terug. Daarna worden oudere pagina's geleidelijk opgehaald als [geschiedenis](history.md), standaard ongeveer een jaar terug, zodat je Machine ze op betekenis kan vinden. Ze worden nooit to-do's. Mensen worden aan je [Graph](graph.md) gekoppeld op basis van hun e-mailadres. Als Notion geen e-mailadres deelt, gebeurt dat alleen op basis van een volledige naam die precies overeenkomt met die van één persoon in je Graph.

Als je Notion alleen wilt gebruiken om dingen te doen, schakel je **Pagina's en opmerkingen lezen** uit onder **Details**.

## Wat ermee kan

Als een to-do of meeting een andere pagina nodig heeft, leest je Machine die ene pagina, alleen terwijl hij eraan werkt. Van een bestand op een pagina ziet hij alleen de naam. Hij zoekt pagina's op basis van de titel, niet de bestanden erop.

Voor elk van deze acties wacht je Machine op je goedkeuring bij de bijbehorende to-do:

- Reageren op een opmerking in de bijbehorende discussie.
- Een nieuwe pagina maken. Die blijft privé totdat je hem deelt.
- Een pagina bewerken. Druk op **Wijzigingen nakijken** om elke alinea vóór en na de bewerking te bekijken, en druk daarna op **Opslaan**. Je Machine schrijft alleen naar de pagina zoals jij die hebt gezien. Als iemand de pagina intussen heeft gewijzigd, wordt er niets opgeslagen en vermeldt de to-do dat.
- Een taak die aan jou is toegewezen als gedaan markeren. Alleen de status wordt gewijzigd.

Je Machine verwijdert, deelt of verplaatst nooit een pagina.

## Koppelen

1. Open in het dashboard **Koppelingen**, **Documenten en bestanden** en vervolgens Notion. Of open op een gehoste Machine de installatiepagina op app.themachine.computer/setup en kies **Meer bronnen** en vervolgens Notion. Koppel Notion op je eigen computer eerst aan je account.
2. Druk op **Inloggen met Notion**, kies je werkruimte en de pagina's die je Machine mag zien en geef toegang.
3. Terug in The Machine controleert hij meteen of je bent ingelogd en toont hij de naam van de werkruimte.

Voeg Notion opnieuw toe om een andere werkruimte te koppelen.

## Plak in plaats daarvan een token

Druk onder **Of plak een integratietoken** op **Je token ophalen**. Notion opent de integratiepagina. Maak een interne integratie aan en geef toestemming om inhoud en opmerkingen te lezen en toe te voegen, en gebruikersgegevens met e-mailadressen te lezen. Kopieer het token, plak het en druk op **Koppelen**.

Deel daarna je pagina's in Notion met de integratie, via **Koppelingen** op elke pagina. Op je eigen computer vraagt `assistant connect notion` er ook om.

## De koppeling verwijderen

- Open in het dashboard **Koppelingen**, open Notion en kies **Details** en vervolgens **Ontkoppelen**. De gegevens die al zijn opgehaald, blijven staan.
- Op een gehoste Machine kun je ook op de installatiepagina op **Verwijderen** naast Notion drukken.

## Toegang intrekken in Notion

Ga in Notion naar **Instellingen**, **Koppelingen** en ontkoppel The Machine. Als je een token hebt geplakt, verwijder je de integratie op de integratiepagina.
