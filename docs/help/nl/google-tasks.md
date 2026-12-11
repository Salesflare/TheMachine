---
title: Google Tasks
area: connections
summary: Zet je open taken uit Google Tasks in The Machine en bekijk je to-do's daar ook. Wat je aan de ene kant afrondt, is aan beide kanten afgerond.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: a959c08df30d0958
---
## Verplaats je taken

Koppel Google Tasks om de open taken uit je lijsten over te zetten. De titels en deadlines worden meegenomen. Elke taak komt in Werk of Privé, afhankelijk van waar die over gaat, net als een to-do die je zelf toevoegt. Een taak die je in **Werk - The Machine** of **Privé - The Machine** zet, komt aan die kant terecht. Op de kaart staat **Werk en privé**. Onlangs afgeronde taken blijven bewaard als context en worden geen to-do's.

Verplaats je een taak tussen die twee lijsten, dan verhuist de to-do mee. Google Tasks wordt nooit gedeeld met een Werk-Fleet.

Grote lijsten worden mogelijk in meerdere rondes overgezet. Als het importeren klaar is, zie je in **Activiteit** hoeveel to-do's zijn binnengekomen. Daarna komen nieuwe taken en taken met een deadline vandaag of die onlangs zijn verlopen binnen wanneer dat relevant is. Een taak die je vanuit een Gmail-bericht hebt gemaakt, linkt terug naar dat bericht. Staat er in die conversatie al een open to-do van hetzelfde Gmail-adres, dan wordt de taak daaraan toegevoegd.

## Wat gesynchroniseerd blijft

- Rond je iets af in Google Tasks, dan wordt de to-do hier gesloten. Met **Ongedaan maken** zet je die terug.
- Als je een taak in Google Tasks opnieuw opent, kan de to-do hier ook opnieuw worden geopend. Wijzigingen aan de titel of deadline van een open taak worden hier ook bijgewerkt.
- Verplaats je een taak naar een latere dag, dan wordt de to-do gesnoozed tot die dag. Verplaats je de taak naar vandaag of eerder, dan wordt een gesnoozede to-do weer actief. Een to-do met Later versturen behoudt de ingestelde tijd.
- Verwijder je een van je taken in Google Tasks, dan wordt de koppeling beëindigd en blijft de to-do hier staan.

## Je to-do's in Google Tasks

Je open to-do's verschijnen ook in Google Tasks, inclusief gesnoozede to-do's en to-do's die wachten, met hun deadline en een link naar de to-do in The Machine in de notities van de taak. To-do's voor Privé komen in een lijst met de naam **Privé - The Machine** en to-do's voor Werk in **Werk - The Machine**. Je kunt deze lijsten een andere naam geven. Een to-do waarvan het gebied nog niet zeker is, komt in Werk terecht en wordt verplaatst zodra het gebied bekend is.

De kopieën hebben dezelfde volgorde als je to-do's in The Machine: eerst de to-do's waar jij iets mee moet, dan de to-do's die wachten en daarna de gesnoozede to-do's, elk met de datum waarop ze terugkomen. Sleep je een kopie ergens anders naartoe, dan blijft die daar staan totdat de volgorde in The Machine verandert.

Als je een to-do snoozet, blijft de kopie open en wordt die verplaatst naar de dag waarop de to-do terugkomt. Als de to-do op anderen wacht, wordt de kopie verplaatst naar het moment waarop het tijd is om weer contact op te nemen. De oorspronkelijke deadline blijft op de to-do in The Machine staan. In de notities van een kopie staat één regel **Openen in The Machine**, naast alles wat je zelf hebt toegevoegd.

Een kopie die wordt vastgehouden voor een geplande melding, blijft open en krijgt die datum totdat de to-do wordt gesloten of de wachttijd eindigt. In andere gevallen wordt een to-do die afgerond lijkt, afgevinkt in Google Tasks en weer geopend als die terugkomt. Een nieuwe titel hier wordt ook naar de kopie overgenomen, tenzij je de titel intussen in Google Tasks hebt gewijzigd. Dan blijft jouw titel staan.

De berichten van de to-do blijven hier staan. Verplaats je een kopie naar een andere lijst, dan blijft de koppeling behouden zolang de notities de link bevatten.

- Rond je een to-do hier af of markeer je die als Niet nodig, dan wordt de taak in Google Tasks afgerond, ook als het een van je eigen taken is die je zelf sluit. Met **Ongedaan maken** open je die daar weer. Er wordt niets verwijderd in Google Tasks.
- Verwijder je een kopie in Google Tasks, dan wordt de to-do hier gesloten als Niet nodig. Je kunt dit ongedaan maken met **Ongedaan maken**.
- Rond je een taak af in Google Tasks, dan wordt de bijbehorende to-do hier gesloten, net als bij je eigen taken.

Als je meerdere taakapps hebt gekoppeld, zoals Google Tasks en Todoist of twee Google Tasks-accounts, krijgt elke app elke to-do. Rond je iets af in één app, dan wordt de to-do hier gesloten en ook de kopieën ervan in de andere apps.

Zet **Taken toevoegen en afronden** uit onder **Details** om dit te stoppen. Je taken blijven wel binnenkomen. Zet je de instelling weer aan, dan worden alleen de to-do's die je vanaf dat moment kiest naar Google Tasks gestuurd.

## Koppel de app

Druk in **Koppelingen** op **+ Toevoegen**, kies Google Tasks en klik daarna op **Inloggen met Google**. Geef vervolgens toegang tot je taken. Google vraagt hier alleen om wanneer je Google Tasks toevoegt. Bij je eerste login bij Google wordt deze toegang nooit gevraagd. Als je geen toegang geeft, verandert er verder niets: Gmail en Calendar blijven gekoppeld zoals ze zijn. Als je The Machine zelf beheert, koppel het dan eerst aan je account.

## Verwijder de koppeling

Open Google Tasks in **Koppelingen** en kies daarna **Details** en **Ontkoppelen**. Alleen de toegang tot je taken wordt verwijderd. Gmail en Calendar blijven gekoppeld. De to-do's die al zijn overgezet, blijven hier staan en je lijsten in Google Tasks blijven zoals ze zijn.
