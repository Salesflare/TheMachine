---
title: Todoist
area: connections
summary: Je Todoist-taken die er nu toe doen, worden to-do's. Je to-do's verschijnen ook in Todoist. Rond je iets af in de ene app, dan is het in beide apps afgerond.
covers: connector:todoist
code: connectors/todoist.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 88577d16388ca126
---
## Wat wordt ingelezen

Je eigen taken in Todoist. Een taak wordt een to-do als die er nu toe doet:

- De deadline is vandaag of was in de afgelopen twee weken.
- De taak is in de afgelopen week toegevoegd.

De rest van je lijst blijft op de achtergrond. Die helpt bij het beantwoorden van vragen en het aanvullen van je [Graph](graph.md), maar wordt geen to-do. Een taak wordt een to-do zodra de deadline verstrijkt.

De titel en deadline blijven zoals jij ze hebt ingesteld. The Machine vult de rest aan, net als bij elke to-do die je toevoegt.

Gedeelde projecten worden niet meegenomen. Dat geldt ook voor taken die iemand anders heeft toegevoegd of aan jou heeft toegewezen.

Todoist bevat zowel werk als privé. Elke taak komt bij Werk of Privé terecht, afhankelijk van waar die over gaat, net als een to-do die je zelf toevoegt. Een taak die je in **Work - The Machine** of **Personal - The Machine** zet, komt aan die kant terecht. Verplaats de taak naar de andere kant en de bijbehorende to-do verhuist mee. Todoist wordt nooit gedeeld met een Werk-Fleet.

## Afgerond in beide apps

- Afgerond in Todoist: de bijbehorende to-do wordt automatisch gesloten. Met **Ongedaan maken** open je die weer. Als je daar een herhalende taak afrondt, wordt de to-do voor die keer gesloten. Verplaats je de taak naar een andere dag, dan verhuist de to-do mee.
- Weer geopend in Todoist: de bijbehorende to-do wordt ook weer geopend.
- Een nieuwe titel of deadline in Todoist: de to-do neemt die over.
- Verplaatst naar een latere dag in Todoist: de to-do wordt tot die dag gesnoozed. Verplaats je de taak naar vandaag of eerder, dan komt een gesnoozede to-do terug. Een to-do met Later versturen behoudt het tijdstip.
- Verwijderd in Todoist: de to-do blijft hier staan, maar is niet langer aan de taak gekoppeld.

## Je to-do's in Todoist

Je openstaande to-do's verschijnen ook in Todoist, inclusief gesnoozede to-do's en to-do's waarop je wacht. Ze krijgen hun titel en deadline: privé-to-do's komen in een project met de naam **Personal - The Machine**, werkto-do's in **Work - The Machine**. Je kunt deze projecten een andere naam geven. Een to-do waarvan het gebied nog niet zeker is, komt bij Werk terecht en verhuist zodra het gebied bekend is.

Met het gratis abonnement van Todoist komen ze in je Inbox als er geen ruimte is voor een nieuw project. Dat gebeurt ook als je dat project deelt. Elke to-do heeft één link **Open in The Machine** in de beschrijving. Een kopie zonder die link krijgt in plaats daarvan het label **machine**.

Als je een to-do snoozet, blijft de kopie open en verhuist die naar de dag waarop de to-do terugkomt. Als je op anderen wacht, verhuist de kopie naar het moment waarop je weer contact moet opnemen. De oorspronkelijke deadline blijft in The Machine staan en ook in het deadlineveld van Todoist Pro en Business, tenzij je daar al een deadline hebt ingesteld.

Verplaats je zelf een kopie naar een latere dag, dan verhuist de to-do mee, net als de andere kopieën. Een datum die The Machine heeft ingesteld, geldt nooit als een nieuwe snooze.

In elk project voegt je Machine drie secties toe, in dezelfde volgorde als je to-do's in The Machine: bovenaan **Needs you** (wacht op jou), dan **Waiting** (in afwachting) en **Later** (gesnoozed), elk met de datum waarop de to-do terugkomt. Deze secties worden één keer aangemaakt en nooit verwijderd. Je eigen secties blijven zoals ze zijn. Sleep je een kopie naar een andere plek, dan blijft die daar staan totdat de to-do naar een andere sectie verhuist.

Een kopie die is vastgezet voor een geplande melding blijft open en krijgt die datum totdat de to-do wordt gesloten of de reservering eindigt. Anders wordt een to-do die als afgerond geldt afgevinkt in Todoist en weer geopend als die terugkomt. Een nieuwe titel hier wordt ook overgenomen in de kopie, tenzij je de titel intussen in Todoist hebt gewijzigd. In dat geval blijft jouw titel staan.

De berichten van de to-do blijven hier staan. Een eerder aangemaakt project met de naam **The Machine** wordt **Work - The Machine**, inclusief de taken.

- Verplaats je een kopie in Todoist naar een latere dag, dan wordt de to-do tot die dag gesnoozed en blijft de deadline hetzelfde.
- Rond je de taak hier af of markeer je die als Niet nodig, dan wordt die ook in Todoist afgerond, ook als het een van je eigen taken is. Met **Ongedaan maken** open je die daar weer. Er wordt niets verwijderd in Todoist.
- Verwijder je de kopie in Todoist, dan wordt de to-do gesloten als Niet nodig. Je kunt dit ongedaan maken met **Ongedaan maken**.
- Verplaats je een taak naar een gedeeld project of wijs je die aan iemand anders toe, dan stopt je Machine met aanpassen.
- Rond je een taak af in Todoist, dan wordt de bijbehorende to-do hier gesloten, net als bij je eigen taken.

Als je meerdere taak-apps hebt gekoppeld, zoals Todoist en Microsoft To Do of twee Todoist-accounts, krijgt elke app alle to-do's. Rond je een to-do af in één app, dan wordt die hier gesloten en ook in de andere apps.

Je kunt dit stopzetten door **Taken toevoegen en afronden** uit te schakelen onder **Details**. Je taken blijven binnenkomen. Zet je de instelling weer aan, dan gaat alleen wat je vanaf dat moment kiest naar Todoist.

## Koppelen

1. Ga in het dashboard naar **Koppelingen**, **+ Toevoegen** en kies Todoist. Of ga op een gehoste Machine naar de installatiepagina op app.themachine.computer/setup en kies **Meer bronnen** en Todoist. Koppel je Machine op je eigen computer eerst aan je account.
2. Druk op **Inloggen met Todoist** en geef toegang.
3. Zodra je terug bent in The Machine, controleert hij de login en toont hij je Todoist-account.

Je hoeft niet aan te geven of het om Werk of privé gaat. Op de kaart staat **Werk en privé**.

## Plak in plaats daarvan een API-token

Druk onder **Of plak een API-token** op **Je token ophalen**. Todoist opent **Instellingen**, **Integraties** en **Ontwikkelaar**. Kopieer je API-token, plak het en druk op **Koppelen**. Op je eigen computer vraagt `assistant connect todoist` er ook om.

## Loskoppelen

- Ga in het dashboard naar **Koppelingen**, open Todoist, kies **Details** en dan **Ontkoppelen**. Alles wat al is binnengekomen, blijft staan en er verandert niets in Todoist. Je Machine vergeet de login.
- Op een gehoste Machine kun je op de installatiepagina ook op **Verwijderen** drukken.

## Toegang intrekken in Todoist

Ga in Todoist naar **Instellingen**, **Integraties** en **Gekoppeld**. Verwijder daar The Machine. Heb je een token geplakt? Stel die opnieuw in onder **Ontwikkelaar**.
