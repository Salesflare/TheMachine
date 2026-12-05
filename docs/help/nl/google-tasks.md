---
title: Google Tasks
area: connections
summary: Haal je open taken uit Google Tasks naar The Machine en bekijk je to-do's daar ook. Wat je aan de ene kant afrondt, is aan beide kanten afgerond.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 9f64aef6d942ab94
---
## Je taken overzetten

Koppel Google Tasks om de open taken uit je lijsten op te halen. De titels en deadlines worden ook overgenomen. Elke taak komt op Werk of Privé terecht, afhankelijk van waar die over gaat, net als een to-do die je toevoegt. Een taak die je in **Werk - The Machine** of **Privé - The Machine** zet, komt aan die kant terecht. De kaart ervan toont **Werk en privé**. Recent afgeronde taken worden bewaard als context en worden geen to-do's.

Verplaats een taak tussen die twee lijsten en de bijbehorende to-do verhuist mee. Google Tasks wordt nooit gedeeld met een Werk-Fleet.

Bij grote lijsten kan het importeren een paar rondes duren. **Activiteit** toont hoeveel to-do's zijn toegevoegd zodra de import klaar is. Daarna worden nieuwe taken en taken met een deadline vandaag of die onlangs zijn verstreken toegevoegd zodra ze relevant zijn. Een taak die je vanuit een Gmail-bericht hebt gemaakt, bevat een link naar dat bericht. Heeft dat gesprek al een open to-do van hetzelfde Gmail-adres, dan wordt de taak daaraan toegevoegd.

## Wat gesynchroniseerd blijft

- Als je een taak in Google Tasks afrondt, wordt de to-do hier gesloten. Met **Ongedaan maken** zet je die terug.
- Als je een taak in Google Tasks opnieuw opent, kan de to-do hier ook opnieuw worden geopend. Wijzigingen aan de titel of deadline van een open taak worden hier ook overgenomen.
- Verplaats je een taak naar een latere dag, dan wordt de bijbehorende to-do gesnoozed tot die dag. Verplaats je die naar vandaag of eerder, dan komt een gesnoozede to-do weer terug. Een to-do met Later versturen behoudt het tijdstip.
- Als je een van je taken in Google Tasks verwijdert, wordt de koppeling beëindigd en blijft de to-do hier staan.

## Je to-do's in Google Tasks

Je to-do's in **Voor jou** verschijnen ook in Google Tasks, met hun deadline en een link naar de to-do in de notities van de taak: persoonlijke to-do's in een lijst met de naam **Privé - The Machine**, werktaken in **Werk - The Machine**. Je kunt deze lijsten een andere naam geven. Een to-do waarvan het gebied nog niet zeker is, komt op Werk terecht en wordt verplaatst zodra het gebied bekend is.

Als je een to-do snoozet, blijft de kopie open en wordt die verplaatst naar de dag waarop de to-do terugkomt. Als de to-do op anderen wacht, krijgt de kopie de regel ‘Wacht op anderen’ in de notities en wordt die verplaatst naar het moment waarop het tijd is om weer contact op te nemen. De eigen deadline van de to-do blijft als regel ‘Deadline’ in de notities staan. Terug in **Voor jou** komen alleen de to-do's die je Machine heeft toegevoegd.

De berichten van de to-do blijven hier staan. Als je een kopie naar een andere lijst verplaatst, blijft de koppeling behouden zolang die link in de notities staat.

- Als je hier **Gedaan** of **Niet nodig** kiest, wordt de taak in Google Tasks afgerond, ook als je een van je eigen taken zelf sluit. Met **Ongedaan maken** open je die daar opnieuw. Er wordt niets verwijderd in Google Tasks.
- Als je een kopie in Google Tasks verwijdert, wordt de bijbehorende to-do hier gesloten als **Niet nodig**. Je kunt dit ongedaan maken met **Ongedaan maken**.
- Als je een taak in Google Tasks afrondt, wordt de bijbehorende to-do hier gesloten, net als bij je eigen taken.

Als je meerdere taakapps hebt gekoppeld, zoals Google Tasks en Todoist of twee Google Tasks-accounts, krijgt elke app alle to-do's. Als je een to-do in één app afrondt, wordt die hier gesloten en ook in de andere apps.

Schakel **Taken toevoegen en afronden** onder **Details** uit om dit te stoppen. Je taken worden nog steeds opgehaald. Schakel je dit weer in, dan worden alleen de to-do's die je vanaf dat moment kiest naar Google Tasks gestuurd.

## Koppelen

Ga naar **Koppelingen**, druk op **+ Toevoegen** en kies Google Tasks. Kies daarna **Inloggen met Google** en geef toegang tot je taken. Google vraagt hier zelf om, alleen wanneer je Google Tasks toevoegt. Bij je eerste login bij Google wordt deze toegang nooit gevraagd. Als je geen toegang geeft, verandert er verder niets: Gmail en Calendar blijven gekoppeld. Als je The Machine zelf beheert, koppel die dan eerst aan je account.

## Verwijderen

Ga naar **Koppelingen**, open Google Tasks en kies **Details** en vervolgens **Ontkoppelen**. Alleen de toegang tot je taken wordt ingetrokken. Gmail en Calendar blijven gekoppeld. De to-do's die al zijn opgehaald, blijven hier staan en je Google Tasks-lijsten blijven ongewijzigd.
