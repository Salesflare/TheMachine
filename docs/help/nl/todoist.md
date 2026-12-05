---
title: Todoist
area: connections
summary: De Todoist-taken die nu belangrijk zijn, worden to-do's en je to-do's verschijnen ook in Todoist. Rond je iets af in de ene app, dan is het in beide apps afgerond.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 8c4c8b693b463b2e
---
## Wat The Machine leest

Je eigen taken in Todoist. Een taak wordt een to-do als die nu belangrijk is:

- De deadline is vandaag of viel in de afgelopen twee weken.
- De taak is in de afgelopen week toegevoegd.

De rest van je lijst blijft op de achtergrond. Die helpt vragen te beantwoorden en je [Graph](graph.md) aan te vullen, maar wordt geen to-do. Een taak wordt een to-do zodra de deadline aanbreekt.

De titel en deadline blijven zoals jij ze hebt ingesteld. The Machine vult de rest in, net als bij elke to-do die je toevoegt.

Gedeelde projecten blijven buiten beeld, net als taken die iemand anders heeft toegevoegd of aan jou heeft toegewezen.

## Aan beide kanten afgerond

- Afgerond in Todoist: de bijbehorende to-do wordt automatisch gesloten. Met **Ongedaan maken** open je die weer. Als je daar een terugkerende taak afrondt, wordt de to-do alleen voor die keer gesloten. Verplaats je de taak naar een andere dag, dan wordt de to-do ook verplaatst.
- Opnieuw geopend in Todoist: de bijbehorende to-do wordt ook weer geopend.
- Nieuwe titel of deadline in Todoist: de to-do wordt bijgewerkt.
- Verwijderd in Todoist: de to-do blijft hier staan, maar is niet langer aan de taak gekoppeld.

## Je to-do's in Todoist

Je to-do's onder **Voor jou** verschijnen ook in Todoist, met het label **machine** en hun deadline. To-do's voor Privé komen in een project met de naam **Privé - The Machine**, en die voor Werk in **Werk - The Machine**. Je kunt deze projecten een andere naam geven. Een to-do waarvan het gebied nog niet zeker is, komt bij Werk terecht en wordt verplaatst zodra het gebied bekend is.

Met het gratis Todoist-abonnement komen to-do's in je Inbox terecht als er geen ruimte is voor een nieuw project. Dat gebeurt ook als je het project deelt. Elke to-do linkt terug naar de to-do zelf en de bijbehorende chat.

Als een to-do niet meer onder **Voor jou** staat (omdat die op anderen wacht of omdat je die hebt gesnoozet), wordt de kopie ervan in Todoist als afgerond gemarkeerd. De kopie wordt weer geopend zodra de to-do terug is. De berichten van de to-do blijven hier staan. Een eerder aangemaakt project met de naam **The Machine** wordt **Werk - The Machine**, met de bijbehorende taken.

- Als je hier een to-do op Gedaan of Niet nodig zet, wordt de taak in Todoist ook afgerond, ook als het een van je eigen taken is. Met **Ongedaan maken** open je die daar weer. Er wordt niets verwijderd in Todoist.
- Verwijder je de kopie in Todoist, dan wordt de to-do gesloten als Niet nodig. Je kunt dit ongedaan maken met **Ongedaan maken**.
- Verplaats je een taak naar een gedeeld project of wijs je die aan iemand anders toe, dan past je Machine de taak niet meer aan.
- Rond je een taak af in Todoist, dan wordt de bijbehorende to-do hier ook gesloten, net als bij je eigen taken.

Je kunt dit stopzetten door **Kan dingen doen** uit te schakelen onder **Details**. Je taken blijven dan wel binnenkomen. Schakel je dit weer in, dan wordt vanaf dat moment alleen wat je besluit naar Todoist gestuurd. Als er één takenapp is gekoppeld, krijgt die al je to-do's. Zijn er meerdere gekoppeld (Todoist en Microsoft To Do, of twee Todoist-accounts), dan krijgt elke app de to-do's uit het eigen gebied. Zijn er twee apps aan hetzelfde gebied gekoppeld, dan krijgt de eerste de to-do's.

## Todoist koppelen

1. Open in het dashboard **Koppelingen**, **+ Toevoegen** en Todoist. Of open op een gehoste Machine de installatiepagina op app.themachine.computer/setup en kies **Meer bronnen** en Todoist. Op je eigen computer moet je eerst je account koppelen.
2. Druk op **Inloggen met Todoist** en geef toegang.
3. Ga terug naar The Machine. Die controleert meteen of je bent ingelogd en toont je Todoist-account.

Kies **Werk** of **Privé**, net als bij elke andere koppeling. De taken worden to-do's in dat gebied.

## In plaats daarvan een API-token plakken

Kies onder **Of plak een API-token** voor **Je token ophalen**. Todoist opent **Instellingen**, **Integraties**, **Ontwikkelaar**. Kopieer je API-token, plak het en druk op **Koppelen**. Op je eigen computer vraagt `assistant connect todoist` er ook om.

## De koppeling verwijderen

- Open in het dashboard **Koppelingen**, kies Todoist en ga naar **Details**. Kies daarna **Ontkoppelen**. Alles wat al is binnengehaald blijft staan en er verandert niets in Todoist. Je Machine vergeet de login.
- Op een gehoste Machine kun je ook **Verwijderen** naast Todoist kiezen op je installatiepagina.

## Toegang intrekken in Todoist

Open in Todoist **Instellingen**, **Integraties**, **Gekoppeld** en verwijder The Machine. Heb je een token geplakt, reset die dan onder **Ontwikkelaar**.
