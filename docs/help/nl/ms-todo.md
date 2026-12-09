---
title: Microsoft To Do
area: connections
summary: Haal je openstaande Microsoft To Do-taken naar The Machine en bekijk je to-do's daar ook. Rond je een taak in een van beide apps af, dan is die in beide afgerond.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 7a80dc33cae356d7
---
## Je taken overzetten

Koppel Microsoft To Do om de openstaande taken uit je eigen lijsten over te zetten. Je hoeft ze niet eerst te exporteren. De titels en deadlines worden ook overgezet. Gedeelde lijsten worden niet meegenomen. Elke taak komt in Werk of Privé terecht, afhankelijk van waar die over gaat, net als een to-do die je zelf toevoegt. Een taak die je in **Werk - The Machine** of **Privé - The Machine** zet, komt in dat gebied terecht. Recent afgeronde taken worden bewaard voor context en worden geen to-do's.

Verplaats een taak tussen die twee lijsten en de bijbehorende to-do verhuist mee. Microsoft To Do wordt nooit gedeeld met een Werk-Fleet.

Grote lijsten kunnen in een paar rondes worden overgezet. **Activiteit** laat zien hoeveel to-do's zijn overgezet zodra het importeren klaar is. Daarna worden nieuwe taken en taken met een deadline vandaag of die onlangs zijn verlopen, overgezet zodra dat relevant is. Een gemarkeerde e-mail bevat een link naar Outlook. Staat er al een openstaande to-do bij hetzelfde gesprek vanuit je gekoppelde Outlook-postvak, dan wordt de taak daaraan toegevoegd.

## Wat er gesynchroniseerd blijft

- Rond je een taak af in Microsoft To Do, dan wordt de to-do hier afgerond. Met **Ongedaan maken** zet je die terug.
- Als je een taak in Microsoft To Do opnieuw opent, kan de to-do hier ook opnieuw worden geopend. Wijzigingen aan de titel of deadline van een openstaande taak worden hier ook overgenomen.
- Verplaats je een taak naar een latere dag, dan wordt de to-do gesnoozed tot die dag. Verplaats je de taak naar vandaag of eerder, dan wordt een gesnoozede to-do weer actief. Een to-do waarvoor **Later versturen** is ingesteld, behoudt het tijdstip.
- Verwijder je een van je taken in Microsoft To Do, dan wordt de koppeling beëindigd en blijft de to-do hier staan.

## Je to-do's in Microsoft To Do

Je openstaande to-do's verschijnen ook in Microsoft To Do, inclusief gesnoozede to-do's en to-do's die op anderen wachten. Ze krijgen hun deadline en een link terug naar de to-do. To-do's in Privé komen in een lijst met de naam **Privé - The Machine**, en to-do's in Werk in **Werk - The Machine**. Je kunt deze lijsten een andere naam geven. Een to-do waarvan het gebied nog niet zeker is, komt in Werk terecht en wordt verplaatst zodra het gebied bekend is.

De berichten bij de to-do blijven hier staan. Een bestaande lijst met de naam **The Machine** wordt **Werk - The Machine**, samen met de taken erin.

Microsoft To Do kan geen opdrachten van andere apps ontvangen. Daarom worden kopieën waarvoor je iets moet doen als belangrijk gemarkeerd; wachtende en gesnoozede kopieën niet. Sorteer een lijst op belangrijkheid om ze bovenaan te zien. Pas je dit zelf aan, dan blijft dat zo totdat de to-do wordt verplaatst.

Als je een to-do snoozet, blijft de kopie openstaan en wordt die verplaatst naar de dag waarop de to-do terugkomt. Als de to-do op anderen wacht, krijgt de kopie de categorie **Wachtend** en wordt die verplaatst naar het moment waarop je weer moet controleren. De eigen deadline van de to-do blijft staan als een regel 'Deadline' in de notities van de taak, tenzij de notities opmaak bevatten. Die worden nooit aangepast. Bij **Voor jou** wordt alleen iets geplaatst wat je Machine heeft toegevoegd.

Een to-do die afgerond lijkt, wordt afgevinkt in Microsoft To Do en weer geopend als die terugkomt. Een nieuwe titel hier wordt ook naar de kopie overgenomen, tenzij je de titel ondertussen in Microsoft To Do hebt gewijzigd. Dan blijft jouw titel staan.

Als een van deze lijsten gedeeld is, worden er geen kopieën aan toegevoegd. Verplaats je een kopie naar een andere eigen lijst die je niet deelt, dan blijft de koppeling bestaan. Verplaats je een taak naar een gedeelde lijst of deel je de lijst, dan kan je Machine de taak niet meer aanpassen.

- Als je hier een taak op Gedaan of Niet nodig zet, wordt die afgerond in Microsoft To Do. Dit geldt ook voor je eigen taken wanneer je die zelf afrondt. Met **Ongedaan maken** open je de taak daar opnieuw. Je eigen taken worden nooit verwijderd uit Microsoft To Do. Microsoft To Do kan een taak niet naar een andere lijst verplaatsen. Daarom wordt een kopie waarvan het gebied verandert opnieuw aangemaakt in de andere lijst en wordt de oude kopie verwijderd. Een kopie waaraan je notities, een herinnering of een bestand hebt toegevoegd, blijft staan waar die is.
- Verwijder je een kopie in Microsoft To Do, dan wordt de bijbehorende to-do hier als Niet nodig afgesloten, met **Ongedaan maken**.
- Rond je een taak af in Microsoft To Do, dan wordt de bijbehorende to-do hier afgesloten, net als bij je eigen taken.

Als je meerdere taakapps hebt gekoppeld, zoals Microsoft To Do en Todoist of twee Microsoft To Do-accounts, krijgt elke app elke to-do. Rond je een to-do in één app af, dan wordt die hier en in de andere apps afgesloten.

Zet **Taken toevoegen en afronden** onder **Details** uit om dit te stoppen. Je taken worden nog steeds overgezet. Zet je dit weer aan, dan wordt alleen wat je vanaf dat moment kiest naar Microsoft To Do overgezet.

## Koppelen

Druk in **Koppelingen** op **+ Toevoegen**, kies Microsoft To Do en kies daarna **Inloggen met Microsoft**. Geef vervolgens toegang. Je kunt een persoonlijk, werk- of schoolaccount gebruiken. Er wordt niet gevraagd of het om Werk of Privé gaat: op de kaart staat **Werk en privé**. Op een gehoste Machine kun je Microsoft To Do ook vinden onder **Meer bronnen** op je installatiepagina. Als je The Machine zelf beheert, koppel die dan eerst aan je account.

## Verwijderen

Open Microsoft To Do in **Koppelingen** en kies **Details** en daarna **Ontkoppelen**. Gebruik op een gehoste Machine **Verwijderen** op je installatiepagina. De to-do's die al zijn overgezet, blijven hier staan en je Microsoft To Do-lijsten blijven zoals ze zijn.
