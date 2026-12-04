---
title: Todoist
area: connections
summary: Je relevante Todoist-taken worden to-do's en je to-do's verschijnen in Todoist. Wat je aan de ene kant afrondt, is ook aan de andere kant afgerond.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: c76846a55ac5e2b7
---
## Wat er wordt ingelezen

Je eigen taken in Todoist. Een taak wordt een to-do als die nu relevant is:

- De deadline is vandaag of was in de afgelopen twee weken.
- De taak is in de afgelopen week toegevoegd.

De rest van je lijst blijft op de achtergrond. Die helpt bij het beantwoorden van vragen en het aanvullen van je [Graph](graph.md), maar wordt geen to-do. Een taak wordt een to-do zodra de deadline is aangebroken.

De titel en deadline blijven zoals jij ze hebt ingesteld. The Machine vult de rest in, net als bij elke to-do die je toevoegt.

Gedeelde projecten blijven buiten beeld, net als taken die iemand anders heeft toegevoegd of aan jou heeft toegewezen.

## Gedaan aan beide kanten

- Afgerond in Todoist: de bijbehorende to-do wordt automatisch gesloten. Met **Ongedaan maken** open je hem weer. Als je daar een terugkerende taak afrondt, wordt de to-do voor die keer gesloten. Verplaats je de taak naar een andere dag, dan wordt de to-do ook verplaatst.
- Opnieuw geopend in Todoist: de bijbehorende to-do wordt ook weer geopend.
- Nieuwe titel of deadline in Todoist: de to-do neemt die over.
- Verwijderd in Todoist: de to-do blijft hier staan, maar is niet meer aan de taak gekoppeld.

## Je to-do's in Todoist

Nieuwe to-do's in het gebied van de koppeling (Werk of Privé) verschijnen ook in Todoist, in een project met de naam **The Machine**, met het label **machine** en hun deadline. Met het gratis Todoist-abonnement gaan ze naar je Inbox als er geen ruimte is voor nog een project. Dat gebeurt ook zodra je dat project deelt. Elke to-do linkt terug naar de to-do zelf en de bijbehorende chat.

De berichten bij de to-do blijven hier. Een to-do waarvan het gebied niet duidelijk is, wordt niet doorgestuurd.

- Hier afgerond of op Niet nodig gezet: de taak wordt ook in Todoist afgerond, zelfs als het een van je eigen taken is. Met **Ongedaan maken** open je die daar weer. Er wordt niets verwijderd in Todoist.
- De kopie in Todoist verwijderd: de to-do wordt gesloten als Niet nodig. Je kunt dit ongedaan maken met **Ongedaan maken**.
- Een taak naar een gedeeld project verplaatst of aan iemand anders toegewezen: je Machine past die niet meer aan.
- Afgerond in Todoist: de to-do wordt hier gesloten, net als bij je eigen taken.

Zet **Kan dingen doen** onder **Details** uit om dit te stoppen. Je taken blijven binnenkomen. Zet je dit weer aan, dan gaat alleen wat je daarna besluit naar Todoist. Heb je twee Todoist-koppelingen in één gebied, dan gaan kopieën naar de eerste.

## Koppelen

1. Open in het dashboard **Koppelingen**, **+ Toevoegen** en Todoist. Of open op de installatiepagina van een gehoste Machine op app.themachine.computer/setup **Meer bronnen** en Todoist. Op je eigen computer moet je de Machine eerst aan je account koppelen.
2. Druk op **Inloggen met Todoist** en geef toegang.
3. Zodra je terug bent in The Machine, controleert hij de login en toont hij je Todoist-account.

Kies **Werk** of **Privé**, net als bij elke andere koppeling. De taken worden to-do's in dat gebied.

## Plak in plaats daarvan een API-token

Druk onder **Of plak een API-token** op **Je token ophalen**. Todoist opent **Instellingen**, **Integraties**, **Ontwikkelaar**. Kopieer je API-token, plak het en druk op **Koppelen**. Op je eigen computer vraagt `assistant connect todoist` er ook om.

## De koppeling verwijderen

- Open in het dashboard **Koppelingen**, Todoist, **Details** en daarna **Ontkoppelen**. Wat al is binnengehaald, blijft staan en er verandert niets in Todoist. Je Machine vergeet de login.
- Op een gehoste Machine kun je ook op de installatiepagina naast de koppeling op **Verwijderen** drukken.

## De toegang intrekken in Todoist

Open in Todoist **Instellingen**, **Integraties**, **Gekoppeld** en verwijder daarna The Machine. Heb je een token geplakt? Stel het opnieuw in onder **Ontwikkelaar**.
