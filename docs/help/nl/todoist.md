---
title: Todoist
area: connections
summary: Je Todoist-taken die nu belangrijk zijn, worden to-do's. Je to-do's verschijnen ook in Todoist. Rond je iets in de ene app af, dan is het in beide apps afgerond.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: c78d25f8ee88375d
---
## Wat er wordt gelezen

Je eigen taken in Todoist. Een taak wordt een to-do als die nu belangrijk is:

- De deadline is vandaag of was in de afgelopen twee weken.
- De taak is in de afgelopen week toegevoegd.

De rest van je lijst blijft op de achtergrond. Die helpt bij het beantwoorden van vragen en het aanvullen van je [Graph](graph.md), maar wordt geen to-do. Een taak wordt een to-do zodra de deadline verstrijkt.

De titel en deadline blijven zoals jij ze hebt ingesteld. The Machine vult de rest in, net als bij elke to-do die je toevoegt.

Gedeelde projecten blijven buiten beeld, net als taken die iemand anders heeft toegevoegd of aan jou heeft toegewezen.

Todoist bevat zowel werk- als privétaken. Elke taak komt bij Werk of privé terecht, afhankelijk van waar die over gaat, net als een to-do die je zelf toevoegt. Een taak die je in **Werk - The Machine** of **Privé - The Machine** zet, komt aan die kant terecht. Verplaats de taak naar de andere kant en de to-do verhuist mee. Todoist wordt nooit gedeeld met een Werk-Fleet.

## Afgerond in een van beide apps

- Afgerond in Todoist: de bijbehorende to-do wordt automatisch gesloten. Met **Ongedaan maken** open je die weer. Als je een terugkerende taak daar afrondt, wordt de to-do voor die keer gesloten. Verplaats je de taak naar een andere dag, dan verhuist de to-do mee.
- Opnieuw geopend in Todoist: de bijbehorende to-do wordt weer geopend.
- Nieuwe titel of deadline in Todoist: de bijbehorende to-do wordt bijgewerkt.
- Verplaatst naar een latere dag in Todoist: de bijbehorende to-do wordt tot die dag gesnoozed. Verplaats je de taak naar vandaag of eerder, dan komt een gesnoozede to-do weer terug. Een to-do met **Later versturen** behoudt de ingestelde tijd.
- Verwijderd in Todoist: de bijbehorende to-do blijft hier staan, maar is niet langer aan de taak gekoppeld.

## Je to-do's in Todoist

Je open to-do's verschijnen ook in Todoist, inclusief gesnoozede to-do's en to-do's die in afwachting zijn, met hun titel en deadline. Privé-to-do's komen in een project met de naam **Privé - The Machine** en werkgerelateerde to-do's in **Werk - The Machine**. Je kunt deze projecten hernoemen. Een to-do waarvan het niet zeker is bij welk gebied die hoort, komt bij Werk terecht en wordt verplaatst zodra het gebied bekend is.

Als je het gratis abonnement van Todoist gebruikt en er geen ruimte is voor een extra project, komen ze in je Inbox terecht. Dat geldt ook als je het project deelt. Elke to-do heeft één link **Openen in The Machine** in de beschrijving. Een kopie zonder die link krijgt het label **machine**.

Als je een to-do snoozet, blijft de kopie open en wordt die verplaatst naar de dag waarop de to-do terugkomt. Als de to-do op anderen wacht, wordt de kopie verplaatst naar het moment waarop het tijd is om weer contact op te nemen. De oorspronkelijke deadline blijft in The Machine staan en in het deadlineveld van Todoist Pro en Business, tenzij je daar al een deadline hebt ingesteld.

Verplaats je een kopie zelf naar een latere dag, dan volgt de to-do, samen met de andere kopieën. Een datum die The Machine heeft ingesteld, telt nooit als een nieuwe snooze.

In elk project maakt je Machine drie secties aan, in dezelfde volgorde als je to-do's in The Machine: bovenaan **Wacht op jou**, dan **In afwachting** en daarna **Later** (gesnoozed), telkens met de datum waarop de to-do terugkomt. Deze secties worden één keer aangemaakt en nooit verwijderd. Je eigen secties blijven zoals ze zijn. Sleep je een kopie naar een andere plek, dan blijft die daar staan totdat de to-do naar een andere sectie verhuist.

Een kopie waarvoor een melding op een later tijdstip is gepland, blijft open en krijgt die datum totdat de to-do wordt gesloten of de wachttijd eindigt. Anders wordt een to-do die als afgerond lijkt in Todoist afgevinkt en opnieuw geopend als die terugkomt. Een nieuwe titel hier wordt ook overgenomen door de kopie, tenzij je de titel intussen in Todoist hebt gewijzigd. In dat geval blijft jouw titel staan.

De berichten van de to-do blijven hier staan. Een project met de naam **The Machine** dat al bestond, wordt **Werk - The Machine**, samen met de taken erin.

- Een kopie verplaatst naar een latere dag in Todoist: de bijbehorende to-do wordt tot die dag gesnoozed en de deadline blijft staan.
- Hier afgerond of **Niet nodig**: de taak wordt ook in Todoist afgerond, ook als het een van je eigen taken is. Met **Ongedaan maken** open je die daar weer. In Todoist wordt niets verwijderd.
- De kopie verwijderd in Todoist: de bijbehorende to-do wordt gesloten als Niet nodig, met **Ongedaan maken**.
- Een taak verplaatst naar een gedeeld project of aan iemand anders gegeven: je Machine brengt er geen wijzigingen meer in aan.
- Afgerond in Todoist: de bijbehorende to-do wordt hier gesloten, net als bij je eigen taken.

Als er meerdere taakapps zijn gekoppeld, zoals Todoist en Microsoft To Do of twee Todoist-accounts, krijgt elke app elke to-do. Rond je iets af in één app, dan wordt de to-do hier gesloten en ook de kopieën ervan in de andere apps.

Zet **Taken toevoegen en afronden** onder **Details** uit om dit te stoppen. Je taken blijven wel binnenkomen. Zet je deze instelling weer aan, dan wordt alleen wat je vanaf dat moment beslist naar Todoist gestuurd.

## Koppelen

1. Ga in het dashboard naar **Koppelingen**, **+ Toevoegen** en Todoist. Of ga op de installatiepagina van een gehoste Machine naar app.themachine.computer/setup en kies **Meer bronnen** en Todoist. Koppel op je eigen computer eerst je account.
2. Druk op **Inloggen met Todoist** en geef toegang.
3. Zodra je terug bent in The Machine, controleert die meteen je login en toont die je Todoist-account.

Je hoeft niet te kiezen tussen Werk en privé. Op de kaart staat **Werk en privé**.

## Een API-token plakken

Kies onder **Of plak een API-token** de optie **Je token ophalen**. Todoist opent **Instellingen**, **Integraties**, **Ontwikkelaar**. Kopieer je API-token, plak het en druk op **Koppelen**. Op je eigen computer vraagt `assistant connect todoist` er ook om.

## De koppeling verwijderen

- Ga in het dashboard naar **Koppelingen**, open Todoist en kies **Details** en vervolgens **Ontkoppelen**. Alles wat al is overgezet, blijft staan en er verandert niets in Todoist. Je Machine vergeet de login.
- Op een gehoste Machine kun je ook **Verwijderen** kiezen naast Todoist op de installatiepagina.

## De toegang intrekken in Todoist

Ga in Todoist naar **Instellingen**, **Integraties**, **Gekoppeld** en verwijder The Machine. Heb je een token geplakt, stel dan een nieuwe in onder **Ontwikkelaar**.
