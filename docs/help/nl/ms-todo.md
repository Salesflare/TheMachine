---
title: Microsoft To Do
area: connections
summary: Neem je open taken uit Microsoft To Do over naar The Machine en bekijk daar ook je to-do's. Wat je aan de ene kant afrondt, is ook aan de andere kant afgerond.
covers: connector:ms_todo
code: connectors/ms_todo.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 9e501138245af7ea
---
## Je taken overzetten

Koppel Microsoft To Do om de open taken uit je eigen lijsten over te nemen. Je hoeft ze niet eerst te exporteren. De titels en deadlines worden ook overgenomen. Gedeelde lijsten worden niet meegenomen. Elke taak komt bij Werk of Privé terecht, afhankelijk van waar die over gaat, net als een to-do die je zelf toevoegt. Een taak die je in **Werk - The Machine** of **Privé - The Machine** zet, komt aan die kant terecht. Recent afgeronde taken blijven bewaard als context en worden geen to-do's.

Verplaats een taak tussen die twee lijsten en de bijbehorende to-do verhuist mee. Microsoft To Do wordt nooit gedeeld met een Werk-Fleet.

Bij grote lijsten kan het importeren een paar keer duren. **Activiteit** toont hoeveel to-do's zijn overgenomen zodra de import klaar is. Daarna worden nieuwe taken en taken met een deadline vandaag of die kort geleden zijn verlopen, overgenomen zodra ze relevant zijn. Een e-mail met een vlag verwijst terug naar Outlook. Staat er al een open to-do bij hetzelfde gesprek in je gekoppelde Outlook-postvak, dan wordt de taak daaraan toegevoegd.

## Wat gesynchroniseerd blijft

- Als je een taak in Microsoft To Do afrondt, wordt de to-do hier gesloten. Met **Ongedaan maken** zet je die terug.
- Als je een taak in Microsoft To Do opnieuw opent, kan de to-do hier ook opnieuw worden geopend. Wijzigingen aan de titel of deadline van een open taak worden hier ook overgenomen.
- Verplaats je een taak naar een latere dag, dan wordt de bijbehorende to-do tot die dag gesnoozed. Verplaats je de taak naar vandaag of eerder, dan wordt een gesnoozede to-do weer geopend. Een to-do met **Later versturen** behoudt het tijdstip.
- Als je een van je taken in Microsoft To Do verwijdert, wordt de koppeling verbroken en blijft de to-do hier staan.

## Je to-do's in Microsoft To Do

Je open to-do's verschijnen ook in Microsoft To Do, inclusief gesnoozede en wachtende to-do's, met hun deadline en een link naar de to-do: to-do's voor Privé komen in een lijst met de naam **Privé - The Machine**, en to-do's voor Werk in **Werk - The Machine**. Je kunt deze lijsten een andere naam geven. Een to-do waarvan het gebied nog niet zeker is, komt bij Werk terecht en wordt verplaatst zodra het gebied bekend is.

De berichten van de to-do blijven hier staan. Een lijst die eerder **The Machine** heette, wordt **Werk - The Machine**, inclusief de taken.

Microsoft To Do kan geen volgorde van andere apps overnemen. Daarom worden kopieën waarvoor je iets moet doen als belangrijk gemarkeerd, en wachtende en gesnoozede kopieën niet. Sorteer een lijst op belangrijkheid om ze bovenaan te zien. Als je dit zelf wijzigt, blijft dat zo tot de to-do wordt verplaatst.

Als je een to-do snoozet, blijft de kopie open en wordt die verplaatst naar de dag waarop de to-do terugkomt. Als de to-do op anderen wacht, krijgt de kopie de categorie **In afwachting** en wordt die verplaatst naar het moment waarop je weer moet opvolgen. De oorspronkelijke deadline blijft op de to-do in The Machine staan. Je eigen notities blijven zoals je ze hebt geschreven.

Verplaats je zelf een kopie naar een latere dag, dan wordt de to-do samen met de andere kopieën verplaatst. Een datum die The Machine instelt, telt nooit als een nieuwe snooze.

Een kopie die wordt vastgehouden voor een geplande melding blijft open en krijgt die datum, totdat de bijbehorende to-do wordt gesloten of de blokkering eindigt. Anders wordt een to-do die afgerond lijkt in Microsoft To Do afgevinkt en opnieuw geopend als die terugkomt. Een nieuwe titel hier wordt ook naar de kopie overgenomen, tenzij je de titel intussen in Microsoft To Do hebt gewijzigd. Dan blijft jouw titel staan.

Als een van deze lijsten gedeeld is, worden er geen kopieën aan toegevoegd. Verplaats je een kopie naar een andere eigen, niet-gedeelde lijst, dan blijft de koppeling behouden. Verplaats je een taak naar een gedeelde lijst of deel je de lijst, dan stopt je Machine met wijzigingen aanbrengen.

- Als je hier **Gedaan** of **Niet nodig** kiest, wordt de taak in Microsoft To Do afgerond. Dat geldt ook voor je eigen taken wanneer je die zelf sluit. Met **Ongedaan maken** open je de taak daar opnieuw. Je eigen taken worden nooit verwijderd in Microsoft To Do. Microsoft To Do kan een taak niet tussen lijsten verplaatsen. Daarom wordt een kopie waarvan het gebied verandert, opnieuw aangemaakt in de andere lijst en wordt de oude kopie verwijderd. Een kopie waaraan je notities, een herinnering of een bestand hebt toegevoegd, blijft staan.
- Als je een kopie in Microsoft To Do verwijdert, wordt de bijbehorende to-do hier gesloten als **Niet nodig**. Je kunt dit ongedaan maken met **Ongedaan maken**.
- Als je een taak in Microsoft To Do afrondt, wordt de bijbehorende to-do hier gesloten, net als bij je eigen taken.

Als je meerdere taakapps hebt gekoppeld, bijvoorbeeld Microsoft To Do en Todoist, of twee Microsoft To Do-accounts, krijgt elke app alle to-do's. Als je een to-do in één app afrondt, wordt die hier en in de andere apps gesloten.

Zet **Taken toevoegen en afronden** onder **Details** uit om dit stop te zetten. Je taken worden nog steeds overgenomen. Zet je dit weer aan, dan worden alleen to-do's die je vanaf dat moment kiest naar Microsoft To Do gestuurd.

## Koppelen

Ga naar **Koppelingen**, klik op **+ Toevoegen**, kies Microsoft To Do en klik daarna op **Inloggen met Microsoft**. Geef vervolgens toegang. Je kunt een persoonlijk, werk- of schoolaccount gebruiken. Je hoeft niet te kiezen tussen Werk en Privé: op de kaart staat **Werk en privé**. Op een gehoste Machine vind je deze optie ook onder **Meer bronnen** op de installatiepagina. Als je The Machine zelf host, koppel het dan eerst aan je account.

## Verwijderen

Ga naar **Koppelingen**, open Microsoft To Do en kies **Details** en **Ontkoppelen**. Op een gehoste Machine kies je **Verwijderen** op de installatiepagina. De to-do's die al zijn overgenomen, blijven hier staan en je Microsoft To Do-lijsten blijven ongewijzigd.
