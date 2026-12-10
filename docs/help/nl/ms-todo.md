---
title: Microsoft To Do
area: connections
summary: Haal je openstaande taken uit Microsoft To Do naar The Machine en bekijk je to-do's daar ook. Wat je aan de ene kant afrondt, is aan beide kanten afgerond.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 9b0bfc5f6eb183b2
---
## Verplaats je taken

Koppel Microsoft To Do om de openstaande taken uit je eigen lijsten over te zetten. Je hoeft ze niet eerst te exporteren. De titels en deadlines worden ook overgezet. Gedeelde lijsten worden niet overgezet. Elke taak wordt op basis van het onderwerp aan Werk of Privé toegewezen, net als een to-do die je zelf toevoegt. Een taak die je in **Werk - The Machine** of **Privé - The Machine** zet, wordt aan die kant toegevoegd. Recent afgeronde taken blijven bewaard als context, maar worden geen to-do's.

Verplaats je een taak tussen die twee lijsten, dan verhuist de to-do mee. Microsoft To Do wordt nooit gedeeld met een Werk-Fleet.

Bij grote lijsten kan het importeren een paar rondes duren. **Activiteit** toont hoeveel to-do's zijn overgezet zodra het importeren klaar is. Daarna worden nieuwe taken en taken met een deadline vandaag of die onlangs zijn verlopen overgezet wanneer dat relevant is. Een e-mail met een vlag bevat een link naar Outlook. Staat er al een open to-do bij hetzelfde gesprek in je gekoppelde Outlook-postvak, dan wordt de taak daaraan toegevoegd.

## Wat gesynchroniseerd blijft

- Rond je een taak af in Microsoft To Do, dan wordt de to-do hier afgerond. Met **Ongedaan maken** zet je die terug.
- Als je een taak in Microsoft To Do opnieuw opent, kan de to-do hier ook opnieuw worden geopend. Wijzigingen aan de titel of deadline van een openstaande taak worden hier ook doorgevoerd.
- Verplaats je een taak naar een latere dag, dan wordt de to-do gesnoozed tot die dag. Verplaats je de taak naar vandaag of eerder, dan wordt een gesnoozede to-do weer geopend. Een to-do met **Later versturen** behoudt het tijdstip.
- Verwijder je een van je taken in Microsoft To Do, dan wordt de koppeling beëindigd en blijft de to-do hier staan.

## Je to-do's in Microsoft To Do

Je openstaande to-do's verschijnen ook in Microsoft To Do, inclusief gesnoozede to-do's en to-do's die op anderen wachten. Ze bevatten hun deadline en een link naar de to-do: to-do's voor privézaken staan in een lijst met de naam **Privé - The Machine**, en to-do's voor werk in **Werk - The Machine**. Je kunt deze lijsten hernoemen. Een to-do waarvan het werk- of privégebied nog niet zeker is, komt in Werk terecht en wordt verplaatst zodra het gebied bekend is.

De berichten bij de to-do blijven hier staan. Een lijst met de naam **The Machine** van vóór de koppeling wordt **Werk - The Machine**, inclusief de taken erin.

Microsoft To Do kan de volgorde van andere apps niet overnemen. Daarom worden kopieën waarvoor je iets moet doen als belangrijk gemarkeerd, en kopieën waarop je wacht of die zijn gesnoozed niet. Sorteer een lijst op belangrijkheid om ze bovenaan te zien. Pas je de volgorde zelf aan, dan blijft die zo totdat de to-do wordt verplaatst.

Wanneer je een to-do snoozet, blijft de kopie open en wordt die verplaatst naar de dag waarop hij terugkomt. Wanneer de to-do op anderen wacht, krijgt de kopie de categorie **Wacht op** en wordt die verplaatst naar het moment waarop je weer moet opvolgen. De oorspronkelijke deadline blijft staan bij de to-do in The Machine. Je eigen notities blijven zoals je ze hebt geschreven.

Een to-do die afgerond lijkt, wordt afgevinkt in Microsoft To Do en weer geopend als die terugkomt. Een nieuwe titel die je hier opgeeft, wordt ook naar de kopie overgenomen, tenzij je de titel intussen in Microsoft To Do hebt gewijzigd. Dan blijft jouw titel daar staan.

Als een van deze lijsten gedeeld is, worden er geen kopieën aan toegevoegd. Verplaats je een kopie naar een andere eigen, niet-gedeelde lijst, dan blijft de koppeling behouden. Verplaats je een taak naar een gedeelde lijst of deel je de lijst, dan wijzigt je Machine de taak niet meer.

- Rond je een taak hier af of markeer je die als Niet nodig, dan wordt de taak in Microsoft To Do afgerond. Dit geldt ook voor je eigen taken als je die zelf afsluit. Met **Ongedaan maken** open je de taak daar opnieuw. Je eigen taken worden nooit verwijderd in Microsoft To Do. Microsoft To Do kan een taak niet tussen lijsten verplaatsen. Daarom wordt een kopie die van gebied verandert opnieuw aangemaakt in de andere lijst en wordt de oude kopie verwijderd. Een kopie waaraan je notities, een herinnering of een bestand hebt toegevoegd, blijft staan waar die is.
- Verwijder je een kopie in Microsoft To Do, dan wordt de bijbehorende to-do hier als Niet nodig afgesloten. Je kunt dit ongedaan maken met **Ongedaan maken**.
- Rond je een taak af in Microsoft To Do, dan wordt de bijbehorende to-do hier afgesloten, net als bij je eigen taken.

Als je meerdere taakapps hebt gekoppeld, zoals Microsoft To Do en Todoist of twee Microsoft To Do-accounts, krijgt elke app alle to-do's. Rond je een to-do af in één app, dan wordt die hier afgesloten en ook in de andere apps.

Wil je dit stoppen, schakel dan **Taken toevoegen en afronden** uit onder **Details**. Je taken blijven wel binnenkomen. Schakel je dit weer in, dan wordt alleen wat je vanaf dat moment kiest naar Microsoft To Do overgezet.

## Koppel Microsoft To Do

Ga naar **Koppelingen**, tik op **+ Toevoegen**, kies Microsoft To Do, tik op **Inloggen met Microsoft** en geef toegang. Je kunt een persoonlijk, werk- of schoolaccount gebruiken. Je hoeft niet te kiezen tussen Werk en Privé: op de kaart staat **Werk en privé**. Op een gehoste Machine vind je Microsoft To Do ook onder **Meer bronnen** op de installatiepagina. Gebruik je The Machine zelf, koppel het dan eerst aan je account.

## Verwijder de koppeling

Ga naar **Koppelingen**, open Microsoft To Do en tik op **Details** en **Ontkoppelen**. Op een gehoste Machine tik je op **Verwijderen** op de installatiepagina. De to-do's die al zijn overgezet, blijven hier staan en je lijsten in Microsoft To Do blijven zoals ze zijn.
