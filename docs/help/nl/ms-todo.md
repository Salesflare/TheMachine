---
title: Microsoft To Do
area: connections
summary: Haal je openstaande Microsoft To Do-taken op in The Machine en bekijk je to-do's daar ook. Rond je iets af in de ene app, dan is het ook in de andere afgerond.
covers: connector:ms_todo
code: connectors/ms_todo.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: d4f6315d9006ca5e
---
## Je taken verplaatsen

Koppel Microsoft To Do om de openstaande taken uit je eigen lijsten op te halen. Je hoeft ze niet eerst te exporteren. De titels en deadlines komen mee. Gedeelde lijsten worden niet meegenomen. Elke taak komt in Werk of Persoonlijk terecht, afhankelijk van waar die over gaat, net als een to-do die je toevoegt. Een taak die je in **Work - The Machine** of **Personal - The Machine** zet, komt in die categorie. Onlangs afgeronde taken blijven bewaard als context en worden geen to-do's.

Verplaats een taak tussen die twee lijsten en de bijbehorende to-do verhuist mee. Microsoft To Do wordt nooit gedeeld met een Werk-Fleet.

Grote lijsten kunnen in meerdere rondes worden opgehaald. In **Activiteit** zie je na afloop van de import hoeveel to-do's zijn opgehaald. Daarna worden nieuwe taken en taken met een deadline van vandaag of die onlangs zijn verlopen opgehaald zodra dat relevant is. Een gemarkeerde e-mail linkt terug naar Outlook. Staat er al een open to-do bij hetzelfde gesprek in je gekoppelde Outlook-postvak, dan wordt de taak daaraan toegevoegd.

## Wat er wordt gesynchroniseerd

- Als je in Microsoft To Do iets als gedaan markeert, wordt de to-do hier afgesloten. Met **Ongedaan maken** zet je die weer open.
- Als je een taak in Microsoft To Do opnieuw opent, kan de to-do hier ook weer opengaan. Wijzigingen aan de titel of deadline van een open taak worden hier ook doorgevoerd.
- Verplaats je een taak naar een latere dag, dan wordt de to-do gesnoozed tot die dag. Verplaats je die naar vandaag of eerder, dan wordt een gesnoozede to-do weer opgehaald. Een to-do met **Later versturen** behoudt het tijdstip.
- Als je een van je taken in Microsoft To Do verwijdert, wordt de koppeling beëindigd en blijft de to-do hier staan.

## Je to-do's in Microsoft To Do

Je open to-do's verschijnen ook in Microsoft To Do, inclusief gesnoozede to-do's en to-do's die in afwachting zijn, met hun deadline en een link naar de to-do. Je persoonlijke to-do's komen in een lijst met de naam **Personal - The Machine**, je werkto-do's in **Work - The Machine**. Je kunt deze lijsten een andere naam geven. Een to-do waarvan nog niet duidelijk is of die bij werk of privé hoort, komt in Werk terecht en verhuist zodra dat wel duidelijk is.

De berichten bij de to-do blijven hier staan. Een lijst die eerder **The Machine** heette, wordt **Work - The Machine**, met alle taken erin.

Microsoft To Do kan de prioriteit van andere apps niet overnemen. Daarom worden kopieën die je aandacht nodig hebben als belangrijk gemarkeerd. To-do's die in afwachting zijn of gesnoozed zijn, worden dat niet. Sorteer een lijst op belangrijkheid om ze bovenaan te zien. Pas dit zelf aan en die instelling blijft staan totdat de to-do verhuist.

Als je een to-do snoozet, blijft de kopie open en verhuist die naar de dag waarop de to-do terugkomt. Als de to-do op anderen wacht, krijgt de kopie de categorie **Waiting** (in afwachting) en verhuist die naar de datum waarop je weer moet navragen. De oorspronkelijke deadline blijft staan bij de to-do in The Machine. Je eigen notities blijven zoals je ze hebt geschreven.

Verplaats je een kopie zelf naar een latere dag, dan verhuist de to-do mee, samen met de andere kopieën. Een datum die The Machine instelt, telt nooit als een nieuwe snooze.

Een kopie die wordt vastgehouden voor een geplande melding blijft open en krijgt die datum totdat de to-do wordt afgesloten of de wachttijd voorbij is. Anders wordt een to-do die als afgerond wordt beschouwd afgevinkt in Microsoft To Do. Komt die weer terug, dan wordt die opnieuw geopend. Een nieuwe titel die je hier opgeeft, wordt ook naar de kopie overgenomen, tenzij je de titel intussen in Microsoft To Do hebt gewijzigd. Dan blijft jouw titel staan.

Als een van deze lijsten gedeeld is, worden er geen kopieën aan toegevoegd. Verplaats je een kopie naar een andere eigen, niet-gedeelde lijst, dan blijft de koppeling behouden. Verplaats je een taak naar een gedeelde lijst of deel je de lijst, dan kan je Machine de taak niet meer aanpassen.

- Als je hier iets als gedaan markeert of **Niet nodig** kiest, wordt de taak in Microsoft To Do afgerond. Dat geldt ook voor je eigen taken als je ze zelf afsluit. Met **Ongedaan maken** open je die daar weer. Je eigen taken worden nooit verwijderd uit Microsoft To Do. Microsoft To Do kan een taak niet tussen lijsten verplaatsen. Verandert de categorie van een kopie, dan wordt die daarom opnieuw aangemaakt in de andere lijst en wordt de oude kopie verwijderd. Een kopie waaraan je notities, een herinnering of een bestand hebt toegevoegd, blijft staan waar die is.
- Als je een kopie verwijdert in Microsoft To Do, wordt de bijbehorende to-do hier afgesloten als **Niet nodig**. Je kunt dit ongedaan maken met **Ongedaan maken**.
- Als je iets als gedaan markeert in Microsoft To Do, wordt de bijbehorende to-do hier afgesloten, net als bij je eigen taken.

Als je meerdere taakapps hebt gekoppeld, zoals Microsoft To Do en Todoist of twee Microsoft To Do-accounts, krijgt elke app alle to-do's. Als je een to-do in één app afrondt, wordt die hier afgesloten en ook in de andere apps.

Wil je dit stoppen, schakel dan **Taken toevoegen en afronden** uit onder **Details**. Je taken blijven binnenkomen. Zet je de optie weer aan, dan wordt vanaf dat moment alleen wat je zelf kiest naar Microsoft To Do gestuurd.

## Koppelen

Ga naar **Koppelingen**, open **Projecten en taken**, kies Microsoft To Do en selecteer **Inloggen met Microsoft**. Geef daarna toegang. Je kunt een persoonlijk, werk- of schoolaccount gebruiken. Er wordt niet gevraagd of het om Werk of Privé gaat: op de kaart staat **Werk en privé**. Op een gehoste Machine vind je Microsoft To Do ook onder **Meer bronnen** op je installatiepagina. Als je The Machine zelf beheert, koppel hem dan eerst aan je account.

## Verwijderen

Ga naar **Koppelingen**, open Microsoft To Do en kies **Details** en **Ontkoppelen**. Op een gehoste Machine opent **Verwijderen ↗** de pagina op je installatiepagina. Druk daar op **Verwijderen**. De to-do's die al zijn opgehaald, blijven hier staan en je Microsoft To Do-lijsten blijven zoals ze zijn.
