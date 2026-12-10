---
title: Todoist
area: connections
summary: Je Todoist-taken die nu belangrijk zijn, worden to-do's. Je to-do's verschijnen ook in Todoist. Rond je iets af in de ene app, dan is het in beide apps afgerond.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: c76253a3d285f53b
---
## Wat The Machine leest

Je eigen taken in Todoist. Een taak wordt een to-do als die nu belangrijk is:

- De deadline is vandaag of viel in de afgelopen twee weken.
- De taak is in de afgelopen week toegevoegd.

De rest van je lijst blijft op de achtergrond. Die helpt bij het beantwoorden van vragen en het aanvullen van je [Graph](graph.md), maar wordt geen to-do. Een taak wordt een to-do zodra de deadline aanbreekt.

De titel en deadline blijven zoals jij ze hebt ingesteld. The Machine vult de rest aan, net als bij elke to-do die je toevoegt.

Gedeelde projecten blijven buiten beeld. Dat geldt ook voor taken die iemand anders heeft toegevoegd of aan jou heeft toegewezen.

Todoist bevat zowel werk- als privétaken. Daarom wordt elke taak ingedeeld bij Werk of privé, afhankelijk van waar die over gaat, net als een to-do die je zelf toevoegt. Een taak die je in **Work - The Machine** of **Personal - The Machine** zet, komt in die categorie terecht. Verplaats je de taak naar de andere categorie, dan verhuist de to-do mee. Todoist wordt nooit gedeeld met een Werk-Fleet.

## Afgerond in beide apps

- Afgerond in Todoist: de to-do wordt automatisch gesloten. Met **Ongedaan maken** open je die weer. Als je een terugkerende taak daar afrondt, wordt de to-do voor die keer gesloten. Verplaats je de taak naar een andere dag, dan verhuist de to-do mee.
- Heropend in Todoist: de to-do wordt ook weer geopend.
- Nieuwe titel of deadline in Todoist: die wordt overgenomen door de to-do.
- Verplaatst naar een latere dag in Todoist: de to-do wordt tot die dag gesnoozed. Verplaats je de taak naar vandaag of eerder, dan komt een gesnoozede to-do terug. Een to-do met Later versturen behoudt het tijdstip.
- Verwijderd in Todoist: de to-do blijft hier staan, maar is niet meer gekoppeld aan de taak.

## Je to-do's in Todoist

Je open to-do's verschijnen ook in Todoist, inclusief gesnoozede to-do's en to-do's die wachten. Ze worden weergegeven met hun titel en deadline: privéto-do's in een project met de naam **Personal - The Machine**, werkto-do's in **Work - The Machine**. Je kunt deze projecten hernoemen. Een to-do waarvan de categorie nog niet duidelijk is, komt in Werk terecht. Zodra de categorie bekend is, wordt die verplaatst.

Met het gratis Todoist-abonnement gaan to-do's naar je Inbox als er geen ruimte is voor een extra project. Dat gebeurt ook als je het project deelt. Elke to-do heeft in de beschrijving één link naar **Openen in The Machine**. Een kopie die je zonder die link maakt, krijgt het label **machine**.

Als je een to-do snoozet, blijft de kopie open en wordt die verplaatst naar de dag waarop de to-do terugkomt. Als de to-do op anderen wacht, wordt de kopie verplaatst naar het moment waarop het tijd is om weer contact op te nemen. De oorspronkelijke deadline blijft in The Machine staan en wordt ook ingevuld in het deadlineveld van Todoist Pro en Business, tenzij je daar al een deadline hebt ingesteld.

In elk project maakt je Machine drie secties aan, in dezelfde volgorde als je to-do's in The Machine: **Wacht op jou** bovenaan, gevolgd door **Wacht op anderen** en **Later** (gesnoozed), elk met de datum waarop de to-do terugkomt. Deze secties worden één keer aangemaakt en nooit verwijderd. Je eigen secties blijven ongewijzigd. Verplaats je een kopie naar een andere plek, dan blijft die daar staan totdat de to-do naar een andere sectie verhuist.

Een to-do die afgerond lijkt, wordt afgevinkt in Todoist en gaat weer open als die terugkomt. Een nieuwe titel die je hier instelt, wordt ook overgenomen door de kopie, tenzij je de titel sindsdien in Todoist hebt gewijzigd. In dat geval blijft jouw titel in Todoist staan.

De berichten van de to-do blijven hier staan. Een project met de naam **The Machine** dat al bestond, wordt **Work - The Machine**, inclusief de taken.

- Verplaats je een kopie in Todoist naar een latere dag, dan wordt de to-do tot die dag gesnoozed. De deadline blijft staan.
- Rond je een taak hier af of markeer je die als Niet nodig, dan wordt de taak ook afgerond in Todoist, zelfs als het een van je eigen taken is. Met **Ongedaan maken** open je die daar weer. Er wordt niets verwijderd in Todoist.
- Verwijder je de kopie in Todoist, dan wordt de to-do gesloten als Niet nodig. Je kunt dit ongedaan maken met **Ongedaan maken**.
- Verplaats je een taak naar een gedeeld project of wijs je die aan iemand anders toe, dan past je Machine de taak niet meer aan.
- Rond je een taak af in Todoist, dan wordt de to-do hier ook gesloten, net als bij je eigen taken.

Als er meerdere taakapps zijn gekoppeld, zoals Todoist en Microsoft To Do of twee Todoist-accounts, krijgt elke app alle to-do's. Rond je een taak af in één app, dan wordt de to-do hier gesloten en ook de kopieën in de andere apps.

Je kunt dit uitschakelen met **Taken toevoegen en afronden** onder **Details**. Je taken blijven binnenkomen. Schakel je dit later weer in, dan gaan alleen de to-do's die je vanaf dat moment kiest naar Todoist.

## Koppelen

1. Ga in het dashboard naar **Koppelingen**, **+ Toevoegen** en Todoist. Of ga op de installatiepagina van een gehoste Machine naar app.themachine.computer/setup en kies **Meer bronnen** en Todoist. Koppel op je eigen computer eerst je account.
2. Druk op **Inloggen met Todoist** en geef toegang.
3. Ga terug naar The Machine. Die controleert meteen of je bent ingelogd en toont je Todoist-account.

Er wordt niet gevraagd of het om Werk of privé gaat. Op de kaart staat **Werk en privé**.

## Plak een API-token

Druk onder **Of plak een API-token** op **Je token ophalen**. Todoist opent **Instellingen**, **Integraties** en **Ontwikkelaar**. Kopieer je API-token, plak het en druk op **Koppelen**. Op je eigen computer vraagt `assistant connect todoist` er ook om.

## Ontkoppelen

- Ga in het dashboard naar **Koppelingen**, open Todoist en kies **Details** en **Ontkoppelen**. Alles wat al is binnengekomen, blijft staan en er verandert niets in Todoist. Je Machine vergeet je login.
- Op een gehoste Machine kun je ook op **Verwijderen** naast Todoist op je installatiepagina drukken.

## Toegang intrekken in Todoist

Ga in Todoist naar **Instellingen**, **Integraties** en **Gekoppeld** en verwijder The Machine. Heb je een token geplakt? Stel het opnieuw in onder **Ontwikkelaar**.
