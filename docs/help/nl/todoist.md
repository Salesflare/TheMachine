---
title: Todoist
area: connections
summary: Je Todoist-taken die nu belangrijk zijn, worden to-do's. Je to-do's verschijnen ook in Todoist. Rond je iets af in de ene app, dan is het in beide apps afgerond.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 996ce0845bc84f5a
---
## Wat het leest

Je eigen taken in Todoist. Een taak wordt een to-do als die nu belangrijk is:

- De deadline is vandaag of was in de afgelopen twee weken.
- De taak is in de afgelopen week toegevoegd.

De rest van je lijst blijft op de achtergrond. Die helpt bij het beantwoorden van vragen en het aanvullen van je [Graph](graph.md), maar wordt geen to-do. Een taak wordt pas een to-do zodra de deadline aanbreekt.

De titel en deadline blijven zoals jij ze hebt ingesteld. The Machine vult de rest aan, net als bij elke to-do die je toevoegt.

Gedeelde projecten blijven buiten beeld, net als taken die iemand anders heeft toegevoegd of aan jou heeft toegewezen.

Todoist bevat zowel werk als persoonlijke taken. Daarom gaat elke taak naar Werk of privé, afhankelijk van waar die over gaat, net als een to-do die je toevoegt. Een taak die je in **Werk - The Machine** of **Persoonlijk - The Machine** zet, komt aan die kant terecht. Verplaats de taak naar de andere kant en de bijbehorende to-do verhuist mee. Todoist wordt nooit gedeeld met een Werk-Fleet.

## Afgerond in een van beide apps

- Afgerond in Todoist: de bijbehorende to-do wordt vanzelf gesloten. Met **Ongedaan maken** open je die weer. Als je daar een terugkerende taak afrondt, wordt de to-do voor die keer gesloten. Verplaats je de taak naar een andere dag, dan verhuist de to-do mee.
- Opnieuw geopend in Todoist: de bijbehorende to-do wordt ook weer geopend.
- Een nieuwe titel of deadline in Todoist: de bijbehorende to-do wordt bijgewerkt.
- Verwijderd in Todoist: de bijbehorende to-do blijft hier staan, maar is niet langer gekoppeld aan de taak.

## Je to-do's in Todoist

Je to-do's in **Voor jou** verschijnen ook in Todoist, met het label **machine** en hun deadline. Persoonlijke to-do's komen in een project met de naam **Persoonlijk - The Machine** en werktaken in **Werk - The Machine**. Je kunt deze projecten hernoemen. Een to-do waarvan het nog niet duidelijk is bij welk gebied die hoort, komt bij Werk terecht. Zodra het gebied bekend is, verhuist de to-do.

In het gratis Todoist-abonnement komen ze in je Inbox terecht als er geen ruimte is voor nog een project. Dat gebeurt ook als je het project deelt. Elke to-do bevat een link naar de to-do en de bijbehorende chat.

Als een to-do niet meer in **Voor jou** staat, omdat die op anderen wacht of omdat je hem snoozet, wordt de kopie in Todoist als afgerond gemarkeerd. Zodra de to-do terug is, wordt de kopie weer geopend. De berichten van de to-do blijven hier staan. Een project met de naam **The Machine** dat je eerder hebt aangemaakt, wordt **Werk - The Machine**, inclusief de taken.

- Hier afgerond of **Niet nodig**: de taak wordt ook in Todoist afgerond, zelfs als het een van je eigen taken is. Met **Ongedaan maken** open je die daar weer. Er wordt niets verwijderd in Todoist.
- De kopie verwijderd in Todoist: de bijbehorende to-do wordt gesloten met de status Niet nodig. Je kunt dat ongedaan maken met **Ongedaan maken**.
- Een taak naar een gedeeld project verplaatst of aan iemand anders gegeven: je Machine past de taak niet meer aan.
- Afgerond in Todoist: de bijbehorende to-do wordt hier gesloten, net als bij je eigen taken.

Als je meerdere taakapps hebt gekoppeld, zoals Todoist en Microsoft To Do of twee Todoist-accounts, krijgt elke app alle to-do's. Rond je een to-do af in één app, dan wordt die hier en in de andere apps gesloten.

Je kunt dit uitzetten via **Taken toevoegen en afronden** onder **Details**. Je taken blijven binnenkomen. Zet je dit weer aan, dan gaan alleen de to-do's die je vanaf dat moment kiest naar Todoist.

## Koppelen

1. Ga in het dashboard naar **Koppelingen**, **+ Toevoegen** en Todoist. Op de installatiepagina van een gehoste Machine op app.themachine.computer/setup ga je naar **Meer bronnen** en kies je Todoist. Koppel je Machine op je eigen computer eerst aan je account.
2. Klik op **Inloggen met Todoist** en geef toegang.
3. Terug in The Machine wordt de login meteen gecontroleerd en zie je je Todoist-account.

Je hoeft niet te kiezen tussen Werk en privé. Op de kaart staat **Werk en privé**.

## Plak een API-token

Klik onder **Of plak een API-token** op **Je token ophalen**. Todoist opent **Instellingen**, **Integraties** en **Ontwikkelaar**. Kopieer je API-token, plak het en klik op **Koppelen**. Op je eigen computer vraagt `assistant connect todoist` er ook om.

## De koppeling verwijderen

- Ga in het dashboard naar **Koppelingen**, open Todoist, kies **Details** en daarna **Ontkoppelen**. Wat al is binnengekomen, blijft staan en er verandert niets in Todoist. Je Machine vergeet de login.
- Op een gehoste Machine kun je ook op **Verwijderen** naast de koppeling op je installatiepagina klikken.

## Toegang intrekken in Todoist

Ga in Todoist naar **Instellingen**, **Integraties** en **Gekoppeld**, en verwijder daarna The Machine. Heb je een token geplakt, stel dan een nieuw token in onder **Ontwikkelaar**.
