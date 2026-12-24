---
title: Notion
area: connections
summary: Je Notion-pagina's, opmerkingen, vermeldingen en taken die aan jou zijn toegewezen. Reacties, nieuwe pagina's, bewerkingen en taken als gedaan markeren wachten op je akkoord.
covers: connector:notion
code: connectors/notion.py, machine/sending/doc_writes.py, machine/todos/notion_heads_up.py, machine/meetings/meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 2ef457acf5f2edc0
---
## Wat er wordt gelezen

De pagina's die je Notion-koppeling kan zien. Dit wordt opgehaald:

- Opmerkingen bij je pagina's, reacties in discussies waaraan je deelneemt en opmerkingen waarin je wordt genoemd. Een opmerking waarvoor jij iets moet doen, wordt een to-do.
- Database-items die aan jou zijn toegewezen, met hun deadline en status. Elk item wordt een to-do en de deadline staat in **Agenda**. Zodra het item in Notion is afgerond, wordt de to-do automatisch afgesloten. Met **Ongedaan maken** wordt hij weer geopend.
- Pagina's die je in de afgelopen 2 dagen hebt geschreven of bewerkt, met de tekst ervan. Een open selectievakje, een actiepunt of een vervolgactie na een meeting kan een to-do worden. De rest is context.
- Nieuwe pagina's die iemand anders toevoegt en die jij kunt zien, met de tekst ervan. In een database worden alleen rijen opgehaald die door een app zijn gemaakt, zoals een notitie-app.
- Meetingnotities: Notion AI-meetingnotities en transcriptpagina's die een notitie-app schrijft, bijvoorbeeld als rijen in een meetingdatabase. Ze staan bij de meeting in **Agenda**, met de aanduiding **Van Notion**, net als notities van Zoom of Granola. Alleen actiepunten voor jou worden to-do's. Aangevinkte vakjes en items voor anderen zijn context.
- Een melding zonder geluid wanneer iemand een pagina wijzigt die je hebt gevraagd aan te passen. Er klinkt nooit een melding.

Pagina's werken net als [Obsidian](obsidian.md). Wanneer je een pagina bewerkt, wordt diezelfde pagina bijgewerkt. Wanneer je Machine aan een to-do werkt, leest hij alleen de pagina's die relevant zijn voor die to-do, en alleen in het gebied van de to-do. Wanneer je voor het eerst koppelt, worden je pagina's alleen als context opgehaald, zodat je to-do's er niet door vollopen.

Wanneer je een pagina verwijdert, naar de prullenbak verplaatst of niet langer deelt met The Machine, vergeet je Machine die bij een latere controle: de tekst, eerdere versies en opmerkingen.

Wanneer een to-do iets aan de orde stelt dat je misschien hebt opgeschreven, zoals een beslissing, prijs of plan, zoekt je Machine één keer in je pagina's, ook in oudere pagina's op basis van hun titel.

De eerste synchronisatie gaat 7 dagen terug. Daarna worden je oudere pagina's geleidelijk opgehaald als [geschiedenis](history.md), standaard ongeveer een jaar terug, zodat je Machine ze op betekenis kan vinden. Ze worden nooit to-do's. Mensen worden aan je [Graph](graph.md) gekoppeld via hun e-mailadres. Als Notion geen e-mailadres deelt, gebeurt dat alleen via een volledige naam die precies bij één persoon in je Graph hoort.

Wil je dit alleen gebruiken om dingen uit te voeren, schakel dan **Pagina's en opmerkingen lezen** uit onder **Details**.

## Wat ermee kan

Wanneer een to-do of meeting een andere pagina nodig heeft, leest je Machine die ene pagina, alleen terwijl hij eraan werkt. Van een bestand op een pagina ziet hij alleen de naam. Hij zoekt pagina's op titel, niet de bestanden die erop staan.

Voor elk van deze acties wacht je Machine op je akkoord bij de bijbehorende to-do:

- Reageren op een opmerking in de bijbehorende discussie.
- Een nieuwe pagina maken. Die is privé totdat je hem deelt.
- Een pagina bewerken. Druk op **Wijzigingen nakijken** om elke alinea voor en na de wijziging te zien en druk daarna op **Opslaan**. De tekst wordt alleen in de pagina gezet zoals jij die hebt bekeken. Als iemand de pagina ondertussen heeft gewijzigd, wordt er niets opgeslagen en staat dat in de to-do.
- Een taak die aan jou is toegewezen als gedaan markeren. Alleen de status verandert.

Pagina's verwijderen, delen of verplaatsen kan hij nooit.

## Koppelen

1. Ga in het dashboard naar **Koppelingen**, **Documenten en bestanden**, Notion. Of ga op een gehoste Machine naar de installatiepagina op app.themachine.computer/setup en kies **Meer bronnen**, Notion. Koppel het op je eigen computer eerst aan je account.
2. Druk op **Inloggen met Notion**, kies je werkruimte en de pagina's die Notion mag zien en geef toegang.
3. Terug in The Machine wordt de login meteen gecontroleerd en verschijnt de naam van de werkruimte.

Voeg Notion opnieuw toe voor een andere werkruimte.

## Een token plakken

Druk onder **Of plak een integratietoken** op **Je token ophalen**. Notion opent de pagina met integraties: maak een interne integratie, geef toestemming om inhoud en opmerkingen te lezen en toe te voegen, en om gebruikersinformatie met e-mailadressen te lezen. Kopieer het token, plak het en druk op **Koppelen**.

Deel je pagina's daarna in Notion met de integratie, onder **Koppelingen** op elke pagina. Op je eigen computer vraagt `assistant connect notion` er ook om.

## Verwijderen

- Ga in het dashboard naar **Koppelingen**, open Notion en kies **Details** en vervolgens **Ontkoppelen**. Wat al is opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op de installatiepagina naast Notion op **Verwijderen** drukken.

## Toegang intrekken in Notion

Ga in Notion naar **Instellingen**, **Koppelingen** en ontkoppel The Machine. Heb je een token geplakt, verwijder dan de integratie op de pagina met integraties.
