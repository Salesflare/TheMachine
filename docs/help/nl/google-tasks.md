---
title: Google Tasks
area: connections
summary: Haal je openstaande taken uit Google Tasks naar The Machine en bekijk daar ook je to-do's. Wat je in de ene app afrondt, is ook in de andere afgerond.
covers: connector:google_tasks
code: connectors/google_tasks.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 67d671646ed82eba
---
## Verplaats je taken

Koppel Google Tasks om de openstaande taken uit je lijsten toe te voegen. De titels en deadlines worden ook overgenomen. Elke taak komt in Werk of Privé terecht, afhankelijk van waar die over gaat, net als een to-do die je zelf toevoegt. Een taak die je in **Work - The Machine** of **Personal - The Machine** zet, komt in die categorie terecht en de kaart ervan toont **Werk en privé**. Onlangs afgeronde taken worden bewaard als context en worden geen to-do's.

Verplaats een taak tussen die twee lijsten en de bijbehorende to-do verhuist mee. Google Tasks wordt nooit gedeeld met een Werk-Fleet.

Bij grote lijsten kan het importeren een paar rondes duren. **Activiteit** toont hoeveel to-do's zijn toegevoegd zodra het importeren klaar is. Daarna worden nieuwe taken en taken met een deadline vandaag of die onlangs zijn verlopen toegevoegd wanneer dat relevant is. Een taak die je vanuit een Gmail-bericht hebt gemaakt, bevat een link naar dat bericht. Staat er in die conversatie al een open to-do van hetzelfde Gmail-adres, dan wordt de taak daaraan toegevoegd.

## Wat er gesynchroniseerd blijft

- Als je een taak in Google Tasks als **Gedaan** markeert, wordt de to-do hier afgerond. Met **Ongedaan maken** zet je die terug.
- Als je een taak in Google Tasks opnieuw opent, kan de to-do hier ook opnieuw worden geopend. Wijzigingen aan de titel of deadline van een open taak worden hier ook overgenomen.
- Verplaats je een taak naar een latere dag, dan wordt de to-do gesnoozed tot die dag. Verplaats je de taak naar vandaag of eerder, dan wordt een gesnoozede to-do weer geopend. Een to-do met **Later versturen** behoudt het tijdstip.
- Als je een van je taken in Google Tasks verwijdert, wordt de koppeling beëindigd en blijft de to-do hier staan.

## Je to-do's in Google Tasks

Je open to-do's verschijnen ook in Google Tasks, inclusief gesnoozede to-do's en to-do's die op anderen wachten. Ze krijgen hun deadline en een link naar de to-do in The Machine in de notities van de taak: to-do's voor Privé komen in een lijst met de naam **Personal - The Machine**, en to-do's voor Werk in **Work - The Machine**. Je kunt deze lijsten een andere naam geven. Een to-do waarvan de categorie nog niet zeker is, komt in Werk terecht en verhuist zodra de categorie bekend is.

Kopieën staan in dezelfde volgorde als je to-do's in The Machine: eerst de to-do's die je aandacht nodig hebben, dan de to-do's die op anderen wachten en daarna de gesnoozede to-do's, elk met de datum waarop die terugkomt. Sleep een kopie naar een andere plek en die blijft daar staan totdat de volgorde in The Machine verandert.

Als je een to-do snoozet, blijft de kopie open en verhuist die naar de dag waarop de to-do terugkomt. Als de to-do op anderen wacht, verhuist de kopie naar het moment waarop je weer moet opvolgen. De oorspronkelijke deadline blijft staan op de to-do in The Machine. In de notities van een kopie staat één regel **Open in The Machine**, naast alles wat je zelf hebt toegevoegd.

Google Tasks bewaart alleen de dag. Verplaats je zelf een kopie naar een latere dag, dan verhuist de to-do mee, samen met de andere kopieën. Een datum die The Machine heeft ingesteld, geldt nooit als een nieuwe snooze.

Een kopie die wordt vastgehouden voor een geplande melding blijft open en krijgt die datum totdat de to-do wordt afgerond of de periode afloopt. Anders wordt een to-do die afgerond lijkt afgevinkt in Google Tasks en weer geopend als die terugkomt. Een nieuwe titel die je hier instelt, wordt ook naar de kopie overgenomen, tenzij je de titel intussen in Google Tasks hebt gewijzigd. Dan blijft de titel uit Google Tasks staan.

De berichten bij de to-do blijven hier staan. Verplaats je een kopie naar een andere lijst, dan blijft de link behouden zolang die link in de notities staat.

- Als je een taak hier als **Gedaan** markeert of **Niet nodig** kiest, wordt die afgerond in Google Tasks. Dat geldt ook voor je eigen taken als je die zelf afrondt. Met **Ongedaan maken** open je de taak daar opnieuw. Er wordt niets verwijderd in Google Tasks.
- Als je een kopie in Google Tasks verwijdert, wordt de bijbehorende to-do hier afgesloten als **Niet nodig**, met **Ongedaan maken**.
- Als je een taak in Google Tasks als **Gedaan** markeert, wordt de bijbehorende to-do hier afgesloten, net als bij je eigen taken.

Als je meerdere taak-apps hebt gekoppeld, zoals Google Tasks en Todoist of twee Google Tasks-accounts, krijgt elke app al je to-do's. Als je een taak in één app afrondt, wordt de to-do hier afgesloten en worden de kopieën in de andere apps ook afgesloten.

Zet **Taken toevoegen en afronden** onder **Details** uit om dit te stoppen. Je taken worden nog steeds toegevoegd. Zet je de optie weer aan, dan worden alleen to-do's die je vanaf dat moment kiest naar Google Tasks gestuurd.

## Koppel Google Tasks

Druk in **Koppelingen** op **+ Toevoegen**, kies Google Tasks, druk daarna op **Inloggen met Google** en geef toegang tot je taken. Google vraagt hier zelf om, alleen wanneer je Google Tasks toevoegt. Bij je eerste Google-login wordt deze toegang nooit gevraagd. Als je geen toegang geeft, verandert er verder niets: Gmail en Agenda blijven gekoppeld. Als je The Machine zelf beheert, koppel die dan eerst aan je account.

## Verwijder de koppeling

Open in **Koppelingen** Google Tasks, ga naar **Details** en druk op **Ontkoppelen**. Alleen de toegang tot je taken wordt verwijderd: Gmail en Agenda blijven gekoppeld. De to-do's die al zijn toegevoegd, blijven hier staan en je lijsten in Google Tasks blijven zoals ze zijn.
