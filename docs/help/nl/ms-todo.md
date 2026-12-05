---
title: Microsoft To Do
area: connections
summary: Haal je openstaande taken uit Microsoft To Do naar The Machine en bekijk je to-do's daar ook. Wat je in de ene app afrondt, is ook in de andere afgerond.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: db9c2aa2e6a13624
---
## Je taken overzetten

Koppel Microsoft To Do om de openstaande taken uit je eigen lijsten over te zetten. Je hoeft ze niet eerst te exporteren. De titels en deadlines worden ook overgezet. Gedeelde lijsten worden niet meegenomen. Elke taak wordt ingedeeld bij Werk of Privé, afhankelijk van waar die over gaat, net als een to-do die je toevoegt. Een taak die je in **Werk - The Machine** of **Privé - The Machine** zet, wordt aan die kant ingedeeld. Recent afgeronde taken blijven bewaard als context en worden geen to-do's.

Verplaats een taak tussen die twee lijsten en de bijbehorende to-do wordt ook verplaatst. Microsoft To Do wordt nooit gedeeld met een Werk-Fleet.

Bij grote lijsten kan het importeren een paar keer duren. **Activiteit** laat zien hoeveel to-do's zijn binnengekomen zodra de import klaar is. Daarna worden nieuwe taken en taken met een deadline vandaag of die onlangs zijn verlopen toegevoegd zodra dat relevant is. Een e-mail met een vlag verwijst terug naar Outlook. Staat er al een open to-do voor hetzelfde gesprek in je gekoppelde Outlook-postvak, dan wordt de taak daaraan toegevoegd.

## Wat gesynchroniseerd blijft

- Rond je iets af in Microsoft To Do, dan wordt de to-do hier afgerond. Met **Ongedaan maken** zet je die terug.
- Als je een taak in Microsoft To Do opnieuw opent, kan de to-do hier ook opnieuw worden geopend. Wijzigingen aan de titel of deadline van een open taak worden hier ook bijgewerkt.
- Verplaats je een taak naar een latere dag, dan wordt de bijbehorende to-do gesnoozed tot die dag. Verplaats je de taak naar vandaag of eerder, dan wordt een gesnoozede to-do weer actief. Een to-do met Later versturen behoudt het tijdstip.
- Verwijder je een van je eigen taken in Microsoft To Do, dan wordt de koppeling beëindigd en blijft de to-do hier staan.

## Je to-do's in Microsoft To Do

Je to-do's onder **Voor jou** verschijnen ook in Microsoft To Do, met hun deadline en een link naar de to-do: persoonlijke to-do's in een lijst met de naam **Privé - The Machine**, zakelijke to-do's in **Werk - The Machine**. Je kunt deze lijsten een andere naam geven. Een to-do waarvan nog niet duidelijk is bij welk gebied die hoort, komt in Werk terecht en wordt verplaatst zodra het gebied bekend is.

De berichten bij de to-do blijven hier staan. Een lijst met de naam **The Machine** die je al had, wordt **Werk - The Machine**, inclusief de taken erin.

Als je een to-do snoozet, blijft de kopie open en wordt die verplaatst naar de dag waarop de to-do terugkomt. Als de to-do op anderen wacht, krijgt de kopie de categorie **Waiting** en wordt die verplaatst naar het moment waarop je moet opvolgen. De deadline van de to-do zelf blijft als regel ‘Deadline’ in de notities van de taak staan, tenzij de notities opmaak bevatten. Die worden nooit gewijzigd. In **Voor jou** komt alleen wat je Machine heeft toegevoegd.

Als een van deze lijsten gedeeld is, worden er geen kopieën aan toegevoegd. Verplaats je een kopie naar een andere eigen, niet-gedeelde lijst, dan blijft de koppeling bestaan. Verplaats je een taak naar een gedeelde lijst of deel je de lijst, dan stopt je Machine met het aanpassen ervan.

- Als je hier een taak afrondt of op Niet nodig zet, wordt die taak in Microsoft To Do ook afgerond. Dat geldt ook voor je eigen taken als je die zelf afrondt. Met **Ongedaan maken** open je de taak daar opnieuw. Je eigen taken worden nooit verwijderd in Microsoft To Do. Microsoft To Do kan een taak niet naar een andere lijst verplaatsen. Daarom wordt er een nieuwe kopie gemaakt in de andere lijst en wordt de oude kopie verwijderd als de taak van gebied verandert. Een kopie waaraan je notities, een herinnering of een bestand hebt toegevoegd, blijft staan waar die is.
- Als je een kopie in Microsoft To Do verwijdert, wordt de bijbehorende to-do hier op Niet nodig gezet. Je kunt dit ongedaan maken met **Ongedaan maken**.
- Als je iets afrondt in Microsoft To Do, wordt de bijbehorende to-do hier afgerond, net als bij je eigen taken.

Als je meerdere taakapps hebt gekoppeld, zoals Microsoft To Do en Todoist of twee Microsoft To Do-accounts, krijgt elke app elke to-do. Rond je iets af in één app, dan wordt de to-do hier afgerond en worden ook de kopieën in de andere apps afgerond.

Wil je dit stoppen, schakel dan **Taken toevoegen en afronden** uit onder **Details**. Je taken blijven wel binnenkomen. Schakel je de optie weer in, dan wordt vanaf dat moment alleen wat je zelf kiest naar Microsoft To Do gestuurd.

## Koppelen

Ga naar **Koppelingen**, druk op **+ Toevoegen**, kies Microsoft To Do en selecteer **Inloggen met Microsoft**. Geef daarna toegang. Je kunt een persoonlijk, werk- of schoolaccount gebruiken. Je hoeft niet te kiezen tussen Werk en Privé: op de kaart staat **Werk en privé**. Op een gehoste Machine kun je Microsoft To Do ook vinden onder **Meer bronnen** op je installatiepagina. Als je The Machine zelf beheert, koppel hem dan eerst aan je account.

## Verwijderen

Ga naar **Koppelingen**, open Microsoft To Do en kies **Details** en **Ontkoppelen**. Op een gehoste Machine kies je **Verwijderen** op je installatiepagina. De to-do's die al zijn overgezet, blijven hier staan en je lijsten in Microsoft To Do blijven ongewijzigd.
