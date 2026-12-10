---
title: Google Tasks
area: connections
summary: Neem je open taken uit Google Tasks over naar The Machine en bekijk ze daar ook als to-do's. Rond je een taak aan de ene kant af, dan is die aan beide kanten afgerond.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 1f99fc56da4a1429
---
## Je taken overzetten

Koppel Google Tasks om de open taken uit je lijsten over te nemen. De titels en deadlines worden ook overgenomen. Elke taak komt in Werk of Privé terecht, afhankelijk van waar die over gaat, net als een to-do die je zelf toevoegt. Een taak die je in **Werk - The Machine** of **Privé - The Machine** zet, komt aan die kant terecht. Op de kaart staat **Werk en privé**. Recent afgeronde taken blijven bewaard als context en worden geen to-do's.

Verplaats je een taak tussen die twee lijsten, dan verhuist de bijbehorende to-do mee. Google Tasks wordt nooit gedeeld met een Werk-Fleet.

Grote lijsten worden misschien in meerdere rondes overgenomen. Als het importeren klaar is, zie je in **Activiteit** hoeveel to-do's zijn overgenomen. Daarna worden nieuwe taken en taken met een deadline vandaag of die pas kort geleden zijn verlopen overgenomen wanneer dat nodig is. Een taak die je vanuit een Gmail-bericht hebt gemaakt, linkt terug naar dat bericht. Staat er in die conversatie al een open to-do van hetzelfde Gmail-adres, dan wordt de taak daaraan toegevoegd.

## Wat gesynchroniseerd blijft

- Als je een taak in Google Tasks afrondt, wordt de to-do hier gesloten. Met **Ongedaan maken** zet je die weer open.
- Als je een taak in Google Tasks weer opent, kan de to-do hier ook weer opengaan. Wijzigingen aan de titel of deadline van een open taak worden hier ook bijgewerkt.
- Verplaats je een taak naar een latere dag, dan wordt de to-do tot die dag gesnoozed. Verplaats je de taak naar vandaag of eerder, dan wordt een gesnoozede to-do weer actief. Een to-do met Later versturen behoudt het tijdstip.
- Verwijder je een van je taken in Google Tasks, dan wordt de koppeling beëindigd en blijft de to-do hier staan.

## Je to-do's in Google Tasks

Je open to-do's verschijnen ook in Google Tasks, ook als ze gesnoozed zijn of op iemand wachten. Ze krijgen hun deadline en een link naar de to-do in The Machine in de notities van de taak. To-do's voor Privé komen in een lijst met de naam **Privé - The Machine**, en to-do's voor Werk in **Werk - The Machine**. Je kunt deze lijsten een andere naam geven. Een to-do waarvan nog niet zeker is bij welk gebied die hoort, komt in Werk terecht en wordt verplaatst zodra het gebied bekend is.

De kopieën staan in dezelfde volgorde als je to-do's in The Machine: eerst de to-do's die je aandacht nodig hebben, daarna de to-do's die op iemand wachten en vervolgens de gesnoozede to-do's, elk met de datum waarop ze terugkomen. Sleep je een kopie ergens anders naartoe, dan blijft die daar staan totdat de volgorde in The Machine verandert.

Als je een to-do snoozet, blijft de kopie open en wordt die verplaatst naar de dag waarop de to-do terugkomt. Als de to-do op iemand anders wacht, wordt de kopie verplaatst naar het moment waarop het tijd is om weer contact op te nemen. De oorspronkelijke deadline blijft staan op de to-do in The Machine. In de notities van een kopie staat één regel **Openen in The Machine**, naast alles wat je zelf hebt toegevoegd.

Een to-do die afgerond lijkt, wordt afgevinkt in Google Tasks en gaat weer open als die terugkomt. Een nieuwe titel hier wordt ook bijgewerkt in de kopie, tenzij je de titel daarna in Google Tasks hebt gewijzigd. In dat geval blijft jouw titel daar staan.

De berichten van de to-do blijven hier staan. Verplaats je een kopie naar een andere lijst, dan blijft de link werken zolang de link in de notities staat.

- Als je hier een taak afrondt of op Niet nodig zet, wordt die taak afgerond in Google Tasks. Dat geldt ook voor je eigen taken die je zelf sluit. Met **Ongedaan maken** open je de taak daar weer. Er wordt niets verwijderd in Google Tasks.
- Verwijder je een kopie in Google Tasks, dan wordt de bijbehorende to-do hier gesloten als Niet nodig. Je kunt dit ongedaan maken met **Ongedaan maken**.
- Als je een taak in Google Tasks afrondt, wordt de bijbehorende to-do hier gesloten, net als bij je eigen taken.

Als je meerdere taakapps hebt gekoppeld, bijvoorbeeld Google Tasks en Todoist of twee Google Tasks-accounts, krijgt elke app alle to-do's. Als je een to-do in één app afrondt, wordt die hier en in de andere apps gesloten.

Schakel **Taken toevoegen en afronden** uit onder **Details** om dit te stoppen. Je taken worden nog steeds overgenomen. Zet je dit weer aan, dan gaan alleen de to-do's die je vanaf dat moment kiest naar Google Tasks.

## Koppelen

Ga naar **Koppelingen**, druk op **+ Toevoegen**, kies Google Tasks en daarna **Inloggen met Google**. Geef vervolgens toegang tot je taken. Google vraagt hier zelf om, alleen wanneer je Google Tasks toevoegt. Bij je eerste login bij Google wordt deze toegang niet gevraagd. Als je geen toegang geeft, verandert er verder niets: Gmail en Calendar blijven gekoppeld zoals ze zijn. Gebruik je The Machine zelf, koppel die dan eerst aan je account.

## Verwijderen

Ga naar **Koppelingen**, open Google Tasks en kies **Details** en **Ontkoppelen**. Alleen de toegang tot je taken wordt verwijderd. Gmail en Calendar blijven gekoppeld. De to-do's die al zijn overgenomen, blijven hier staan en je Google Tasks-lijsten blijven zoals ze zijn.
