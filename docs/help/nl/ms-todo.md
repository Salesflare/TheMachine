---
title: Microsoft To Do
area: connections
summary: Importeer je openstaande taken uit Microsoft To Do in The Machine en bekijk je to-do's daar ook. Wat je aan de ene kant als Gedaan markeert, is aan beide kanten Gedaan.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 150a0831ddb3d939
---
## Zet je taken over

Koppel Microsoft To Do om de openstaande taken uit je eigen lijsten te importeren. Je hoeft ze niet eerst te exporteren. De titels en deadlines worden ook overgenomen. Gedeelde lijsten worden niet geïmporteerd. Elke taak komt terecht bij Werk of Privé, afhankelijk van waar die over gaat, net als een to-do die je toevoegt. Een taak die je in **Werk - The Machine** of **Privé - The Machine** zet, komt aan die kant terecht. Recent afgeronde taken blijven bewaard als context en worden geen to-do's.

Verplaats een taak tussen die twee lijsten en de bijbehorende to-do wordt ook verplaatst. Microsoft To Do wordt nooit gedeeld met een Werk-Fleet.

Voor grote lijsten kan het importeren een paar keer nodig zijn. In **Activiteit** zie je na afloop hoeveel to-do's zijn geïmporteerd. Daarna worden nieuwe taken en taken met een deadline vandaag of die onlangs verstreken is, geïmporteerd wanneer dat relevant is. Een gemarkeerde e-mail linkt terug naar Outlook. Staat er in je gekoppelde Outlook-postvak al een open to-do voor hetzelfde gesprek, dan wordt de taak daaraan toegevoegd.

## Wat gesynchroniseerd blijft

- Als je een taak in Microsoft To Do als Gedaan markeert, wordt de to-do hier gesloten. Met **Ongedaan maken** zet je die terug.
- Als je een taak in Microsoft To Do opnieuw opent, kan de to-do hier ook weer opengaan. Wijzigingen in de titel of deadline van een open taak worden hier ook bijgewerkt.
- Als je een van je taken in Microsoft To Do verwijdert, wordt de koppeling beëindigd en blijft de to-do hier staan.

## Je to-do's in Microsoft To Do

Je to-do's in **Voor jou** verschijnen ook in Microsoft To Do, met hun deadline en een link naar de to-do: persoonlijke to-do's in een lijst met de naam **Privé - The Machine**, en zakelijke to-do's in **Werk - The Machine**. Je kunt deze lijsten een andere naam geven. Een to-do waarvan het nog niet duidelijk is bij welk gebied die hoort, komt in Werk terecht en wordt verplaatst zodra dat bekend is.

De berichten bij de to-do blijven hier staan. Een lijst met de naam **The Machine** van eerder wordt **Werk - The Machine**, inclusief de taken.

Als een to-do niet meer in **Voor jou** staat omdat die op anderen wacht of omdat je die snoozet, wordt de kopie ervan in Microsoft To Do afgerond. Zodra de to-do weer terug is, wordt die daar opnieuw geopend. Als een van deze lijsten gedeeld is, worden er geen kopieën aan toegevoegd. Als je een kopie naar een andere eigen, niet-gedeelde lijst verplaatst, blijft de koppeling behouden. Verplaats je een taak naar een gedeelde lijst of deel je de lijst, dan past je Machine de taak niet meer aan.

- Als je hier een to-do op Gedaan of Niet nodig zet, wordt de taak in Microsoft To Do afgerond. Dit geldt ook voor je eigen taken als je die zelf afsluit. Met **Ongedaan maken** open je de taak daar opnieuw. Je eigen taken worden nooit verwijderd uit Microsoft To Do. Microsoft To Do kan een taak niet tussen lijsten verplaatsen. Daarom wordt er een kopie gemaakt in de andere lijst als de taak naar een ander gebied verhuist, en wordt de oude kopie verwijderd. Een kopie waaraan je notities, een herinnering of een bestand hebt toegevoegd, blijft staan waar die is.
- Als je een kopie in Microsoft To Do verwijdert, wordt de bijbehorende to-do hier gesloten als Niet nodig. Je kunt dit ongedaan maken met **Ongedaan maken**.
- Als je een taak in Microsoft To Do als Gedaan markeert, wordt de bijbehorende to-do hier gesloten, net als bij je eigen taken.

Als je meerdere taakapps hebt gekoppeld, zoals Microsoft To Do en Todoist of twee Microsoft To Do-accounts, krijgt elke app elke to-do. Als je een to-do in één app als Gedaan markeert, wordt die hier gesloten en ook in de andere apps.

Schakel **Taken toevoegen en afronden** uit onder **Details** om dit te stoppen. Je taken worden nog steeds geïmporteerd. Als je dit weer inschakelt, wordt alleen wat je vanaf dat moment kiest naar Microsoft To Do gestuurd.

## Koppelen

Ga naar **Koppelingen**, klik op **+ Toevoegen**, kies Microsoft To Do, klik daarna op **Inloggen met Microsoft** en geef toegang. Je kunt een persoonlijk, werk- of schoolaccount gebruiken. Er wordt niet gevraagd of het om Werk of Privé gaat. Op de kaart staat **Werk en privé**. Op een gehoste Machine vind je Microsoft To Do ook onder **Meer bronnen** op je installatiepagina. Als je The Machine zelf host, koppel hem dan eerst aan je account.

## Verwijderen

Ga naar **Koppelingen**, open Microsoft To Do en kies **Details** en **Ontkoppelen**. Op een gehoste Machine kies je **Verwijderen** op je installatiepagina. De to-do's die al zijn geïmporteerd, blijven hier staan en je Microsoft To Do-lijsten blijven ongewijzigd.
