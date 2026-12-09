---
title: Todoist
area: connections
summary: Je Todoist-taken die nu belangrijk zijn, worden to-do's. Je to-do's verschijnen ook in Todoist. Rond je iets af in de ene app, dan is het in beide apps afgerond.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 145c570782bd4727
---
## Wat er wordt ingelezen

Je eigen taken in Todoist. Een taak wordt een to-do als die nu belangrijk is:

- De deadline is vandaag of viel in de afgelopen twee weken.
- De taak is in de afgelopen week toegevoegd.

De rest van je lijst blijft op de achtergrond. Die helpt bij het beantwoorden van vragen en het aanvullen van je [Graph](graph.md), zonder er een to-do van te maken. Een taak wordt een to-do zodra de deadline aanbreekt.

De titel en deadline blijven zoals jij ze hebt ingesteld. The Machine vult de rest aan, net als bij elke to-do die je toevoegt.

Gedeelde projecten blijven buiten beeld, net als taken die iemand anders heeft toegevoegd of aan jou heeft toegewezen.

Todoist bevat zowel werk als privé, dus elke taak komt bij Werk of privé terecht, afhankelijk van waar die over gaat, net als een to-do die je zelf toevoegt. Een taak die je in **Werk - The Machine** of **Persoonlijk - The Machine** zet, komt aan die kant terecht. Verplaats je de taak naar de andere kant, dan verhuist de to-do mee. Todoist wordt nooit gedeeld met een Werk-Fleet.

## Afgerond aan beide kanten

- Afgerond in Todoist: de bijbehorende to-do wordt automatisch afgesloten. Met **Ongedaan maken** open je die weer. Een terugkerende taak die je daar afrondt, sluit de to-do voor die keer af. Verplaats je de taak naar een andere dag, dan verhuist de to-do mee.
- Weer geopend in Todoist: de to-do wordt ook weer geopend.
- Een nieuwe titel of deadline in Todoist: de to-do neemt die over.
- Verplaatst naar een latere dag in Todoist: de to-do wordt tot die dag gesnoozed. Verplaats je de taak naar vandaag of eerder, dan komt een gesnoozede to-do weer terug. Een to-do met **Later versturen** behoudt het tijdstip.
- Verwijderd in Todoist: de to-do blijft hier staan, maar is niet langer gekoppeld aan de taak.

## Je to-do's in Todoist

Je open to-do's verschijnen ook in Todoist, inclusief gesnoozede to-do's en to-do's die op anderen wachten. Ze hebben dezelfde titel en deadline. Privé-to-do's staan in een project met de naam **Persoonlijk - The Machine** en werkto-do's in **Werk - The Machine**. Je kunt deze projecten een andere naam geven. Een to-do waarvan de categorie nog niet duidelijk is, komt bij Werk terecht en verhuist zodra de categorie bekend is.

Met het gratis Todoist-abonnement komen ze in je Inbox als er geen ruimte is voor een extra project. Dat gebeurt ook zodra je het project deelt. Elke to-do heeft een link **Openen in The Machine** in de beschrijving. Een kopie zonder die link krijgt het label **Machine**.

Als je een to-do snoozet, blijft de kopie open en verhuist die naar de dag waarop hij terugkomt. Als de to-do op anderen wacht, verhuist de kopie naar het moment waarop het tijd is om te controleren. De eigen deadline van de to-do blijft de deadline van de taak (in Todoist Pro en Business, tenzij de taak al een deadline van jou heeft) of een regel 'Deadline' in de beschrijving. Terug in **Voor jou** komt alleen wat je Machine heeft toegevoegd.

In elk project voegt je Machine drie secties toe, in dezelfde volgorde als je to-do's in The Machine: bovenaan **Wacht op jou**, dan **Wachten**, en daarna **Later** (gesnoozed), telkens met de datum waarop de to-do terugkomt. Ze worden één keer aangemaakt en nooit verwijderd. Je eigen secties blijven zoals ze zijn. Verplaats je een kopie ergens anders naartoe, dan blijft die daar staan totdat de bijbehorende to-do naar een andere sectie verhuist.

Een to-do die afgerond lijkt, wordt in Todoist afgevinkt. Komt die weer terug, dan wordt hij opnieuw geopend. Een nieuwe titel hier wordt ook overgenomen in de kopie, tenzij je de titel in Todoist intussen hebt gewijzigd. Dan blijft jouw versie staan.

De berichten bij de to-do blijven hier. Een project met de naam **The Machine** dat je eerder hebt aangemaakt, wordt **Werk - The Machine**, met de bijbehorende taken.

- Een kopie in Todoist naar een latere dag verplaatst: de to-do wordt tot die dag gesnoozed en behoudt de deadline.
- Hier **Gedaan** of **Niet nodig**: de taak wordt ook in Todoist afgerond, zelfs als het een van je eigen taken is. Met **Ongedaan maken** open je die daar weer. Er wordt niets verwijderd in Todoist.
- De kopie in Todoist verwijderd: de to-do wordt afgesloten als **Niet nodig**, met **Ongedaan maken**.
- Een taak naar een gedeeld project verplaatst of aan iemand anders toegewezen: je Machine past de taak niet meer aan.
- Afgerond in Todoist: de to-do wordt hier afgesloten, net als bij je eigen taken.

Als je meerdere taakapps hebt gekoppeld (Todoist en Microsoft To Do, of twee Todoist-accounts), krijgt elke app elke to-do. Rond je iets af in één app, dan wordt de to-do hier afgesloten, net als de kopieën in de andere apps.

Wil je dit stoppen, schakel dan **Taken toevoegen en afronden** uit onder **Details**. Je taken blijven binnenkomen. Schakel je dit weer in, dan gaat alleen wat je vanaf dat moment besluit naar Todoist.

## Koppelen

1. In het dashboard: **Koppelingen**, **+ Toevoegen**, Todoist. Of op de installatiepagina van een gehoste Machine op app.themachine.computer/setup: **Meer bronnen**, Todoist. Op je eigen computer koppel je eerst je account.
2. Druk op **Inloggen met Todoist** en geef toegang.
3. Terug in The Machine wordt de login meteen gecontroleerd en zie je je Todoist-account.

Je hoeft niet te kiezen tussen Werk en privé: op de kaart staat **Werk en privé**.

## Een API-token plakken

Druk onder **Of plak een API-token** op **Je token ophalen**. Todoist opent **Instellingen**, **Integraties**, **Ontwikkelaar**. Kopieer je API-token, plak het en druk op **Koppelen**. Op je eigen computer vraagt `assistant connect todoist` er ook om.

## Ontkoppelen

- In het dashboard: **Koppelingen**, open Todoist, **Details** en daarna **Ontkoppelen**. Alles wat al is binnengehaald, blijft staan en er verandert niets in Todoist. Je Machine vergeet de login.
- Op een gehoste Machine kun je ook **Verwijderen** ernaast indrukken op je installatiepagina.

## De toegang in Todoist intrekken

Ga in Todoist naar **Instellingen**, **Integraties**, **Gekoppeld** en verwijder The Machine. Heb je een token geplakt, stel dat dan opnieuw in onder **Ontwikkelaar**.
