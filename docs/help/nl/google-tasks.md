---
title: Google Tasks
area: connections
summary: Haal je openstaande Google Tasks-taken naar The Machine en bekijk je to-do's daar ook. Als je een taak aan de ene kant afrondt, is die aan beide kanten afgerond.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: ea478cbb708525ce
---
## Je taken overzetten

Koppel Google Tasks om de openstaande taken uit je lijsten over te zetten. De titels en deadlines gaan mee. Onlangs voltooide taken blijven bewaard als context en worden geen to-do's.

Bij grote lijsten kan het meerdere rondes duren. **Activiteit** laat zien hoeveel to-do's er zijn overgezet zodra het importeren klaar is. Daarna worden nieuwe taken en taken met een deadline vandaag of een deadline die onlangs is verstreken toegevoegd zodra ze relevant zijn. Een taak die je vanuit een Gmail-bericht hebt gemaakt, bevat een link naar dat bericht. Staat er voor dat gesprek al een openstaande to-do van hetzelfde Gmail-adres, dan wordt de taak aan die to-do toegevoegd.

## Wat gesynchroniseerd blijft

- Als je een taak in Google Tasks als Gedaan markeert, wordt de to-do hier gesloten. Met **Ongedaan maken** zet je die weer open.
- Als je een taak in Google Tasks opnieuw opent, kan de to-do hier ook weer open gaan. Wijzigingen in de titel of deadline van een openstaande taak worden hier ook bijgewerkt.
- Als je een van je taken in Google Tasks verwijdert, wordt de koppeling beëindigd en blijft de to-do hier staan.

## Je to-do's in Google Tasks

Je to-do's in **Voor jou** verschijnen ook in Google Tasks, met hun deadline en een link naar de to-do in de notities van de taak: persoonlijke to-do's in een lijst met de naam **Persoonlijk - The Machine**, en werkgerelateerde to-do's in **Werk - The Machine**. Je kunt deze lijsten een andere naam geven. Een to-do waarvan het gebied nog niet zeker is, komt in Werk terecht en wordt verplaatst zodra bekend is bij welk gebied die hoort.

De berichten bij de to-do blijven hier. Als je een kopie naar een andere lijst verplaatst, blijft de koppeling bestaan zolang de notities die link bevatten.

- Als je een to-do hier als Gedaan of Niet nodig markeert, wordt de taak in Google Tasks voltooid. Dat geldt ook voor je eigen taken als je die zelf sluit. Met **Ongedaan maken** open je de taak daar weer. Er wordt niets verwijderd in Google Tasks.
- Als je een kopie in Google Tasks verwijdert, wordt de bijbehorende to-do hier gesloten als Niet nodig. Je kunt dit ongedaan maken met **Ongedaan maken**.
- Als je een taak in Google Tasks als Gedaan markeert, wordt de bijbehorende to-do hier gesloten, net als bij je eigen taken.

Als je meerdere taakapps hebt gekoppeld (Google Tasks en Todoist, of twee Google Tasks-accounts), krijgt elke app alle to-do's. Als je een to-do in één app afrondt, wordt die hier en in de andere apps gesloten.

Zet **Kan dingen doen** onder **Details** uit om dit te stoppen. Je taken blijven binnenkomen. Zet je dit weer aan, dan gaan alleen de to-do's die je vanaf dat moment kiest naar Google Tasks.

## Koppelen

Ga naar **Koppelingen**, druk op **+ Toevoegen** en kies Google Tasks. Kies daarna **Inloggen met Google** en geef toegang tot je taken. Google vraagt hier zelf om, alleen wanneer je Google Tasks toevoegt. Bij je eerste Google-login wordt deze toegang nooit inbegrepen. Als je geen toegang geeft, verandert er verder niets: Gmail en Calendar blijven gekoppeld zoals ze zijn. Als je The Machine zelf gebruikt, koppel hem dan eerst aan je account.

## Verwijderen

Ga naar **Koppelingen**, open Google Tasks en kies **Details** en **Ontkoppelen**. Alleen de toegang tot je taken wordt ingetrokken. Gmail en Calendar blijven gekoppeld. De to-do's die al zijn overgezet, blijven hier staan en je Google Tasks-lijsten blijven ongewijzigd.
