---
title: Microsoft To Do
area: connections
summary: Haal je open taken in Microsoft To Do naar The Machine en bekijk daar ook je to-do's. Wat je aan de ene kant afrondt, is ook aan de andere kant afgerond.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 1ad6df7af223a3bb
---
## Verplaats je taken

Koppel Microsoft To Do om de open taken uit je eigen lijsten binnen te halen. Je hoeft ze niet eerst te exporteren. De titels en deadlines worden ook overgenomen. Gedeelde lijsten worden niet meegenomen. Elke taak komt bij Werk of Privé terecht, afhankelijk van het onderwerp, net als een to-do die je zelf toevoegt. Een taak die je in **Werk - The Machine** of **Privé - The Machine** zet, komt aan die kant terecht. Onlangs afgeronde taken worden bewaard als context en worden geen to-do's.

Verplaats je een taak tussen die twee lijsten, dan verhuist de bijbehorende to-do ook. Microsoft To Do wordt nooit gedeeld met een Werk-Fleet.

Bij grote lijsten kan de import meerdere rondes nodig hebben. In **Activiteit** zie je hoeveel to-do's zijn binnengekomen zodra de import klaar is. Daarna worden nieuwe taken en taken met een deadline vandaag of die onlangs zijn verlopen, binnengehaald zodra dat relevant is. Een gemarkeerde e-mail verwijst terug naar Outlook. Staat er al een open to-do bij hetzelfde gesprek in je gekoppelde Outlook-postvak, dan wordt de taak eraan toegevoegd.

## Wat gesynchroniseerd blijft

- Rond je een taak af in Microsoft To Do, dan wordt de to-do hier gesloten. Met **Ongedaan maken** zet je hem weer open.
- Als je een taak in Microsoft To Do opnieuw opent, kan de to-do hier ook weer open gaan. Wijzigingen in de titel of deadline van een open taak worden hier ook overgenomen.
- Verplaats je een taak naar een latere dag, dan wordt de to-do gesnoozed tot die dag. Verplaats je hem naar vandaag of eerder, dan komt een gesnoozede to-do weer terug. Een to-do met **Later versturen** behoudt het tijdstip.
- Verwijder je een van je taken in Microsoft To Do, dan wordt de koppeling beëindigd en blijft de to-do hier staan.

## Je to-do's in Microsoft To Do

Je open to-do's verschijnen ook in Microsoft To Do, ook als ze gesnoozed zijn of op anderen wachten. Ze hebben hun deadline en een link terug naar de to-do: to-do's voor Privé komen in een lijst met de naam **Privé - The Machine**, en die voor Werk in **Werk - The Machine**. Je kunt deze lijsten hernoemen. Een to-do waarvan de categorie nog niet zeker is, komt bij Werk terecht en verhuist zodra de categorie bekend is.

De berichten bij de to-do blijven hier staan. Een lijst met de naam **The Machine** die je eerder had, wordt **Werk - The Machine**, inclusief de taken.

Microsoft To Do kan geen opdrachten van andere apps uitvoeren. Daarom worden kopieën die aandacht nodig hebben als belangrijk gemarkeerd, maar wachtende en gesnoozede kopieën niet. Sorteer een lijst op belangrijkheid om ze bovenaan te zien. Pas je dit zelf aan, dan blijft je wijziging staan totdat de to-do verhuist.

Als je een to-do snoozet, blijft de kopie open en verhuist die naar de dag waarop de to-do terugkomt. Als de to-do op anderen wacht, krijgt de kopie de categorie **In afwachting** en verhuist die naar het moment waarop het tijd is om weer contact op te nemen. De oorspronkelijke deadline blijft op de to-do in The Machine staan. Je eigen notities blijven zoals je ze hebt geschreven.

Een kopie die wordt vastgehouden voor een geplande melding, blijft open en krijgt die datum totdat de to-do wordt gesloten of de wachttijd eindigt. Anders wordt een to-do die afgerond lijkt in Microsoft To Do afgevinkt en gaat die weer open als hij terugkomt. Een nieuwe titel hier wordt ook naar de kopie overgenomen, tenzij je de titel sindsdien in Microsoft To Do hebt gewijzigd. Dan blijft jouw titel staan.

Als een van deze lijsten wordt gedeeld, worden er geen kopieën naartoe gestuurd. Verplaats je een kopie naar een andere eigen, niet-gedeelde lijst, dan blijft de koppeling bestaan. Verplaats je een taak naar een gedeelde lijst of deel je de lijst, dan kan je Machine de taak niet meer wijzigen.

- Zet je een taak hier op **Gedaan** of **Niet nodig**, dan wordt die afgerond in Microsoft To Do. Dat geldt ook voor je eigen taken als je ze zelf afsluit. Met **Ongedaan maken** open je de taak daar weer. Je eigen taken worden nooit verwijderd in Microsoft To Do. Microsoft To Do kan een taak niet tussen lijsten verplaatsen. Verandert een kopie van categorie, dan wordt er daarom een nieuwe kopie gemaakt in de andere lijst en wordt de oude kopie verwijderd. Een kopie waaraan je notities, een herinnering of een bestand hebt toegevoegd, blijft staan waar die is.
- Verwijder je een kopie in Microsoft To Do, dan wordt de bijbehorende to-do hier gesloten als **Niet nodig**. Je kunt dit **Ongedaan maken**.
- Rond je een taak af in Microsoft To Do, dan wordt de bijbehorende to-do hier gesloten, net als bij je eigen taken.

Als er meerdere taakapps zijn gekoppeld, zoals Microsoft To Do en Todoist of twee Microsoft To Do-accounts, krijgt elke app alle to-do's. Rond je een to-do af in één app, dan wordt die hier gesloten en ook in de andere apps.

Je kunt dit stoppen door **Taken toevoegen en afronden** uit te zetten onder **Details**. Je taken blijven wel binnenkomen. Zet je dit weer aan, dan gaan alleen de taken die je vanaf dat moment kiest naar Microsoft To Do.

## Koppel Microsoft To Do

Ga naar **Koppelingen**, klik op **+ Toevoegen**, kies Microsoft To Do en klik daarna op **Inloggen met Microsoft**. Geef vervolgens toegang. Je kunt een persoonlijk, werk- of schoolaccount gebruiken. Er wordt niet gevraagd om Werk of Privé te kiezen: op de kaart staat **Werk en privé**. Op een gehoste Machine vind je Microsoft To Do ook onder **Meer bronnen** op je installatiepagina. Als je The Machine zelf draait, koppel die dan eerst aan je account.

## Verwijder de koppeling

Ga naar **Koppelingen**, open Microsoft To Do en kies **Details** en daarna **Ontkoppelen**. Gebruik op een gehoste Machine **Verwijderen** op de installatiepagina. De to-do's die al zijn binnengehaald, blijven hier staan en je lijsten in Microsoft To Do blijven ongewijzigd.
