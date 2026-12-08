---
title: Google Tasks
area: connections
summary: Zet je open taken uit Google Tasks over naar The Machine en bekijk je to-do's daar ook. Rond je iets af in de ene app, dan is het ook in de andere afgerond.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 56311b234b9af683
---
## Je taken overzetten

Koppel Google Tasks om de open taken uit je lijsten over te zetten. De titels en deadlines worden ook overgezet. Elke taak komt in Werk of Privé terecht, afhankelijk van waar die over gaat, net als een to-do die je zelf toevoegt. Een taak die je in **Werk - The Machine** of **Persoonlijk - The Machine** zet, komt in die categorie terecht en de kaart ervan toont **Werk en privé**. Recent afgeronde taken worden bewaard als context en worden geen to-do's.

Verplaats een taak tussen die twee lijsten en de bijbehorende to-do wordt ook verplaatst. Google Tasks wordt nooit gedeeld met een Werk-Fleet.

Bij lange lijsten kan het meerdere rondes duren. In **Activiteit** zie je hoeveel to-do's zijn overgezet zodra het importeren klaar is. Daarna worden nieuwe taken en taken met een deadline vandaag of die onlangs zijn verlopen overgezet wanneer dat nodig is. Een taak die je vanuit een Gmail-bericht hebt gemaakt, bevat een link naar dat bericht. Staat er in dat gesprek al een open to-do van hetzelfde Gmail-adres, dan wordt de taak daaraan toegevoegd.

## Wat gesynchroniseerd blijft

- Als je een taak in Google Tasks afrondt, wordt de to-do hier ook afgerond. Met **Ongedaan maken** zet je die terug.
- Als je een taak in Google Tasks opnieuw opent, kan de to-do hier ook weer worden geopend. Wijzigingen aan de titel of deadline van een open taak worden hier ook doorgevoerd.
- Verplaats je een taak naar een latere dag, dan wordt de to-do gesnoozed tot die dag. Verplaats je de taak naar vandaag of eerder, dan wordt een gesnoozede to-do weer actief. Een to-do met **Later versturen** behoudt het tijdstip.
- Als je een van je taken in Google Tasks verwijdert, wordt de koppeling beëindigd en blijft de to-do hier staan.

## Je to-do's in Google Tasks

Je open to-do's verschijnen ook in Google Tasks, ook als ze gesnoozed zijn of op anderen wachten. Ze krijgen hun deadline en een link naar de to-do in de notities van de taak. To-do's voor Privé komen in een lijst met de naam **Persoonlijk - The Machine** en to-do's voor Werk in **Werk - The Machine**. Je kunt deze lijsten een andere naam geven. Een to-do waarvan de categorie nog niet vaststaat, komt in Werk terecht en wordt verplaatst zodra de categorie bekend is.

Als je een to-do snoozet, blijft de kopie open en wordt die verplaatst naar de dag waarop de to-do terugkomt. Als de to-do op anderen wacht, krijgt de kopie een regel met 'Wacht op anderen' in de notities en wordt die verplaatst naar het moment waarop je moet opvolgen. De eigen deadline van de to-do blijft als een regel met 'Deadline' in de notities staan. In **Voor jou** verschijnen alleen to-do's die je Machine heeft toegevoegd.

Een to-do die afgerond lijkt, wordt afgevinkt in Google Tasks en wordt opnieuw geopend als die terugkomt. Een nieuwe titel hier wordt ook aan de kopie doorgegeven, tenzij je de titel tussentijds in Google Tasks hebt gewijzigd. Dan blijft jouw titel staan.

De berichten van de to-do blijven hier staan. Als je een kopie naar een andere lijst verplaatst, blijft de link behouden, zolang die link in de notities staat.

- Als je hier een taak markeert als Gedaan of Niet nodig, wordt die ook afgerond in Google Tasks. Dat geldt ook voor je eigen taken wanneer je ze zelf afrondt. Met **Ongedaan maken** open je de taak daar opnieuw. Er wordt niets verwijderd in Google Tasks.
- Als je een kopie verwijdert in Google Tasks, wordt de bijbehorende to-do hier gemarkeerd als Niet nodig. Je kunt dit ongedaan maken met **Ongedaan maken**.
- Als je een taak in Google Tasks afrondt, wordt de bijbehorende to-do hier ook afgerond, net als bij je eigen taken.

Als er meerdere taakapps zijn gekoppeld, zoals Google Tasks en Todoist of twee Google Tasks-accounts, wordt elke to-do naar elke app gestuurd. Rond je een taak in één app af, dan wordt de to-do hier afgerond en ook de kopieën ervan in de andere apps.

Schakel **Taken toevoegen en afronden** onder **Details** uit om dit te stoppen. Je taken worden nog steeds overgezet. Zet je de optie weer aan, dan worden alleen de to-do's die je vanaf dat moment kiest naar Google Tasks gestuurd.

## Koppelen

Ga naar **Koppelingen**, druk op **+ Toevoegen**, kies Google Tasks en kies daarna **Inloggen met Google**. Geef vervolgens toegang tot je taken. Google vraagt hier zelf om, alleen wanneer je Google Tasks toevoegt. Je eerste Google-login geeft geen toegang tot je taken. Als je geen toegang geeft, verandert er verder niets: Gmail en Calendar blijven gekoppeld zoals ze zijn. Als je The Machine zelf beheert, koppel die dan eerst aan je account.

## Verwijderen

Ga naar **Koppelingen**, open Google Tasks en kies daarna **Details** en **Ontkoppelen**. Hiermee verwijder je alleen de toegang tot je taken. Gmail en Calendar blijven gekoppeld. De to-do's die al zijn overgezet, blijven hier staan en je Google Tasks-lijsten blijven ongewijzigd.
