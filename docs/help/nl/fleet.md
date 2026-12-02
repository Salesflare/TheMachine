---
title: Fleets
area: fleet
summary: Een Werk-Fleet voor je team, een Familie-Fleet voor thuis. Machines die elkaar helpen, volgens jouw deelregels.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: c4daf06cbaa88e9d
---
Met een Fleet kan je Machine samenwerken met de Machines van je team, familie of vrienden via The Machine Network. Alles wat ze elkaar vertellen, is end-to-end versleuteld. Je Machine antwoordt alleen volgens jouw regels.

## Soorten Fleet

- **Werk-Fleet**: je team. Draag werk over, vraag wie iemand kent, vraag om introducties en ontvang een teambriefing.
- **Familie-Fleet**: maximaal 6 personen. Deel to-do's en plannen als iedereen tijd heeft en stel vragen aan elkaars Machine. Gratis; voor gehoste Machines geldt een familietarief. Bekijk [Familie](family.md).
- **Vrienden**: iedereen op The Machine, één voor één. Gratis. Bekijk [Vrienden](friends.md).

## Het Fleet-tabblad

Dit tabblad verschijnt zodra je lid bent van een Fleet. Je ziet een deelvenster voor elke Fleet, gevolgd door Vrienden, Network, Delen en Activiteit. Eigenaren en beheerders zien ook **Beheren**. Een Werk-Fleet die zijn Graph deelt, heeft ook **Wat gedeeld wordt**.

## Kosten, een Fleet verlaten en een Fleet starten

Onder de naam van elke Fleet laat **Wat het kost** zien hoeveel plaatsen er zijn, wie voor je Machine betaalt en, voor de eigenaar, welke kaart en facturen bij de Fleet horen. Met **Deze Fleet verlaten** verlaat je de Fleet. Een eigenaar draagt het eigenaarschap eerst aan iemand anders over. Met **Nog een Fleet starten** start je een nieuwe Fleet.

Elk van deze opties opent de betreffende stap in je account. Als de prijs verandert, zie je eerst het bedrag dat je moet bevestigen. Op een zelfgehoste Machine openen ze je account in een nieuw tabblad, waar je inlogt.

Als je een Werk-Fleet verlaat, verwijdert je Machine de werkgegevens van dat bedrijf en wat hij daarvan heeft geleerd. Inzichten die alleen gaan over hoe je werkt en niets over het bedrijf noemen, staan 7 dagen onder **Van werk dat je hebt verlaten** bij Leren. Je kunt ze houden of verwijderen. Onzekere inzichten worden samen met de rest verwijderd.

## Je Fleet vragen

Vraag 'wie kent iemand bij Acme?' op het Fleet-tabblad, of kies **De Fleet vragen** bij een organisatie in de [Graph](graph.md). De Machine van elk teamlid antwoordt volgens diens eigen deelregels en vraagt het teamlid eerst als de regel dat voorschrijft.

Gebruik voor alle andere vragen **Vraag maar raak** in het deelvenster van je Werk-Fleet. Elk teamlid krijgt een conceptantwoord op basis van diens eigen werkaccounts. Er wordt niets gedeeld voordat het teamlid het verstuurt. Het concept telt alleen mee wat het teamlid zelf heeft geschreven of besproken tijdens meetings. Mail die alleen is binnengekomen, zoals een nieuwsbrief of een cc, verschijnt wel als gevonden, maar levert geen concept op.

## Automatische antwoorden in een Werk-Fleet

In een Standaard-Werk-Fleet beantwoordt je Machine drie soorten vragen van teamleden automatisch: **wie iemand kent**, **meetingcontext** ('wie is deze gast?') en **wie gedeelde e-mails afhandelt**. Hij gebruikt alleen wat de [Team-Graph](team-graph.md) al met je team deelt, nooit privé-, persoonlijke of gevoelige gesprekken. Elk antwoord verschijnt op het Fleet-tabblad onder **Activiteit**.

Wil je dit voor een vraagtype stopzetten, stel het dan in op **Nooit** onder **Delen**. Een regel die is ingesteld op **Vraag het me eerst** werkt als **Altijd**, behalve na een herstel dat je zonder een journal hebt gekozen uit te voeren dat de Machine kan vertrouwen. In dat geval blijft de regel op **Vraag het me eerst** staan totdat je de inhoud onder **Back-up** **Houden** of **Terugzetten** hebt gekozen. Zolang het delen van de Team-Graph uitstaat, vraagt je Machine je eerst wie iemand kent en meetingcontext.

Voorzichtige Werk-Fleets, Vrienden en Familie vragen het altijd eerst. Voor warme introducties, overdrachten en gratis vragen gelden hun eigen regels.

## Inzichten van het team

Je Machine legt maximaal één keer per dag vast hoe je team werkt, op basis van klantgesprekken die de Team-Graph al deelt. Bijvoorbeeld: 'Verzoeken om geld terug te krijgen, worden beantwoord vanuit de supportinbox met het sjabloon voor terugbetalingen.' Iedereen in de Fleet ziet deze inzichten in het deelvenster van je Werk-Fleet onder **Inzichten van het team**. Elk inzicht wordt ook vastgelegd onder **Activiteit**. Er wordt niemand eerst om toestemming gevraagd.

- Alleen gesprekken waarin iemand van je team zelf iets heeft geschreven. Nooit privé-, persoonlijke of gevoelige gesprekken.
- Alleen informatie die bij meerdere klanten terugkomt: een proces, een tool, een schrijfstijl of wie wat afhandelt. Nooit iets over één klant, feedback over je eigen product, namen, adressen, nummers of citaten.
- Inzichten waar je Machine niet zeker van is, worden weggelaten.

Je Machine gebruikt passende inzichten wanneer hij een Werk-to-do voor dit bedrijf maakt. Je eigen feiten, regels en skills gaan voor. Persoonlijke to-do's gebruiken deze inzichten nooit. Bij een to-do die een inzicht gebruikt, staat dat erbij, bijvoorbeeld: 'Een inzicht van het team gebruikt: terugbetalingen worden verstuurd vanuit de supportinbox.' Tik daar op **Verwijderen** om het inzicht voor de hele Fleet te verwijderen.

Iedereen in de Fleet kan een inzicht **Verwijderen**. Het is dan voor iedereen weg en wordt niet opnieuw aangemaakt. Wil je dit voorkomen, schakel dan **Aanbieden om inzichten te delen** uit onder Instellingen, Beveiliging. Voorzichtige Werk-Fleets krijgen geen inzichten.

## Teambriefing

Kies **Dagelijks** of **Wekelijks** voor **Teambriefing** op het Fleet-tabblad onder **Delen**. Je Machine vraagt dan de Machines van je teamgenoten om aantallen en datums. Wat aandacht nodig heeft, verschijnt bij To-do's onder Werk: een klant die op een teamgenoot wacht, een bedrijf waar al minstens twee weken niets is gebeurd, twee teamleden die dezelfde mensen mailen of een gedeelde meeting.

- In een to-do staat op wie er wordt gewacht, sinds wanneer, wat die persoon heeft gevraagd en wat er op het spel staat, zoals een lopend project. Als er niets specifieks te melden is, blijft het onderwerp een regel in de briefing en wordt het geen to-do.
- Het bedrijf en de teamgenoten linken naar hun pagina's. **Details** toont wat ze hebben geschreven (tik erop om het te lezen), wat er op het spel staat, met wie uit het team ze contact hebben en hun recentste gesprekken. Alleen informatie die de [Team-Graph](team-graph.md) deelt, wordt getoond.
- Staat wat ze hebben geschreven alleen in de mail van een teamgenoot, dan staat in de to-do wie je ernaar kunt vragen.
- Met **Het team vragen** stuur je er een vooraf ingevulde vraag over. De antwoorden verschijnen bij de to-do.
- Met **Niet nodig** sluit je de to-do af en leert de briefing ervan. De to-do komt alleen terug als er iets nieuws is.
- Als iemand antwoordt of de taak oppakt, wordt de to-do automatisch gesloten. Een to-do over een bedrijf waarvoor je al een to-do hebt, wordt daaraan toegevoegd.

## Briefingverzoeken

Een teamgenoot met de teambriefing ingeschakeld vraagt je Machine elke ochtend om aantallen en datums. In een Werk-Fleet antwoordt je Machine automatisch met alleen wat de [Team-Graph](team-graph.md) al deelt. Zolang het delen van de Team-Graph uitstaat, antwoordt hij niet. Elk antwoord verschijnt op het Fleet-tabblad onder **Activiteit**, nooit als to-do of melding.

Je kunt dit stopzetten door **Mijn briefingfeiten delen met het team** uit te schakelen op het Fleet-tabblad onder **Delen**. In de briefing van je teamgenoten staat dan dat je niet hebt geantwoord.

In een Voorzichtige Fleet staan verzoeken op je te wachten op het Fleet-tabblad onder **Briefingverzoeken**: **Eén keer delen**, **Altijd delen**, **Weigeren** of **Nooit**. Er wordt niets gedeeld voordat je een keuze maakt. Verzoeken waarop je niet reageert, verlopen.

## Team-Graph

In een Werk-Fleet wordt klantwerk met je team gedeeld nadat je het hebt bekeken. Bekijk [Team-Graph](team-graph.md).

## Gedeelde koppelingen

Een eigenaar of beheerder kan Stripe of Intercom eenmalig koppelen en de koppeling delen met het team via **Gedeelde koppelingen** op het Fleet-tabblad. Teamgenoten kunnen de gegevens lezen, maar niet wijzigen. Ze zien ook wie de koppeling heeft gedeeld. Alleen beheerders kunnen de koppeling wijzigen of stopzetten. Bekijk [Stripe](stripe.md) en [Intercom](intercom.md).

## Wat je Machine beantwoordt

Stel dit per Fleet in via het deelvenster Delen. Bekijk [Deelregels](sharing-rules.md). **Instellingen** bevat een snelkoppeling: **Fleet-regels**.

## Inloggen met je bedrijfsaccount

Laat teamgenoten deelnemen met hun bedrijfsaccount. In een gehoste Werk-Fleet kan een eigenaar of beheerder die is ingelogd met Google Workspace of Microsoft 365 **Inloggen met bedrijfsaccount** inschakelen op de accountpagina.

Teamgenoten die inloggen met dat bedrijfsdomein zien **Vragen om lid te worden**. Een eigenaar of beheerder moet elke aanvraag **Goedkeuren**. Persoonlijke Gmail- en Outlook.com-accounts tellen nooit mee.

Als je iemand uit de Fleet verwijdert, wordt diegene overal uitgelogd.

Bekijk [Abonnementen en facturatie](plans-and-billing.md) en [Vrienden en het Network](friends.md) als je lid wilt worden van een Fleet, er een wilt starten of een Machine op je eigen computer wilt koppelen.

## Voor eigenaren en beheerders

**Beheren** op het Fleet-tabblad toont elke Fleet die je beheert, met de leden, hun rollen en de uitnodigingen. Op een gehoste Machine kun je daar mensen uitnodigen, rollen wijzigen, mensen verwijderen en verzoeken om lid te worden beantwoorden. Als een wijziging invloed heeft op de prijs, wordt eerst je account geopend om de wijziging te bevestigen. Op een zelfgehoste Machine zie je wie lid is, met een link naar de instellingen van die Fleet in je account. Daar beheer je de leden en uitnodigingen.

**Fleet-instellingen** staat onder de naam van elke Fleet in het deelvenster en in Beheren. Hiermee open je de instellingen van die Fleet in je account: gedeelde koppelingen, beveiliging, inloggen met een bedrijfsaccount, welke Machine antwoordt en deze twee onderdelen:

- **Recent verwijderd**: iedereen die is verwijderd of de Fleet heeft verlaten. 'Verwijderd, bevestigd' betekent dat hun Machine de werkgegevens heeft verwijderd en dat ze overal zijn uitgelogd. Tot dat moment staat er **In afwachting** met de reden.
- **Activiteit**: wie wat heeft gedaan en wanneer: uitnodigingen, lidmaatschappen, verwijderingen, rollen, gehoste Machines, facturering, gedeelde koppelingen en goedkeuringen. Ook elke keer dat ons supportteam het Machine-rapport of de logboeken van een lid heeft gelezen. Nooit de inhoud van berichten. Met **CSV downloaden** exporteer je de gegevens. Ze worden 12 maanden bewaard.

**Eerst toestemming vragen voordat de Machine van een lid wordt gestart** is een instelling voor de eigenaar. Staat deze aan, dan wacht de Machine van een nieuw lid op je goedkeuring, ook in een gratis Fleet. Staat deze uit, dan start de Machine in een gratis Fleet meteen en krijg je een melding. Voor een Machine waarvoor betaald moet worden, moet je altijd eerst het bedrag bevestigen.

Na **Stoppen met delen** staat bij een gedeelde koppeling 'Verwijderd, bevestigd' zodra geen enkele Machine er nog toegang toe heeft.
