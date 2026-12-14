---
title: Google Tasks
area: connections
summary: Importeer je openstaande Google Tasks naar The Machine en bekijk je to-do's daar ook. Wat je aan de ene kant afrondt, is aan beide kanten afgerond.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 2a81cd677571f29e
---
## Verplaats je taken

Koppel Google Tasks om de openstaande taken uit je lijsten te importeren. De titels en deadlines worden meegenomen. Elke taak komt bij Werk of Persoonlijk terecht, afhankelijk van waar die over gaat, net als een to-do die je zelf toevoegt. Een taak die je in **Werk - The Machine** of **Persoonlijk - The Machine** zet, komt aan die kant terecht en op de kaart staat **Werk en privé**. Recent afgeronde taken worden bewaard als context en worden geen to-do's.

Verplaats een taak tussen die twee lijsten en de bijbehorende to-do verhuist mee. Google Tasks wordt nooit gedeeld met een Werk-Fleet.

Grote lijsten worden mogelijk in meerdere rondes geïmporteerd. **Activiteit** toont hoeveel to-do's zijn geïmporteerd zodra dat klaar is. Daarna worden nieuwe taken en taken met een deadline vandaag of die onlangs zijn verlopen geïmporteerd wanneer dat relevant is. Een taak die je vanuit een Gmail-bericht maakt, linkt terug naar dat bericht. Staat er in dat gesprek al een open to-do van hetzelfde Gmail-adres, dan wordt de taak daaraan toegevoegd.

## Wat gesynchroniseerd blijft

- Rond je een taak af in Google Tasks, dan wordt de to-do hier gesloten. Met **Ongedaan maken** haal je die weer terug.
- Als je een taak in Google Tasks opnieuw opent, kan de to-do hier ook opnieuw worden geopend. Wijzigingen aan de titel of deadline van een open taak worden hier ook overgenomen.
- Verplaats je een taak naar een latere dag, dan wordt de to-do gesnoozed tot die dag. Verplaats je de taak naar vandaag of eerder, dan komt een gesnoozede to-do weer terug. Een to-do met **Later versturen** behoudt het tijdstip.
- Verwijder je een van je taken in Google Tasks, dan wordt de koppeling beëindigd en blijft de to-do hier staan.

## Je to-do's in Google Tasks

Je open to-do's verschijnen ook in Google Tasks, inclusief gesnoozede en wachtende to-do's, met hun deadline en een link naar de to-do in de notities van de taak: persoonlijke to-do's in een lijst met de naam **Persoonlijk - The Machine**, zakelijke in **Werk - The Machine**. Je kunt deze lijsten een andere naam geven. Een to-do waarvan het gebied nog niet zeker is, komt bij Werk terecht en wordt verplaatst zodra het gebied bekend is.

De kopieën staan in dezelfde volgorde als je to-do's in The Machine: eerst de to-do's die je aandacht nodig hebben, daarna de wachtende en vervolgens de gesnoozede to-do's, elk met de datum waarop ze terugkomen. Sleep je een kopie ergens anders naartoe, dan blijft die daar staan tot de volgorde in The Machine verandert.

Als je een to-do snoozet, blijft de kopie open en wordt die verplaatst naar de dag waarop de to-do terugkomt. Als de to-do op anderen wacht, wordt de kopie verplaatst naar het moment waarop je weer moet opvolgen. De oorspronkelijke deadline blijft op de to-do in The Machine staan. In de notities van een kopie staat één regel **Openen in The Machine**, naast alles wat je zelf hebt toegevoegd.

Google Tasks bewaart alleen de dag. Verplaats je zelf een kopie naar een latere dag, dan wordt de to-do verplaatst, samen met de andere kopieën. Een datum die The Machine instelt, telt nooit als een nieuwe snooze.

Een kopie waarvoor een melding is ingepland, blijft open en krijgt die datum totdat de to-do wordt gesloten of de wachttijd eindigt. Anders wordt een to-do die als afgerond wordt weergegeven, afgevinkt in Google Tasks en weer geopend als die terugkomt. Een nieuwe titel hier wordt ook overgenomen door de kopie, tenzij je de titel sindsdien in Google Tasks hebt gewijzigd. In dat geval blijft jouw titel staan.

De berichten bij de to-do blijven hier. Verplaats je een kopie naar een andere lijst, dan blijft de link behouden zolang die link in de notities staat.

- Als je hier **Gedaan** of **Niet nodig** kiest, wordt de taak in Google Tasks afgerond, ook als je je eigen taken zelf sluit. Met **Ongedaan maken** open je de taak daar opnieuw. Er wordt niets verwijderd in Google Tasks.
- Verwijder je een kopie in Google Tasks, dan wordt de bijbehorende to-do hier gesloten als **Niet nodig**, met **Ongedaan maken**.
- Rond je een taak af in Google Tasks, dan wordt de bijbehorende to-do hier gesloten, net als bij je eigen taken.

Als er meerdere taakapps zijn gekoppeld (Google Tasks en Todoist, of twee Google Tasks-accounts), krijgt elke app alle to-do's. Rond je een taak af in één app, dan wordt de to-do hier gesloten en ook de kopieën in de andere apps.

Schakel **Taken toevoegen en afronden** uit via **Details** om dit te stoppen. Je taken blijven wel binnenkomen. Schakel je dit weer in, dan worden alleen de to-do's die je vanaf dat moment kiest naar Google Tasks gestuurd.

## Koppelen

Klik in **Koppelingen** op **+ Toevoegen**, kies Google Tasks en klik vervolgens op **Inloggen met Google**. Geef daarna toegang tot je taken. Google vraagt hier zelf om, alleen wanneer je Google Tasks toevoegt. Bij je eerste login bij Google wordt deze toestemming niet meegenomen. Als je geen toestemming geeft, verandert er verder niets: Gmail en Calendar blijven gekoppeld zoals ze zijn. Als je The Machine zelf draait, koppel hem dan eerst aan je account.

## Verwijderen

Open Google Tasks in **Koppelingen** en kies **Details** en vervolgens **Ontkoppelen**. Hiermee wordt alleen de toegang tot je taken ingetrokken. Gmail en Calendar blijven gekoppeld. De to-do's die al zijn geïmporteerd, blijven hier staan en je Google Tasks-lijsten blijven ongewijzigd.
