---
title: Microsoft To Do
area: connections
summary: Importeer je open taken uit Microsoft To Do naar The Machine en bekijk je to-do's daar ook. Rond je een taak in de ene app af, dan is die ook in de andere afgerond.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: a23d1220e4cd0fd7
---
## Je taken importeren

Koppel Microsoft To Do om de open taken uit je eigen lijsten te importeren. Je hoeft ze niet eerst te exporteren. De titels en deadlines worden meegenomen. Gedeelde lijsten worden niet geïmporteerd. Onlangs afgeronde taken blijven bewaard als context, maar worden geen to-do's.

Grote lijsten worden mogelijk in meerdere rondes geïmporteerd. **Activiteit** laat zien hoeveel to-do's zijn geïmporteerd zodra dat klaar is. Daarna worden nieuwe taken en taken met een deadline vandaag of die kort geleden is verstreken, geïmporteerd wanneer ze relevant zijn. Een gemarkeerde e-mail bevat een link terug naar Outlook. Staat er al een open to-do bij hetzelfde gesprek in je gekoppelde Outlook-postvak, dan wordt de taak eraan toegevoegd.

## Wat wordt gesynchroniseerd

- Als je een taak in Microsoft To Do afrondt, wordt de to-do hier afgesloten. Met **Ongedaan maken** zet je die weer open.
- Als je een taak in Microsoft To Do opnieuw opent, kan de to-do hier ook weer open gaan. Wijzigingen aan de titel of deadline van een open taak worden hier ook bijgewerkt.
- Als je een van je taken verwijdert in Microsoft To Do, wordt de koppeling verbroken en blijft de to-do hier staan.

## Je to-do's in Microsoft To Do

Je to-do's onder **Voor jou** verschijnen ook in Microsoft To Do, met hun deadline en een link terug naar de to-do. Persoonlijke to-do's staan in de lijst **Persoonlijk - The Machine** en werkgerelateerde in **Werk - The Machine**. Je kunt deze lijsten een andere naam geven. Een to-do waarvan de categorie nog niet zeker is, komt bij Werk te staan en wordt verplaatst zodra de categorie bekend is.

De berichten bij de to-do blijven hier staan. Een bestaande lijst met de naam **The Machine** wordt **Werk - The Machine**, samen met de taken erin.

Als een to-do niet meer onder **Voor jou** staat (omdat die op anderen wacht of omdat je die snoozet), wordt de kopie ervan in Microsoft To Do afgerond. De kopie wordt weer geopend zodra de to-do terug is. Als een van deze lijsten gedeeld is, worden er geen kopieën naartoe gestuurd. Als je een kopie verplaatst naar een andere eigen, niet-gedeelde lijst, blijft de koppeling bestaan. Verplaats je een taak naar een gedeelde lijst of deel je de lijst, dan past je Machine die taak niet meer aan.

- Als je hier **Gedaan** of **Niet nodig** kiest, wordt de taak in Microsoft To Do afgerond. Dat geldt ook voor je eigen taken als je die zelf afsluit. Met **Ongedaan maken** wordt de taak daar weer geopend. Je eigen taken worden nooit verwijderd in Microsoft To Do. Microsoft To Do kan een taak niet naar een andere lijst verplaatsen. Daarom wordt een kopie waarvan de categorie verandert opnieuw aangemaakt in de andere lijst en wordt de oude kopie verwijderd. Een kopie waaraan je notities, een herinnering of een bestand hebt toegevoegd, blijft staan waar die staat.
- Als je een kopie in Microsoft To Do verwijdert, wordt de bijbehorende to-do hier afgesloten als **Niet nodig**. Je kunt dit ongedaan maken met **Ongedaan maken**.
- Als je een taak in Microsoft To Do afrondt, wordt de bijbehorende to-do hier afgesloten, net als bij je eigen taken.

Als je meerdere taakapps hebt gekoppeld (Microsoft To Do en Todoist, of twee Microsoft To Do-accounts), wordt elke to-do naar elke app gestuurd. Als je een to-do in één app afrondt, wordt die hier afgesloten en ook in de andere apps.

Zet **Kan dingen doen** onder **Details** uit om dit te stoppen. Je taken blijven binnenkomen. Zet je dit weer aan, dan wordt alleen wat je vanaf dat moment kiest naar Microsoft To Do gestuurd.

## Koppelen

Ga naar **Koppelingen**, klik op **+ Toevoegen** en kies Microsoft To Do. Klik daarna op **Inloggen met Microsoft** en geef toegang. Je kunt een persoonlijk, werk- of schoolaccount gebruiken. Op een gehoste Machine vind je Microsoft To Do ook onder **Meer bronnen** op je installatiepagina. Als je The Machine zelf beheert, koppel het dan eerst aan je account.

## Verwijderen

Ga naar **Koppelingen**, open Microsoft To Do en kies **Details** en **Ontkoppelen**. Gebruik op een gehoste Machine **Verwijderen** op je installatiepagina. De to-do's die al zijn geïmporteerd, blijven hier staan en je Microsoft To Do-lijsten blijven ongewijzigd.
