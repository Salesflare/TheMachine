---
title: Todoist
area: connections
summary: Je Todoist-taken die er nu toe doen, worden to-do's. Je to-do's verschijnen ook in Todoist. Rond je ze aan een van beide kanten af, dan zijn ze aan beide kanten afgerond.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 5ca0d2b87655fe23
---
## Wat The Machine leest

Je eigen taken in Todoist. Een taak wordt een to-do als die er nu toe doet:

- De deadline is vandaag of viel in de afgelopen twee weken.
- De taak is de afgelopen week toegevoegd.

De rest van je lijst blijft op de achtergrond. Die helpt bij het beantwoorden van vragen en het aanvullen van je [Graph](graph.md), zonder dat er een to-do van wordt gemaakt. Een taak wordt een to-do zodra de deadline aanbreekt.

De titel en deadline blijven zoals jij ze hebt ingesteld. The Machine vult de rest in, net als bij elke to-do die je toevoegt.

Gedeelde projecten blijven buiten beeld, net als taken die iemand anders heeft toegevoegd of aan jou heeft toegewezen.

Todoist bevat zowel werk- als privétaken. Elke taak komt bij Werk of Privé terecht, afhankelijk van waar die over gaat, net als een to-do die je zelf toevoegt. Een taak die je in **Work - The Machine** of **Personal - The Machine** zet, komt aan die kant terecht. Verplaats de taak naar het andere project en de to-do verhuist mee. Todoist wordt nooit gedeeld met een Werk-Fleet.

## Aan beide kanten afronden

- Afgerond in Todoist: de bijbehorende to-do wordt vanzelf gesloten. Met **Ongedaan maken** open je die weer. Als je een terugkerende taak daar afrondt, wordt de to-do voor die keer gesloten. Verplaats je de taak naar een andere dag, dan verhuist de to-do mee.
- Heropend in Todoist: de to-do wordt weer geopend.
- Nieuwe titel of deadline in Todoist: de to-do neemt die over.
- Verplaatst naar een latere dag in Todoist: de to-do wordt tot die dag gesnoozed. Verplaats je de taak naar vandaag of eerder, dan komt een gesnoozede to-do weer terug. Een to-do met **Later versturen** behoudt het tijdstip.
- Verwijderd in Todoist: de to-do blijft hier staan, maar is niet meer gekoppeld aan de taak.

## Je to-do's in Todoist

Je openstaande to-do's verschijnen ook in Todoist, inclusief gesnoozede to-do's en to-do's die wachten, met hun titel en deadline: privétaken in een project met de naam **Personal - The Machine**, werktaken in **Work - The Machine**. Je kunt deze projecten hernoemen. Een to-do waarvan het niet zeker is bij welk gebied die hoort, komt bij Werk terecht en wordt verplaatst zodra bekend is waar die hoort.

Met het gratis abonnement van Todoist komen ze in je Inbox terecht als er geen ruimte is voor een nieuw project. Dat gebeurt ook als je dat project deelt. Elke to-do heeft een link **Open in The Machine** in de beschrijving. Een kopie zonder die link krijgt in plaats daarvan het label **Machine**.

Als je een to-do snoozet, blijft de kopie open en wordt die verplaatst naar de dag waarop de to-do terugkomt. Als de to-do op anderen wacht, wordt de kopie verplaatst naar het moment waarop het tijd is om weer contact op te nemen. De oorspronkelijke deadline blijft in The Machine staan en in het deadlineveld van Todoist Pro en Business, tenzij je daar al een deadline hebt ingesteld.

In elk project maakt je Machine drie secties aan, in dezelfde volgorde als je to-do's in The Machine: bovenaan **Wacht op jou**, dan **In afwachting** en daarna **Later** (gesnoozed), telkens met de datum waarop de to-do terugkomt. Deze secties worden één keer aangemaakt en nooit verwijderd. Je eigen secties blijven ongewijzigd. Sleep je een kopie ergens anders naartoe, dan blijft die daar staan totdat de bijbehorende to-do naar een andere sectie verhuist.

Een kopie die wordt vastgehouden voor een geplande melding, blijft open en krijgt die datum totdat de to-do wordt gesloten of de wachttijd afloopt. Anders wordt een to-do die afgerond lijkt in Todoist afgevinkt. Komt die terug, dan wordt hij weer geopend. Een nieuwe titel hier wordt ook overgenomen door de kopie, tenzij je de titel intussen in Todoist hebt gewijzigd. In dat geval blijft jouw titel staan.

De berichten van de to-do blijven hier staan. Een project met de naam **The Machine** dat eerder is aangemaakt, wordt **Work - The Machine**, inclusief de taken.

- Een kopie naar een latere dag verplaatst in Todoist: de to-do wordt tot die dag gesnoozed en de deadline blijft staan.
- Hier afgerond of als **Niet nodig** gemarkeerd: de taak wordt ook in Todoist afgerond, zelfs als het een van je eigen taken is. Met **Ongedaan maken** open je die daar weer. Er wordt niets verwijderd in Todoist.
- De kopie verwijderd in Todoist: de to-do wordt gesloten als **Niet nodig**, met **Ongedaan maken**.
- Een taak naar een gedeeld project verplaatst of aan iemand anders toegewezen: je Machine past de taak niet meer aan.
- Afgerond in Todoist: de to-do wordt hier gesloten, net als bij je eigen taken.

Als je meerdere taakapps hebt gekoppeld (Todoist en Microsoft To Do, of twee Todoist-accounts), krijgt elke app elke to-do. Als je een to-do in één app afrondt, wordt die hier gesloten en ook in de andere apps.

Zet **Taken toevoegen en afronden** onder **Details** uit om dit te stoppen. Je taken blijven binnenkomen. Zet je dit weer aan, dan gaat alleen wat je vanaf dat moment kiest naar Todoist.

## Todoist koppelen

1. Ga in het dashboard naar **Koppelingen**, **+ Toevoegen** en Todoist. Of ga op de installatiepagina van een gehoste Machine naar app.themachine.computer/setup en kies **Meer bronnen** en Todoist. Koppel je Machine eerst aan je account als die op je eigen computer staat.
2. Druk op **Inloggen met Todoist** en geef toegang.
3. Zodra je terug bent in The Machine, controleert hij de login en toont hij je Todoist-account.

Je hoeft niet te kiezen tussen Werk en Privé: op de kaart staat **Werk en privé**.

## Plak een API-token

Druk onder **Of plak een API-token** op **Je token ophalen**. Todoist opent **Instellingen**, **Integraties** en **Ontwikkelaar**. Kopieer je API-token, plak het en druk op **Koppelen**. Op je eigen computer vraagt `assistant connect todoist` er ook om.

## Todoist verwijderen

- Ga in het dashboard naar **Koppelingen**, open Todoist en kies **Details** en daarna **Ontkoppelen**. Alles wat al is binnengekomen, blijft staan en er verandert niets in Todoist. Je Machine vergeet de login.
- Op een gehoste Machine kun je ook op **Verwijderen** naast Todoist op je installatiepagina drukken.

## Toegang intrekken in Todoist

Ga in Todoist naar **Instellingen**, **Integraties** en **Gekoppeld**, en verwijder The Machine. Heb je een token geplakt? Stel het opnieuw in onder **Ontwikkelaar**.
