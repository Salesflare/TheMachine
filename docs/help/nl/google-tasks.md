---
title: Google Tasks
area: connections
summary: Haal je open taken uit Google Tasks naar The Machine en bekijk je to-do's daar ook. Wat je aan de ene kant afrondt, is aan beide kanten afgerond.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: b095632d297baaa2
---
## Verplaats je taken

Koppel Google Tasks om de open taken uit je lijsten op te halen. De titels en deadlines worden meegenomen. Elke taak komt in Werk of Privé terecht, afhankelijk van waar die over gaat, net als een to-do die je zelf toevoegt. Een taak die je in **Werk - The Machine** of **Privé - The Machine** zet, komt aan die kant terecht en de kaart toont **Werk en privé**. Onlangs afgeronde taken blijven bewaard voor context en worden geen to-do's.

Verplaats een taak tussen die twee lijsten en de bijbehorende to-do verhuist mee. Google Tasks wordt nooit gedeeld met een Werk-Fleet.

Grote lijsten kunnen meerdere rondes nodig hebben. **Activiteit** laat zien hoeveel to-do's zijn opgehaald zodra de import klaar is. Daarna worden nieuwe taken en taken met een deadline vandaag of die onlangs zijn verlopen opgehaald wanneer dat relevant is. Een taak die je vanuit een Gmail-bericht hebt gemaakt, linkt terug naar dat bericht. Staat er in dat gesprek al een open to-do van hetzelfde Gmail-adres, dan wordt de taak daaraan toegevoegd.

## Wat gesynchroniseerd blijft

- Als je een taak in Google Tasks afrondt, wordt de to-do hier gesloten. Met **Ongedaan maken** zet je die terug.
- Als je een taak in Google Tasks opnieuw opent, kan de to-do hier ook opnieuw worden geopend. Wijzigingen aan de titel of deadline van een open taak worden hier ook overgenomen.
- Verplaats je een taak naar een latere dag, dan wordt de bijbehorende to-do gesnoozed tot die dag. Verplaats je de taak naar vandaag of eerder, dan komt een gesnoozede to-do weer terug. Een to-do met Later versturen behoudt de ingestelde tijd.
- Als je een van je taken in Google Tasks verwijdert, wordt de koppeling verbroken en blijft de to-do hier staan.

## Je to-do's in Google Tasks

Je open to-do's verschijnen ook in Google Tasks, inclusief gesnoozede to-do's en to-do's waarop je wacht. Ze krijgen hun deadline en een link naar de to-do in de notities van de taak: to-do's voor Privé komen in een lijst met de naam **Privé - The Machine**, en to-do's voor Werk in **Werk - The Machine**. Je kunt deze lijsten hernoemen. Een to-do waarvan het gebied nog niet zeker is, komt in Werk terecht en verhuist zodra het gebied bekend is.

De kopieën staan in dezelfde volgorde als je to-do's in The Machine: eerst de to-do's die je aandacht nodig hebben, dan de to-do's waarop je wacht en daarna de gesnoozede to-do's, elk met de datum waarop die terugkomt. Sleep een kopie naar een andere plek en die blijft daar staan totdat de volgorde in The Machine verandert.

Als je een to-do snoozet, blijft de kopie open en verhuist die naar de dag waarop de to-do terugkomt. Als je op anderen wacht, komt er een regel 'Wacht op anderen' in de notities van de kopie en verhuist die naar het moment waarop je weer moet navragen. De eigen deadline van de to-do blijft als regel 'Deadline' in de notities staan. In **Voor jou** komen alleen dingen te staan die je Machine heeft toegevoegd.

Een to-do die als afgerond lijkt, wordt afgevinkt in Google Tasks en gaat weer open als die terugkomt. Een nieuwe titel hier wordt ook naar de kopie overgenomen, tenzij je de titel sindsdien in Google Tasks hebt gewijzigd. In dat geval blijft jouw titel staan.

Wat er in de berichten van de to-do staat, blijft hier staan. Verplaats je een kopie naar een andere lijst, dan blijft de link behouden, zolang die link in de notities blijft staan.

- Als je hier een taak afrondt of op Niet nodig zet, wordt die taak in Google Tasks afgerond. Dat geldt ook voor je eigen taken als je die zelf sluit. Met **Ongedaan maken** open je de taak daar opnieuw. In Google Tasks wordt niets verwijderd.
- Als je een kopie in Google Tasks verwijdert, wordt de bijbehorende to-do hier gesloten als Niet nodig. Je kunt dit **Ongedaan maken**.
- Als je een taak in Google Tasks afrondt, wordt de bijbehorende to-do hier gesloten, net als bij je eigen taken.

Als er meerdere taakapps zijn gekoppeld, zoals Google Tasks en Todoist of twee Google Tasks-accounts, krijgt elke app elke to-do. Als je een to-do in één app afrondt, wordt die hier en in de kopieën in de andere apps gesloten.

Zet **Taken toevoegen en afronden** uit onder **Details** om dit te stoppen. Je taken worden nog steeds opgehaald. Zet je dit weer aan, dan worden alleen de to-do's die je vanaf dat moment kiest naar Google Tasks gestuurd.

## Koppel Google Tasks

Druk in **Koppelingen** op **+ Toevoegen**, kies Google Tasks, druk daarna op **Inloggen met Google** en geef toegang tot je taken. Google vraagt hier alleen om wanneer je Google Tasks toevoegt. Bij je eerste Google-login wordt deze toegang nooit gevraagd. Als je nee zegt, verandert er verder niets: Gmail en Calendar blijven gekoppeld zoals ze zijn. Als je The Machine zelf beheert, koppel die dan eerst aan je account.

## Verwijder de koppeling

Open Google Tasks onder **Koppelingen**, ga naar **Details** en druk op **Ontkoppelen**. Hiermee wordt alleen de toegang tot je taken ingetrokken. Gmail en Calendar blijven gekoppeld. De to-do's die al zijn opgehaald, blijven hier staan en je Google Tasks-lijsten blijven ongewijzigd.
