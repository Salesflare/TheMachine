---
title: Google Tasks
area: connections
summary: Zet je openstaande Google Tasks in The Machine en bekijk je to-do's daar ook. Wat je aan de ene kant afrondt, is aan beide kanten afgerond.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: b02c4e22d47cc0d1
---
## Verplaats je taken

Koppel Google Tasks om de openstaande taken uit je lijsten te importeren. De titels en deadlines worden ook overgenomen. Elke taak komt in Werk of Persoonlijk terecht, afhankelijk van waar die over gaat, net als een to-do die je zelf toevoegt. Een taak die je in **Werk - The Machine** of **Persoonlijk - The Machine** zet, komt aan die kant terecht en de kaart ervan toont **Werk en privé**. Onlangs afgeronde taken blijven bewaard voor de context en worden geen to-do's.

Verplaats een taak tussen die twee lijsten en de bijbehorende to-do wordt ook verplaatst. Google Tasks wordt nooit gedeeld met een Werk-Fleet.

Grote lijsten worden mogelijk in meerdere rondes geïmporteerd. **Activiteit** laat zien hoeveel to-do's zijn geïmporteerd zodra dat klaar is. Daarna worden nieuwe taken en taken met een deadline vandaag of die onlangs is verstreken geïmporteerd zodra ze relevant zijn. Een taak die je vanuit een Gmail-bericht hebt gemaakt, linkt terug naar dat bericht. Staat er voor dat gesprek al een open to-do van hetzelfde Gmail-adres, dan wordt de taak daaraan gekoppeld.

## Wat gesynchroniseerd blijft

- Als je een taak in Google Tasks afrondt, wordt de to-do hier gesloten. Met **Ongedaan maken** zet je die weer open.
- Als je een taak in Google Tasks heropent, kan de to-do hier ook weer open gaan. Wijzigingen aan de titel of deadline van een open taak worden hier ook overgenomen.
- Als je een van je taken in Google Tasks verwijdert, wordt de koppeling beëindigd en blijft de to-do hier staan.

## Je to-do's in Google Tasks

Je to-do's in **Voor jou** verschijnen ook in Google Tasks, met hun deadline en een link naar de to-do in de notities van de taak. Persoonlijke to-do's komen in een lijst met de naam **Persoonlijk - The Machine**, en werkto-do's in **Werk - The Machine**. Je kunt deze lijsten hernoemen. Een to-do waarvan het gebied nog niet zeker is, komt in Werk terecht en wordt verplaatst zodra het gebied bekend is.

De berichten van de to-do blijven hier staan. Als je een kopie naar een andere lijst verplaatst, blijft de link behouden zolang die link in de notities staat.

- Als je hier een to-do markeert als Gedaan of **Niet nodig**, wordt de taak in Google Tasks afgerond. Dit geldt ook voor je eigen taken als je die zelf sluit. Met **Ongedaan maken** zet je de taak daar weer open. In Google Tasks wordt niets verwijderd.
- Als je een kopie in Google Tasks verwijdert, wordt de bijbehorende to-do hier gesloten als **Niet nodig**. Je kunt dit ongedaan maken met **Ongedaan maken**.
- Als je een taak in Google Tasks afrondt, wordt de bijbehorende to-do hier gesloten, net als bij je eigen taken.

Als je meerdere taakapps hebt gekoppeld, zoals Google Tasks en Todoist of twee Google Tasks-accounts, ontvangt elke app alle to-do's. Als je een to-do in één app afrondt, wordt die hier gesloten en ook in de andere apps.

Zet **Taken toevoegen en afronden** onder **Details** uit om dit te stoppen. Je taken worden nog steeds geïmporteerd. Zet je dit weer aan, dan worden alleen to-do's die je vanaf dat moment kiest naar Google Tasks gestuurd.

## Koppelen

Druk in **Koppelingen** op **+ Toevoegen**, kies Google Tasks en **Inloggen met Google**. Geef daarna toegang tot je taken. Google vraagt hier zelf om, alleen wanneer je Google Tasks toevoegt. Bij je eerste Google-login wordt hier nooit om gevraagd. Als je weigert, verandert er verder niets: Gmail en Calendar blijven gekoppeld zoals ze zijn. Als je The Machine zelf beheert, koppel hem dan eerst aan je account.

## Verwijderen

Open Google Tasks onder **Koppelingen**, ga naar **Details** en kies **Ontkoppelen**. Alleen de toegang tot je taken wordt ingetrokken. Gmail en Calendar blijven gekoppeld. De to-do's die al zijn geïmporteerd, blijven hier staan en je Google Tasks-lijsten blijven ongewijzigd.
