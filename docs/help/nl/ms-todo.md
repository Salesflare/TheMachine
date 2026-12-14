---
title: Microsoft To Do
area: connections
summary: Haal je openstaande taken uit Microsoft To Do naar The Machine en bekijk je to-do's daar ook. Is iets aan de ene kant gedaan, dan is het aan beide kanten gedaan.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 33d930e60f0cf7a8
---
## Verplaats je taken

Koppel Microsoft To Do om de openstaande taken uit je eigen lijsten over te nemen. Je hoeft ze niet eerst te exporteren. De titels en deadlines worden ook overgenomen. Gedeelde lijsten worden niet meegenomen. Elke taak komt in Werk of Privé terecht, afhankelijk van waar die over gaat, net als een to-do die je zelf toevoegt. Een taak die je in **Werk - The Machine** of **Privé - The Machine** zet, komt aan die kant terecht. Onlangs afgeronde taken blijven bewaard als context en worden geen to-do's.

Verplaats een taak tussen die twee lijsten en de bijbehorende to-do verhuist mee. Microsoft To Do wordt nooit gedeeld met een Werk-Fleet.

Grote lijsten worden mogelijk in meerdere rondes overgenomen. In **Activiteit** zie je hoeveel to-do's zijn overgenomen zodra het importeren klaar is. Daarna worden nieuwe taken en taken met een deadline vandaag of die onlangs zijn verlopen overgenomen zodra dat relevant is. Een taak uit een e-mail met een vlag bevat een link terug naar Outlook. Als er voor hetzelfde gesprek al een openstaande to-do is vanuit je gekoppelde Outlook-postvak, wordt de taak daaraan toegevoegd.

## Wat blijft gesynchroniseerd

- Als je een taak in Microsoft To Do afrondt, wordt de to-do hier gesloten. Met **Ongedaan maken** zet je die weer open.
- Als je een taak in Microsoft To Do heropent, kan de to-do hier ook weer opengaan. Wijzigingen aan de titel of deadline van een openstaande taak worden hier ook doorgevoerd.
- Verplaats je een taak naar een latere dag, dan wordt de bijbehorende to-do gesnoozed tot die dag. Verplaats je de taak naar vandaag of eerder, dan wordt een gesnoozede to-do weer actief. Een to-do met **Later versturen** behoudt de ingestelde tijd.
- Als je een van je eigen taken in Microsoft To Do verwijdert, wordt de koppeling beëindigd en blijft de to-do hier staan.

## Je to-do's in Microsoft To Do

Je openstaande to-do's verschijnen ook in Microsoft To Do, inclusief gesnoozede en wachtende to-do's, met hun deadline en een link terug naar de to-do: to-do's voor Privé in een lijst met de naam **Privé - The Machine**, en to-do's voor Werk in **Werk - The Machine**. Je kunt deze lijsten een andere naam geven. Een to-do waarvan de indeling nog niet zeker is, komt in Werk terecht en verhuist zodra de indeling bekend is.

De berichten van de to-do blijven hier staan. Een lijst die eerder **The Machine** heette, wordt **Werk - The Machine**, met de bijbehorende taken.

Microsoft To Do kan geen opdracht van andere apps ontvangen. Daarom worden kopieën waarvoor je iets moet doen als belangrijk gemarkeerd, en wachtende en gesnoozede kopieën niet. Sorteer een lijst op belangrijkheid om ze bovenaan te zien. Pas je dit zelf aan, dan blijft die instelling staan totdat de to-do verhuist.

Als je een to-do snoozet, blijft de kopie openstaan en wordt die verplaatst naar de dag waarop de to-do terugkomt. Als de to-do op anderen wacht, krijgt de kopie de categorie **In afwachting** en wordt die verplaatst naar het moment waarop je weer contact moet opnemen. De oorspronkelijke deadline blijft op de to-do in The Machine staan. Je eigen notities blijven zoals je ze hebt geschreven.

Verplaats je zelf een kopie naar een latere dag, dan verhuist de to-do mee, samen met de andere kopieën. Een datum die The Machine heeft ingesteld, geldt nooit als een nieuwe snooze.

Een kopie die wordt vastgehouden voor een geplande melding blijft openstaan en krijgt die datum totdat de to-do wordt gesloten of de wachttijd voorbij is. Anders wordt een to-do die als afgerond wordt beschouwd afgevinkt in Microsoft To Do. Komt die weer terug, dan wordt die opnieuw geopend. Een nieuwe titel hier wordt ook overgenomen in de kopie, tenzij je de titel intussen in Microsoft To Do hebt gewijzigd. In dat geval blijft jouw titel staan.

Als een van deze lijsten gedeeld is, worden er geen kopieën aan toegevoegd. Verplaats je een kopie naar een andere eigen, niet-gedeelde lijst, dan blijft de koppeling behouden. Verplaats je een taak naar een gedeelde lijst of deel je de lijst, dan kan je Machine de taak niet meer aanpassen.

- Als je hier een taak markeert als Gedaan of Niet nodig, wordt de taak in Microsoft To Do afgerond. Dit geldt ook voor je eigen taken wanneer je die zelf sluit. Met **Ongedaan maken** open je de taak daar opnieuw. Je eigen taken worden nooit verwijderd in Microsoft To Do. Microsoft To Do kan een taak niet tussen lijsten verplaatsen. Daarom wordt een kopie waarvan de indeling verandert opnieuw aangemaakt in de andere lijst en wordt de oude kopie verwijderd. Een kopie waaraan je notities, een herinnering of een bestand hebt toegevoegd, blijft staan waar die is.
- Als je een kopie in Microsoft To Do verwijdert, wordt de bijbehorende to-do hier gesloten als Niet nodig. Je kunt dit ongedaan maken met **Ongedaan maken**.
- Als je een taak in Microsoft To Do afrondt, wordt de bijbehorende to-do hier gesloten, net als bij je eigen taken.

Als je meerdere taakapps hebt gekoppeld (Microsoft To Do en Todoist, of twee Microsoft To Do-accounts), ontvangt elke app elke to-do. Als je een to-do in één app afrondt, wordt die hier gesloten en ook in de andere apps.

Zet **Taken toevoegen en afronden** uit onder **Details** om dit te stoppen. Je taken blijven binnenkomen. Zet je de optie weer aan, dan wordt alleen wat je vanaf dat moment zelf bepaalt naar Microsoft To Do gestuurd.

## Koppel Microsoft To Do

Ga naar **Koppelingen**, druk op **+ Toevoegen**, kies Microsoft To Do en selecteer **Inloggen met Microsoft**. Geef daarna toegang. Je kunt een persoonlijk, werk- of schoolaccount gebruiken. Je hoeft Werk of Privé niet te kiezen: op de kaart staat **Werk en privé**. Op een gehoste Machine vind je Microsoft To Do ook onder **Meer bronnen** op je installatiepagina. Als je The Machine zelf beheert, koppel die dan eerst aan je account.

## Verwijder de koppeling

Ga naar **Koppelingen**, open Microsoft To Do en kies **Details** en **Ontkoppelen**. Op een gehoste Machine kies je **Verwijderen** op je installatiepagina. De to-do's die al zijn overgenomen blijven hier staan en je Microsoft To Do-lijsten blijven zoals ze zijn.
