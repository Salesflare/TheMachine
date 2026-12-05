---
title: Todoist
area: connections
summary: Je Todoist-taken die nu belangrijk zijn, worden to-do’s. Je to-do’s verschijnen ook in Todoist. Rond je iets af in de ene app, dan is het in beide apps afgerond.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 81f036bf9ce3e83f
---
## Wat The Machine leest

Je eigen taken in Todoist. Een taak wordt een to-do als die nu belangrijk is:

- De deadline is vandaag of viel in de afgelopen twee weken.
- De taak is in de afgelopen week toegevoegd.

De rest van je lijst blijft op de achtergrond. Die helpt bij het beantwoorden van vragen en het aanvullen van je [Graph](graph.md), maar wordt geen to-do. Een taak wordt een to-do zodra de deadline is aangebroken.

De titel en deadline blijven zoals jij ze hebt ingesteld. The Machine vult de rest aan, net als bij elke to-do die je toevoegt.

Gedeelde projecten blijven buiten beeld, net als taken die iemand anders heeft toegevoegd of aan je heeft toegewezen.

## Afgerond aan beide kanten

- Afgerond in Todoist: de bijbehorende to-do wordt automatisch gesloten. Met **Ongedaan maken** open je die weer. Een herhalende taak die je daar afrondt, sluit de to-do voor die keer. Verplaats je de taak naar een andere dag, dan wordt de to-do ook verplaatst.
- Heropend in Todoist: de bijbehorende to-do wordt ook weer geopend.
- Nieuwe titel of deadline in Todoist: de to-do wordt bijgewerkt.
- Verwijderd in Todoist: de to-do blijft hier staan, maar is niet langer aan de taak gekoppeld.

## Je to-do’s in Todoist

Je to-do’s onder **Voor jou** verschijnen ook in Todoist, met het label **Machine** en hun deadline. Privé-to-do’s komen in een project met de naam **Personal - The Machine**, en werk-to-do’s in **Work - The Machine**. Je kunt deze projecten hernoemen. Een to-do waarvan het gebied nog niet zeker is, komt in Werk terecht en wordt verplaatst zodra het gebied bekend is.

Met het gratis Todoist-abonnement komen ze in je Inbox als er geen ruimte is voor een extra project. Dat gebeurt ook als je het project deelt. Elke to-do linkt terug naar de to-do en de bijbehorende chat.

Wanneer een to-do niet meer onder **Voor jou** staat, omdat die op anderen wacht of omdat je hem snoozet, wordt de kopie in Todoist als afgerond gemarkeerd. Die wordt weer geopend zodra de to-do terug is. De berichten van de to-do blijven hier staan. Een project met de naam **The Machine** dat al bestond, wordt **Work - The Machine**, met de bijbehorende taken.

- Hier afgerond of **Niet nodig**: de taak wordt ook in Todoist afgerond, zelfs als het een van je eigen taken is. Met **Ongedaan maken** open je die daar weer. Er wordt niets verwijderd in Todoist.
- De kopie in Todoist verwijderd: de to-do wordt hier gesloten als **Niet nodig**, met **Ongedaan maken**.
- Een taak naar een gedeeld project verplaatst of aan iemand anders toegewezen: je Machine past die niet meer aan.
- Afgerond in Todoist: de to-do wordt hier gesloten, net als bij je eigen taken.

Als je meerdere taak-apps hebt gekoppeld, zoals Todoist en Microsoft To Do of twee Todoist-accounts, krijgt elke app alle to-do’s. Als je iets in één app afrondt, wordt de to-do hier gesloten en ook de kopieën in de andere apps.

Wil je dit stoppen, schakel dan **Kan dingen doen** uit onder **Details**. Je taken blijven binnenkomen. Schakel je dit weer in, dan worden alleen to-do’s die je vanaf dat moment kiest naar Todoist gestuurd.

## Koppelen

1. In het dashboard: **Koppelingen**, **+ Toevoegen**, Todoist. Of op de installatiepagina van een gehoste Machine op app.themachine.computer/setup: **Meer bronnen**, Todoist. Op je eigen computer moet je hem eerst aan je account koppelen.
2. Klik op **Inloggen met Todoist** en geef toegang.
3. Terug in The Machine controleert hij meteen de login en toont hij je Todoist-account.

Kies **Werk** of **Privé**, net als bij elke andere koppeling. De taken worden to-do’s in dat gebied.

## Een API-token plakken

Onder **Of plak een API-token** klik je op **Je token ophalen**. Todoist opent **Instellingen**, **Integraties**, **Ontwikkelaar**. Kopieer je API-token, plak het en klik op **Koppelen**. Op je eigen computer vraagt `assistant connect todoist` er ook om.

## De koppeling verwijderen

- In het dashboard: **Koppelingen**, open Todoist en kies **Details** en daarna **Ontkoppelen**. Alles wat al is binnengehaald, blijft staan en er verandert niets in Todoist. Je Machine vergeet de login.
- Op een gehoste Machine kun je ook **Verwijderen** naast Todoist kiezen op je installatiepagina.

## Toegang intrekken in Todoist

In Todoist: **Instellingen**, **Integraties**, **Gekoppeld** en verwijder daarna The Machine. Heb je een token geplakt, stel dan een nieuw token in onder **Ontwikkelaar**.
