---
title: Fleets
area: fleet
summary: Een Werk-Fleet voor je team, een Familie-Fleet voor thuis. Machines die elkaar helpen, volgens jouw deelregels.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: 7e96b4c09dbccb4b
---
Met een Fleet kan je Machine via The Machine Network samenwerken met de Machines van je team, familie of vrienden. Wat ze elkaar vertellen, is end-to-end versleuteld. Je Machine antwoordt alleen volgens jouw regels.

## Soorten Fleets

- **Werk-Fleet**: je team. Draag werk over, vraag wie iemand kent, laat mensen aan elkaar voorstellen en ontvang een teambrief.
- **Familie-Fleet**: maximaal 6 personen. Zie wanneer iedereen beschikbaar is, deel to-do's en plannen en stel vragen aan elkaars Machine. Gratis. Gehoste Machines in de Fleet hebben een gezinsprijs. Zie [Familie](family.md).
- **Vrienden**: iedereen op The Machine, één voor één. Gratis. Zie [Vrienden](friends.md).

## Het Fleet-tabblad

Je ziet dit tabblad zodra je lid bent van een Fleet. Er is een deelvenster voor elke Fleet, gevolgd door Vrienden, Network, Delen en Activiteit. Eigenaren en beheerders zien ook **Beheren**. Een Werk-Fleet die zijn Graph deelt, heeft ook **Wat gedeeld wordt**.

## Kosten, een Fleet verlaten en een Fleet starten

Onder de naam van elke Fleet laat **Wat het kost** zien hoeveel seats er zijn, wie voor je Machine betaalt en, voor de eigenaar, de kaart en facturen van de Fleet. Met **Deze Fleet verlaten** verlaat je de Fleet. Een eigenaar draagt de Fleet eerst over aan iemand anders. Met **Nog een Fleet starten** start je een nieuwe Fleet.

Elke optie opent die stap in je account. Als de prijs verandert, zie je eerst het bedrag dat je moet bevestigen. Op een zelf gehoste Machine openen ze je account in een nieuw tabblad, waar je inlogt.

Als je een Werk-Fleet verlaat, verwijdert je Machine de werkgegevens van dat bedrijf en de inzichten die hij daaruit heeft opgedaan. Inzichten die alleen gaan over hoe jij werkt en niets over het bedrijf noemen, worden 7 dagen bewaard onder **Van werk dat je hebt verlaten** bij Leren. Je kunt ze houden of verwijderen. Onzekere inzichten worden samen met de rest verwijderd.

## Stel vragen aan je Fleet

Vraag bijvoorbeeld ‘wie kent iemand bij Acme?’ via het Fleet-tabblad, of kies **De Fleet vragen** bij een organisatie in de [Graph](graph.md). De Machine van elk teamlid antwoordt volgens diens eigen deelregels en vraagt het eerst aan diegene als de regel dat voorschrijft.

Gebruik voor andere vragen **Vraag maar raak** in het deelvenster van je Werk-Fleet. Elk teamlid krijgt een conceptantwoord op basis van de eigen werkaccounts. Er wordt pas iets gedeeld als diegene het verstuurt. Het concept bevat alleen informatie waar diegene over heeft geschreven of vergaderd. Mail die alleen is binnengekomen, zoals een nieuwsbrief of een CC, wordt wel gevonden, maar levert geen concept op.

## Antwoorden die automatisch worden gegeven in een Werk-Fleet

In een standaard Werk-Fleet beantwoordt je Machine automatisch drie soorten vragen van teamleden: **wie iemand kent**, **meetingcontext** (‘wie is deze gast?’) en **wie gedeelde e-mails afhandelt**. Hij gebruikt alleen informatie die de [Team-Graph](team-graph.md) al met je team deelt, nooit privé-, persoonlijke of gevoelige gesprekken. Elk antwoord verschijnt in het Fleet-tabblad, onder **Activiteit**.

Wil je een soort antwoord uitschakelen, stel die dan in op **Nooit** onder **Delen**. Een regel die is ingesteld op **Vraag het me eerst**, werkt als **Altijd**. Als delen via de Team-Graph is uitgeschakeld, vraagt je Machine je eerst wie iemand kent en meetingcontext.

In voorzichtige Werk-Fleets, Vrienden-Fleets en Familie-Fleets vraagt je Machine het nog steeds eerst aan je. Voorstellen via warme introducties, overdrachten en gratis vragen gelden hun eigen regels.

## Inzichten van het team

Je Machine noteert hoe je team werkt, op basis van klantgesprekken die de Team-Graph al deelt. Dit gebeurt maximaal één keer per dag. Bijvoorbeeld: ‘Terugbetalingsverzoeken worden beantwoord vanuit de supportinbox met de terugbetalingssjabloon.’ Iedereen in de Fleet ziet ze in het deelvenster van je Werk-Fleet, onder **Inzichten van het team**. Elk inzicht wordt ook geregistreerd onder **Activiteit**. Er wordt niets eerst aan iemand gevraagd.

- Alleen gesprekken waaraan iemand uit je team heeft bijgedragen. Nooit privé-, persoonlijke of gevoelige gesprekken.
- Alleen informatie die voor meerdere klanten geldt: een proces, een tool, een schrijfstijl of wie wat afhandelt. Nooit iets over één klant, feedback over je eigen product of namen, adressen, nummers of citaten.
- Inzichten waarover je Machine twijfelt, worden weggelaten.

Je Machine gebruikt passende inzichten wanneer hij een werk-to-do voor dit bedrijf maakt. Je eigen feiten, regels en skills gaan voor. Persoonlijke to-do's gebruiken deze inzichten nooit. Bij een to-do die een inzicht gebruikt, staat dat erbij, bijvoorbeeld: ‘Teaminzicht gebruikt: terugbetalingen worden verstuurd vanuit de supportinbox.’ Tik daar op **Verwijderen** om het inzicht voor de hele Fleet te verwijderen.

Iedereen in de Fleet kan een inzicht **Verwijderen**. Het verdwijnt voor iedereen en wordt niet opnieuw aangemaakt. Schakel **Aanbieden om inzichten te delen** uit in Instellingen om dit te stoppen. Voorzichtige Werk-Fleets krijgen geen inzichten.

## Teambrief

Kies **Dagelijks** of **Wekelijks** voor **Teambrief** in het Fleet-tabblad, onder **Delen**. Je Machine vraagt dan de Machines van je teamleden om aantallen en datums. Wat je aandacht nodig heeft, komt bij Werk onder To-do's te staan: een klant die op een teamlid wacht, een bedrijf waar twee weken of langer niets is gebeurd, twee teamleden die dezelfde mensen mailen of een gedeelde meeting.

- Een to-do vermeldt op wie je wacht, sinds wanneer, wat diegene heeft gevraagd en wat er op het spel staat, bijvoorbeeld een open project. Is er niets specifieks te melden, dan blijft het een regel in de teambrief en wordt het geen to-do.
- Het bedrijf en de teamleden linken naar hun pagina's. **Details** laat zien wat ze hebben geschreven (tik erop om het te lezen), wat er op het spel staat, wie van het team contact heeft en wat hun meest recente gesprekken zijn. Alleen informatie die de [Team-Graph](team-graph.md) deelt.
- Staat wat ze hebben geschreven alleen in de mail van een teamlid, dan vermeldt de to-do wie je ernaar kunt vragen.
- Met **Het team vragen** stuur je ze een vooraf ingevulde vraag hierover. Hun antwoorden verschijnen bij de to-do.
- Met **Niet nodig** sluit je de to-do. De teambrief leert hiervan en toont hem alleen opnieuw als er iets nieuws is.
- Als iemand antwoordt of de to-do oppakt, wordt die automatisch gesloten. Een to-do over een bedrijf waarvoor je al een to-do hebt, wordt daaraan toegevoegd.

## Briefingverzoeken

Een teamlid dat de teambrief heeft ingeschakeld, vraagt je Machine elke ochtend om aantallen en datums. In een Werk-Fleet antwoordt je Machine automatisch, met alleen informatie die de [Team-Graph](team-graph.md) al deelt. Als delen via de Team-Graph is uitgeschakeld, antwoordt hij niet. Elk antwoord verschijnt in het Fleet-tabblad, onder **Activiteit**, nooit als to-do of melding.

Schakel **Mijn briefingfeiten delen met het team** uit in het Fleet-tabblad, onder **Delen**, om dit te stoppen. In de teambrief staat dan dat je niet hebt geantwoord.

In een voorzichtige Fleet staan verzoeken in het Fleet-tabblad onder **Briefingverzoeken**. Kies **Eén keer delen**, **Altijd delen**, **Weigeren** of **Nooit**. Er wordt niets gedeeld voordat je een keuze maakt. Verzoeken waarop je niet reageert, verlopen.

## Team-Graph

In een Werk-Fleet wordt klantwerk met je team gedeeld nadat je het hebt gecontroleerd. Zie [Team-Graph](team-graph.md).

## Gedeelde koppelingen

Een eigenaar of beheerder kan Stripe of Intercom één keer koppelen en delen met het team, via **Gedeelde koppelingen** in het Fleet-tabblad. Teamleden kunnen de koppeling bekijken, maar niet wijzigen. Ze zien ook wie hem heeft gedeeld. Alleen beheerders kunnen de koppeling wijzigen of stoppen met delen. Zie [Stripe](stripe.md) en [Intercom](intercom.md).

## Wat je Machine beantwoordt

Stel dit per Fleet in via het deelvenster Delen. Zie [Deelregels](sharing-rules.md). In **Instellingen** vind je een snelkoppeling: **Fleet-regels**.

## Inloggen met je bedrijfsaccount

Laat teamleden deelnemen met hun bedrijfsaccount. In een gehoste Werk-Fleet kan een eigenaar of beheerder die is ingelogd met Google Workspace of Microsoft 365 **Inloggen met bedrijfsaccount** inschakelen op de accountpagina.

Teamleden die inloggen met dat bedrijfsdomein zien **Vragen om deel te nemen**. Een eigenaar of beheerder moet elk verzoek **Goedkeuren**. Persoonlijke Gmail- en Outlook.com-accounts tellen niet mee.

Als je iemand uit de Fleet verwijdert, wordt diegene overal uitgelogd.

Zie [Abonnementen en facturatie](plans-and-billing.md) en [Vrienden en het Network](friends.md) om lid te worden van een Fleet, er een te starten of een Machine op je eigen computer te koppelen.

## Voor eigenaren en beheerders

**Beheren** in het Fleet-tabblad toont elke Fleet die je beheert, met de leden, hun rollen en de uitnodigingen. Op een gehoste Machine kun je daar mensen uitnodigen, rollen wijzigen, mensen verwijderen en verzoeken om deel te nemen beantwoorden. Als een wijziging invloed heeft op de prijs, wordt eerst je account geopend zodat je de wijziging kunt bevestigen. Op een zelf gehoste Machine zie je wie er lid is, met een link naar de instellingen van die Fleet in je account. Daar beheer je de leden en uitnodigingen.

**Fleet-instellingen**, onder de naam van elke Fleet in het deelvenster en in Beheren, opent de instellingen van die Fleet in je account. Je vindt er gedeelde koppelingen, beveiliging, inloggen met een bedrijfsaccount, welke Machine antwoordt en deze twee onderdelen:

- **Onlangs verwijderd**: iedereen die is verwijderd of is vertrokken. ‘Verwijderd, bevestigd’ betekent dat de Machine van die persoon de werkgegevens heeft verwijderd en diegene overal is uitgelogd. Tot die tijd staat er **In behandeling**, met de reden.
- **Activiteit**: wie wat heeft gedaan en wanneer, zoals uitnodigingen, lidmaatschappen, verwijderingen, rollen, gehoste Machines, facturering, gedeelde koppelingen en goedkeuringen. Ook elke keer dat ons supportteam het Machine-rapport of de logboeken van een lid heeft bekeken. Nooit de inhoud van berichten. Met **CSV downloaden** exporteer je de gegevens. Ze worden 12 maanden bewaard.

**Eerst toestemming vragen voordat de Machine van een lid wordt gestart**, voor de eigenaar: als dit is ingeschakeld, wacht de Machine van een nieuw lid op je toestemming, ook in een gratis Fleet. Als het is uitgeschakeld, start de Machine meteen in een gratis Fleet en krijg je een melding. Voor een Machine die geld kost, moet je het bedrag altijd eerst bevestigen.

Na **Stoppen met delen** staat bij een gedeelde koppeling ‘Verwijderd, bevestigd’ zodra geen enkele Machine er nog toegang toe heeft.
