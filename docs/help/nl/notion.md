---
title: Notion
area: connections
summary: Je Notion-pagina's, opmerkingen, vermeldingen en taken die aan jou zijn toegewezen. Antwoorden, nieuwe pagina's, wijzigingen en taken als gedaan markeren wachten op je goedkeuring.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 6a101153493bd0c6
---
## Wat het leest

De pagina's die je Notion-koppeling kan zien. Hij haalt het volgende op:

- Opmerkingen op je pagina's, reacties in discussies waaraan je deelneemt en opmerkingen waarin je wordt genoemd. Wat je aandacht nodig heeft, wordt een to-do.
- Database-items die aan jou zijn toegewezen, met hun deadline en status. Elk item wordt een to-do en de deadline verschijnt in **Agenda**. Zodra het item in Notion is afgerond, wordt de to-do automatisch gesloten. Met **Ongedaan maken** open je hem opnieuw.
- Pagina's die je in de afgelopen 2 dagen hebt geschreven of bewerkt, met hun tekst. Een niet-aangevinkt selectievakje, een actiepunt of een vervolgactie na een meeting kan een to-do worden. De rest dient als context.
- Nieuwe pagina's die iemand anders toevoegt en die jij kunt zien, met hun tekst. In een database gaat het alleen om rijen die door een app zijn gemaakt, zoals een notitie-app.
- Meetingnotities: meetingnotities van Notion AI en transcriptpagina's die een notitie-app schrijft, bijvoorbeeld als rijen in een meetingdatabase. Ze verschijnen bij de meeting in **Agenda**, met de aanduiding **Van Notion**, net als notities van Zoom of Granola. Alleen actiepunten voor jou worden to-do's. Aangevinkte vakjes en items voor anderen dienen als context.
- Een stille melding wanneer iemand een pagina wijzigt die je hebt gevraagd aan te passen. Je krijgt nooit een geluidssignaal.

Pagina's werken net als notities in [Obsidian](obsidian.md). Wanneer je een pagina bewerkt, wordt dezelfde pagina bijgewerkt. Wanneer je Machine aan een to-do werkt, leest hij alleen de pagina's die daarmee te maken hebben, en alleen in het gebied van die to-do. Wanneer je voor het eerst koppelt, worden je pagina's alleen als context toegevoegd. Zo komen ze niet als to-do's in je lijst.

Wanneer een to-do iets activeert wat je misschien hebt opgeschreven, zoals een beslissing, prijs of plan, doorzoekt je Machine je pagina's één keer, ook oudere pagina's op basis van hun titel.

De eerste synchronisatie gaat 7 dagen terug. Daarna worden oudere pagina's geleidelijk toegevoegd als [geschiedenis](history.md), standaard ongeveer een jaar terug, zodat je Machine ze op betekenis kan vinden. Ze worden nooit to-do's. Mensen worden aan je [Graph](graph.md) gekoppeld op basis van hun e-mailadres. Als Notion geen e-mailadres deelt, gebeurt dat alleen op basis van een volledige naam die precies één persoon in je Graph heeft.

Wil je Notion alleen gebruiken om dingen te doen, schakel dan **Pagina's en opmerkingen lezen** uit onder **Details**.

## Wat het kan doen

Wanneer een to-do of meeting een andere pagina nodig heeft, leest je Machine die ene pagina alleen terwijl hij eraan werkt. Van een bestand op een pagina ziet hij alleen de naam. Hij vindt pagina's op basis van hun titel, niet de bestanden die erop staan.

Voor elk van deze acties wacht je Machine op je goedkeuring via de bijbehorende to-do:

- Reageren op een opmerking in de bijbehorende discussie.
- Een nieuwe pagina maken. Die blijft privé totdat je hem deelt.
- Een pagina bewerken. Druk op **Wijzigingen nakijken** om elke alinea voor en na de wijziging te bekijken en druk daarna op **Opslaan**. Je Machine schrijft alleen naar de pagina zoals jij die hebt bekeken. Als iemand de pagina intussen heeft gewijzigd, wordt er niets opgeslagen en meldt de to-do dat.
- Een aan jou toegewezen taak als gedaan markeren. Alleen de status verandert.

Je Machine verwijdert, deelt of verplaatst nooit een pagina.

## Koppelen

1. In het dashboard: **Koppelingen**, **Documenten en bestanden**, Notion. Of op de installatiepagina van een gehoste Machine op app.themachine.computer/setup: **Meer bronnen**, Notion. Koppel Notion eerst aan je account als je Machine op je eigen computer staat.
2. Druk op **Inloggen met Notion**, kies je werkruimte en de pagina's die Notion mag zien en geef toegang.
3. Terug in The Machine controleert hij meteen de login en toont hij de naam van de werkruimte.

Voeg Notion opnieuw toe voor een andere werkruimte.

## Plak liever een token

Druk onder **Of plak een integratietoken** op **Je token ophalen**. Notion opent de pagina met integraties. Maak een interne integratie en geef die toestemming om content en opmerkingen te lezen en in te voegen, en gebruikersinformatie met e-mailadressen te lezen. Kopieer het token, plak het en druk op **Koppelen**.

Deel daarna je pagina's in Notion met de integratie, onder **Koppelingen** op elke pagina. Op je eigen computer vraagt `assistant connect notion` er ook om.

## De koppeling verwijderen

- In het dashboard: **Koppelingen**, open Notion en kies **Details** en daarna **Ontkoppelen**. Wat al is opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** naast Notion op je installatiepagina drukken.

## De toegang in Notion intrekken

Ga in Notion naar **Instellingen**, **Koppelingen** en ontkoppel The Machine. Heb je een token geplakt, verwijder dan de integratie op de pagina met integraties.
