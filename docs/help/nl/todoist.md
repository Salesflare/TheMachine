---
title: Todoist
area: connections
summary: Je Todoist-taken die nu belangrijk zijn, worden to-do’s. Je to-do’s verschijnen ook in Todoist. Rond je iets af in de ene app, dan is het in beide apps afgerond.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 9ce07ab0d6bc55cb
---
## Wat er wordt gelezen

Je eigen taken in Todoist. Een taak wordt een to-do als die nu belangrijk is:

- De deadline is vandaag of viel in de afgelopen twee weken.
- De taak is in de afgelopen week toegevoegd.

De rest van je lijst blijft op de achtergrond. Die helpt bij het beantwoorden van vragen en het aanvullen van je [Graph](graph.md), maar wordt geen to-do. Een taak wordt een to-do zodra de deadline is verstreken.

De titel en deadline blijven zoals jij ze hebt ingesteld. The Machine vult de rest in, net als bij elke to-do die je toevoegt.

Gedeelde projecten blijven buiten beeld, net als taken die iemand anders heeft toegevoegd of aan je heeft toegewezen.

Todoist bevat zowel werk als privé. Elke taak komt op basis van het onderwerp bij Werk of privé terecht, net als een to-do die je zelf toevoegt. Een taak die je in **Werk - The Machine** of **Privé - The Machine** zet, komt aan die kant terecht. Verplaats je de taak naar de andere kant, dan verhuist de to-do mee. Todoist wordt nooit gedeeld met een Werk-Fleet.

## Afgerond in de ene app, ook in de andere

- Afgerond in Todoist: de bijbehorende to-do wordt automatisch gesloten. Met **Ongedaan maken** open je die weer. Als je een herhalende taak daar afrondt, wordt de to-do voor die keer gesloten. Verplaats je de taak naar een andere dag, dan verhuist de to-do gewoon mee.
- Heropend in Todoist: de to-do wordt ook weer geopend.
- Nieuwe titel of deadline in Todoist: de to-do neemt die over.
- Verplaatst naar een latere dag in Todoist: de to-do wordt gesnoozed tot die dag. Verplaats je de taak naar vandaag of eerder, dan komt een gesnoozede to-do weer terug. Een to-do met **Later versturen** behoudt de ingestelde tijd.
- Verwijderd in Todoist: de to-do blijft hier staan, maar is niet langer aan de taak gekoppeld.

## Je to-do’s in Todoist

Je to-do’s onder **Voor jou** verschijnen ook in Todoist, met het label **machine** en hun deadline. Privé-to-do’s komen in een project met de naam **Privé - The Machine** en werk-to-do’s in **Werk - The Machine**. Je kunt deze projecten hernoemen. Een to-do waarvan nog niet duidelijk is bij welk gebied die hoort, komt bij Werk terecht en wordt verplaatst zodra dat wel bekend is.

Met het gratis Todoist-abonnement komen ze in je Inbox als er geen ruimte is voor een extra project. Ze komen daar ook terecht zodra je dat project deelt. Elke to-do bevat een link naar de to-do en de bijbehorende chat.

Als je een to-do snoozet, blijft de kopie open en wordt die verplaatst naar de dag waarop de to-do terugkomt. Als de to-do op anderen wacht, krijgt de kopie het label **wacht** en wordt die verplaatst naar het moment waarop je weer moet navragen. De eigen deadline van de to-do blijft de deadline van de taak (met Todoist Pro en Business, tenzij die een van jouw deadlines heeft) of komt op een regel met ‘Deadline’ in de beschrijving te staan. Terug in **Voor jou** komt alleen wat je Machine heeft toegevoegd.

De berichten bij de to-do blijven hier staan. Een bestaand project met de naam **The Machine** wordt **Werk - The Machine**, inclusief de taken.

- Een kopie naar een latere dag in Todoist verplaatst: de to-do wordt tot die dag gesnoozed en behoudt de deadline.
- Hier afgerond of gemarkeerd als Niet nodig: de taak wordt ook in Todoist afgerond, zelfs als het een van je eigen taken is. Met **Ongedaan maken** open je die daar weer. Er wordt niets verwijderd in Todoist.
- De kopie in Todoist verwijderd: de to-do wordt gesloten als Niet nodig, met **Ongedaan maken**.
- Een taak naar een gedeeld project verplaatst of aan iemand anders toegewezen: je Machine past die niet meer aan.
- Afgerond in Todoist: de to-do wordt hier gesloten, net als bij je eigen taken.

Als er meerdere taak-apps zijn gekoppeld (Todoist en Microsoft To Do, of twee Todoist-accounts), ontvangt elke app elke to-do. Rond je iets af in één app, dan wordt de to-do hier gesloten en ook de kopieën in de andere apps.

Zet **Taken toevoegen en afronden** onder **Details** uit om dit te stoppen. Je taken blijven wel binnenkomen. Zet je dit weer aan, dan wordt vanaf dat moment alleen wat je zelf kiest naar Todoist gestuurd.

## Koppelen

1. In het dashboard: **Koppelingen**, **+ Toevoegen**, Todoist. Of op de installatiepagina van een gehoste Machine op app.themachine.computer/setup: **Meer bronnen**, Todoist. Koppel je Machine eerst aan je account als die op je eigen computer staat.
2. Druk op **Inloggen met Todoist** en geef toegang.
3. Terug in The Machine controleert die meteen de login en toont die je Todoist-account.

Er wordt niet gevraagd of het om Werk of privé gaat. Op de kaart staat **Werk en privé**.

## Plak in plaats daarvan een API-token

Druk onder **Of plak een API-token** op **Je token ophalen**. Todoist opent **Instellingen**, **Integraties**, **Ontwikkelaar**. Kopieer je API-token, plak het en druk op **Koppelen**. Op je eigen computer vraagt `assistant connect todoist` er ook om.

## Verwijderen

- In het dashboard: **Koppelingen**, open Todoist, **Details** en daarna **Ontkoppelen**. Alles wat al is opgehaald, blijft staan en er verandert niets in Todoist. Je Machine vergeet de login.
- Op een gehoste Machine kun je ook op **Verwijderen** naast Todoist op je installatiepagina drukken.

## Toegang intrekken in Todoist

Ga in Todoist naar **Instellingen**, **Integraties**, **Gekoppeld** en verwijder The Machine. Heb je een token geplakt? Stel die opnieuw in onder **Ontwikkelaar**.
