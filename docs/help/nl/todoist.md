---
title: Todoist
area: connections
summary: Je Todoist-taken die nu belangrijk zijn, worden to-do's. Je to-do's verschijnen ook in Todoist. Rond je iets af in de ene app, dan is het in de andere ook afgerond.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: e96272ef8c814986
---
## Wat de app leest

Je eigen taken in Todoist. Een taak wordt een to-do als die nu belangrijk is:

- De deadline is vandaag of viel in de afgelopen twee weken.
- De taak is in de afgelopen week toegevoegd.

De rest van je lijst blijft op de achtergrond. Die helpt bij het beantwoorden van vragen en het aanvullen van je [Graph](graph.md), maar wordt geen to-do. Een taak wordt een to-do zodra de deadline aanbreekt.

De titel en deadline blijven zoals jij ze hebt ingesteld. The Machine vult de rest aan, net als bij elke to-do die je toevoegt.

Gedeelde projecten blijven buiten beeld. Dat geldt ook voor taken die iemand anders heeft toegevoegd of aan jou heeft toegewezen.

Todoist bevat zowel werk- als privétaken. Elke taak komt bij Werk of Privé terecht, afhankelijk van het onderwerp, net als een to-do die je zelf toevoegt. Een taak die je in **Werk - The Machine** of **Privé - The Machine** zet, komt bij die categorie terecht. Verplaats je de taak naar de andere categorie, dan verhuist de bijbehorende to-do mee. Todoist wordt nooit gedeeld met een Werk-Fleet.

## Afgerond aan beide kanten

- Afgerond in Todoist: de bijbehorende to-do wordt automatisch afgesloten. Met **Ongedaan maken** open je die weer. Als je een terugkerende taak daar afrondt, wordt de bijbehorende to-do voor die keer afgesloten. Verplaats je de taak naar een andere dag, dan verhuist de to-do mee.
- Opnieuw geopend in Todoist: de bijbehorende to-do wordt ook weer geopend.
- Een nieuwe titel of deadline in Todoist: de bijbehorende to-do neemt die over.
- Verplaatst naar een latere dag in Todoist: de bijbehorende to-do wordt tot die dag gesnoozed. Verplaats je de taak naar vandaag of eerder, dan komt de gesnoozede to-do terug. Een to-do met Later versturen behoudt het tijdstip.
- Verwijderd in Todoist: de to-do blijft hier staan, maar is niet langer aan de taak gekoppeld.

## Je to-do's in Todoist

Je openstaande to-do's verschijnen ook in Todoist, inclusief gesnoozede to-do's en to-do's met de status **wacht**. Ze krijgen het label **machine** en hun deadline. Privéto-do's komen in een project met de naam **Privé - The Machine**, werkto-do's in **Werk - The Machine**. Je kunt deze projecten een andere naam geven. Een to-do waarvan de categorie nog niet zeker is, komt bij Werk terecht en wordt verplaatst zodra de categorie bekend is.

Als je het gratis abonnement van Todoist gebruikt en er geen ruimte is voor een extra project, komen ze in je Postvak IN terecht. Dat gebeurt ook als je het project deelt. Elke to-do bevat een link naar de to-do zelf en de bijbehorende chat.

Als je een to-do snoozet, blijft de kopie open en wordt die verplaatst naar de dag waarop de to-do terugkomt. Als de to-do op anderen wacht, krijgt de kopie het label **wacht** en wordt die verplaatst naar het moment waarop je weer contact moet opnemen. De deadline van de taak blijft de eigen deadline van de to-do (met Todoist Pro en Business, tenzij de to-do al een deadline heeft) of staat als een regel 'Deadline' in de beschrijving. Terug bij **Voor jou** komt alleen wat je Machine heeft toegevoegd.

Een to-do die als afgerond lijkt, wordt in Todoist afgevinkt en weer geopend als die terugkomt. Een nieuwe titel hier wordt ook aan de kopie doorgegeven, tenzij je de titel intussen in Todoist hebt gewijzigd. Dan blijft jouw versie staan.

De berichten van de to-do blijven hier staan. Een project met de naam **The Machine** dat je eerder had, wordt **Werk - The Machine**, met de bijbehorende taken.

- Een kopie in Todoist verplaatst naar een latere dag: de bijbehorende to-do wordt tot die dag gesnoozed en behoudt de deadline.
- Afgerond of **Niet nodig** hier: de taak wordt ook in Todoist afgerond, ook als het een van je eigen taken is. Met **Ongedaan maken** open je die daar weer. Er wordt niets verwijderd in Todoist.
- De kopie verwijderd in Todoist: de bijbehorende to-do wordt afgesloten als **Niet nodig**, met **Ongedaan maken**.
- Een taak verplaatst naar een gedeeld project of aan iemand anders toegewezen: je Machine past de taak niet meer aan.
- Afgerond in Todoist: de bijbehorende to-do wordt hier afgesloten, net als bij je eigen taken.

Als er meerdere taakapps zijn gekoppeld (Todoist en Microsoft To Do, of twee Todoist-accounts), krijgt elke app elke to-do. Rond je iets af in de ene app, dan wordt de to-do hier en in de andere apps afgesloten.

Zet **Taken toevoegen en afronden** onder **Details** uit om dit te stoppen. Je taken blijven wel binnenkomen. Zet je dit weer aan, dan wordt alleen wat je vanaf dat moment kiest naar Todoist gestuurd.

## Koppelen

1. Ga in het dashboard naar **Koppelingen**, **+ Toevoegen** en Todoist. Of ga op de installatiepagina van een gehoste Machine naar app.themachine.computer/setup en kies **Meer bronnen** en Todoist. Koppel op je eigen computer eerst je account.
2. Druk op **Inloggen met Todoist** en geef toegang.
3. Terug in The Machine wordt meteen gecontroleerd of je bent ingelogd. Daarna zie je je Todoist-account.

Je hoeft niet te kiezen tussen Werk en Privé. Op de kaart staat **Werk en privé**.

## Plak een API-token

Druk onder **Of plak een API-token** op **Je token ophalen**. Todoist opent **Instellingen**, **Integraties**, **Ontwikkelaar**. Kopieer je API-token, plak het en druk op **Koppelen**. Op je eigen computer vraagt `assistant connect todoist` er ook om.

## De koppeling verwijderen

- Ga in het dashboard naar **Koppelingen**, open Todoist, kies **Details** en druk op **Ontkoppelen**. Wat al is binnengekomen, blijft staan en er verandert niets in Todoist. Je Machine vergeet de login.
- Op een gehoste Machine kun je ook op de installatiepagina naast Todoist op **Verwijderen** drukken.

## De toegang intrekken in Todoist

Ga in Todoist naar **Instellingen**, **Integraties**, **Gekoppeld** en verwijder The Machine. Heb je een token geplakt, stel dat dan opnieuw in onder **Ontwikkelaar**.
