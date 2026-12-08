---
title: Microsoft To Do
area: connections
summary: Haal je openstaande taken uit Microsoft To Do naar The Machine en bekijk je to-do's ook daar. Is iets aan de ene kant afgerond, dan is het aan de andere kant ook afgerond.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: d709207efdc0024c
---
## Je taken overzetten

Koppel Microsoft To Do om de openstaande taken uit je eigen lijsten te importeren. Je hoeft ze niet eerst te exporteren. De titels en deadlines worden ook overgezet. Gedeelde lijsten worden niet meegenomen. Elke taak komt in Werk of Privé terecht, afhankelijk van waar die over gaat, net als een to-do die je zelf toevoegt. Een taak die je in **Werk - The Machine** of **Privé - The Machine** zet, komt aan die kant terecht. Taken die onlangs zijn afgerond, worden bewaard als context en worden geen to-do's.

Verplaats je een taak tussen die twee lijsten, dan verhuist de bijbehorende to-do mee. Microsoft To Do wordt nooit gedeeld met een Werk-Fleet.

Grote lijsten kunnen meerdere importpogingen nodig hebben. In **Activiteit** zie je hoeveel to-do's zijn geïmporteerd zodra dat klaar is. Daarna worden nieuwe taken en taken met een deadline vandaag of die onlangs zijn verlopen geïmporteerd wanneer dat relevant is. Een gemarkeerde e-mail bevat een link naar Outlook. Staat er in hetzelfde gesprek al een openstaande to-do uit je gekoppelde Outlook-mailbox, dan wordt de taak daaraan toegevoegd.

## Wat er gesynchroniseerd blijft

- Rond je een taak af in Microsoft To Do, dan wordt de to-do hier ook afgerond. Met **Ongedaan maken** zet je die terug.
- Als je een taak opnieuw opent in Microsoft To Do, kan de to-do hier ook opnieuw worden geopend. Wijzigingen aan de titel of deadline van een openstaande taak worden hier ook bijgewerkt.
- Verplaats je een taak naar een latere dag, dan wordt de to-do tot die dag gesnoozed. Verplaats je de taak naar vandaag of eerder, dan wordt een gesnoozede to-do weer actief. De tijd van een to-do met **Later versturen** blijft behouden.
- Verwijder je een van je taken in Microsoft To Do, dan wordt de koppeling beëindigd en blijft de to-do hier staan.

## Je to-do's in Microsoft To Do

Je openstaande to-do's verschijnen ook in Microsoft To Do, inclusief gesnoozede en wachtende to-do's. Ze krijgen hun deadline en een link naar de to-do. To-do's voor Privé komen in een lijst met de naam **Privé - The Machine**, en to-do's voor Werk in **Werk - The Machine**. Je kunt deze lijsten een andere naam geven. Een to-do waarvan het gebied nog niet duidelijk is, komt in Werk terecht en verhuist zodra het gebied bekend is.

De inhoud van de berichten bij de to-do blijft hier staan. Een bestaande lijst met de naam **The Machine** wordt **Werk - The Machine**, met de bijbehorende taken.

Als je een to-do snoozet, blijft de kopie open en verhuist die naar de dag waarop de to-do terugkomt. Als de to-do op anderen wacht, krijgt de kopie de categorie **Wachten** en verhuist die naar de datum waarop het tijd is om navraag te doen. De eigen deadline van de to-do blijft als regel ‘Deadline’ in de notities van de taak staan, tenzij de notities opmaak bevatten. Notities met opmaak worden nooit aangepast. In **Voor jou** komt alleen wat je Machine heeft toegevoegd.

Een to-do die afgerond lijkt, wordt in Microsoft To Do afgevinkt en weer geopend als die terugkomt. Een nieuwe titel hier wordt ook naar de kopie overgenomen, tenzij je de titel sindsdien in Microsoft To Do hebt gewijzigd. Dan blijft jouw titel staan.

Als een van deze lijsten wordt gedeeld, worden er geen kopieën naartoe gestuurd. Verplaats je een kopie naar een andere eigen, niet-gedeelde lijst, dan blijft de koppeling bestaan. Verplaats je een taak naar een gedeelde lijst of deel je de lijst ervan, dan kan je Machine de taak niet meer aanpassen.

- Als je hier **Gedaan** of **Niet nodig** kiest, wordt de taak in Microsoft To Do afgerond. Dat geldt ook voor je eigen taken als je die zelf afsluit. Met **Ongedaan maken** open je de taak daar opnieuw. Je eigen taken worden nooit verwijderd uit Microsoft To Do. Microsoft To Do kan een taak niet tussen lijsten verplaatsen. Daarom wordt er een nieuwe kopie gemaakt in de andere lijst en wordt de oude kopie verwijderd als een taak naar een ander gebied verhuist. Een kopie waaraan je notities, een herinnering of een bestand hebt toegevoegd, blijft staan waar die is.
- Verwijder je een kopie in Microsoft To Do, dan wordt de bijbehorende to-do hier afgesloten als **Niet nodig**. Je kunt dit ongedaan maken met **Ongedaan maken**.
- Rond je een taak af in Microsoft To Do, dan wordt de bijbehorende to-do hier ook afgerond, net als bij je eigen taken.

Als je meerdere taakapps hebt gekoppeld, zoals Microsoft To Do en Todoist of twee Microsoft To Do-accounts, krijgt elke app elke to-do. Rond je iets af in één app, dan wordt de to-do hier en in de andere apps afgesloten.

Zet **Taken toevoegen en afronden** onder **Details** uit om dit te stoppen. Je taken blijven binnenkomen. Zet je dit weer aan, dan wordt alleen wat je vanaf dat moment kiest naar Microsoft To Do gestuurd.

## Koppelen

Druk in **Koppelingen** op **+ Toevoegen**, kies Microsoft To Do, selecteer **Inloggen met Microsoft** en geef toegang. Je kunt een persoonlijk, werk- of schoolaccount gebruiken. Er wordt niet gevraagd of het om Werk of Privé gaat. Op de kaart staat **Werk en privé**. Op een gehoste Machine vind je Microsoft To Do ook onder **Meer bronnen** op je installatiepagina. Gebruik je The Machine zelf, koppel die dan eerst aan je account.

## Verwijderen

Open Microsoft To Do onder **Koppelingen** en kies **Details** en **Ontkoppelen**. Gebruik op een gehoste Machine **Verwijderen** op je installatiepagina. De to-do's die al zijn geïmporteerd, blijven hier staan. Je lijsten in Microsoft To Do blijven ongewijzigd.
