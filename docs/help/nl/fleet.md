---
title: Fleets
area: fleet
summary: Een Werk-Fleet voor je team, een Familie-Fleet voor thuis. Machines die elkaar helpen, volgens jouw deelregels.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: c8c567c70df23b40
---
Met een Fleet kan je Machine samenwerken met de Machines van je team, familie of vrienden via The Machine Network. Alles wat ze elkaar vertellen, is end-to-end versleuteld. Je Machine antwoordt alleen volgens jouw regels.

## Soorten Fleets

- **Werk-Fleet**: je team. Draag werk over, vraag wie iemand kent, krijg introducties en ontvang een teambrief.
- **Familie-Fleet**: voor maximaal 6 mensen. Gedeelde to-do's en plannen, en vragen aan elkaars Machine wanneer iedereen tijd heeft. Gratis; voor gehoste Machines geldt een familieprijs. Bekijk [Familie](family.md).
- **Vrienden**: iedereen op The Machine, één voor één. Gratis. Bekijk [Vrienden](friends.md).

## Het Fleet-tabblad

Het verschijnt zodra je deelneemt aan een Fleet. Je ziet een paneel voor elke Fleet, gevolgd door Vrienden, Network, Delen en Activiteit. Eigenaren en admins zien ook **Beheren**. Een Werk-Fleet die zijn Graph deelt, heeft ook **Wat gedeeld wordt**.

## Wat het kost, een Fleet verlaten en een Fleet starten

Onder de naam van elke Fleet toont **Wat het kost** de beschikbare plekken, wie voor je Machine betaalt en, voor de eigenaar, de betaalkaart en facturen van de Fleet. Met **Deze Fleet verlaten** verlaat je de Fleet. Een eigenaar draagt de Fleet eerst over aan iemand anders. Met **Nog een Fleet starten** start je een nieuwe Fleet.

Elke optie opent het betreffende onderdeel van je account. Als de prijs verandert, zie je eerst het bedrag dat je moet bevestigen. Op een zelfgehoste Machine openen ze je account in een nieuw tabblad, waar je inlogt.

Als je een Werk-Fleet verlaat, verwijdert je Machine de werkgegevens van dat bedrijf en de inzichten die het daaruit heeft opgedaan. Inzichten die alleen gaan over hoe je werkt en niets over het bedrijf noemen, blijven 7 dagen staan onder **Van werk dat je hebt verlaten** bij Inzichten. Je kunt ze houden of verwijderen. Twijfelgevallen worden samen met de rest verwijderd.

## Je Fleet vragen stellen

Vraag "wie kent iemand bij Acme?" via het Fleet-tabblad, of gebruik **De Fleet vragen** bij een organisatie in de [Graph](graph.md). De Machine van elke teamgenoot antwoordt volgens diens eigen deelregels en vraagt het eerst aan diegene als de regel dat voorschrijft.

Gebruik voor andere vragen **Vraag maar raak** in het paneel van je Werk-Fleet. Elke teamgenoot krijgt een conceptantwoord op basis van diens eigen werkaccounts. Er komt pas iets terug als diegene het verstuurt. Het concept telt alleen mee wat diegene heeft geschreven of besproken tijdens meetings. Mail die alleen is binnengekomen, zoals een nieuwsbrief of een cc, wordt wel gevonden, maar levert geen concept op.

## Automatische antwoorden in een Werk-Fleet

In een Standaard-Werk-Fleet beantwoordt je Machine zelf drie soorten vragen van teamgenoten: **wie iemand kent**, **meetingcontext** ("wie is deze gast?") en **wie gedeelde e-mails afhandelt**. Je Machine gebruikt alleen wat de [Team-Graph](team-graph.md) al met je team deelt, nooit privé-, persoonlijke of gevoelige gesprekken. Elk antwoord verschijnt in het Fleet-tabblad, onder **Activiteit**.

Wil je dit voor een vraagtype stoppen, stel het dan in op **Nooit** onder **Delen**. Een regel die is opgeslagen als **Vraag het me eerst** werkt als **Altijd**, behalve na een herstel waarbij geen logboek beschikbaar is dat je Machine kan vertrouwen. In dat geval blijft de instelling **Vraag het me eerst** totdat je de inhoud onder **Back-up** **Houden** of **Terugzetten** hebt gekozen. Als delen via Team Graph uitstaat, vraagt je Machine je eerst wie iemand kent en meetingcontext.

In Voorzichtige Werk-Fleets, Vrienden- en Familie-Fleets vraagt je Machine het nog steeds eerst aan jou. Voor warme introducties, overdrachten en gratis vragen gelden hun eigen regels.

## Inzichten van het team

Je Machine legt vast hoe je team werkt, op basis van klantgesprekken die de Team Graph al deelt, maximaal één keer per dag. Bijvoorbeeld: "Verzoeken om terugbetaling worden beantwoord vanuit de supportinbox met de terugbetalingssjabloon." Iedereen in de Fleet kan ze zien in het paneel van je Werk-Fleet, onder **Inzichten van het team**. Elk inzicht wordt ook vastgelegd onder **Activiteit**. Er wordt niets eerst aan iemand gevraagd.

- Alleen gesprekken waaraan iemand uit je team heeft bijgedragen. Nooit privé-, persoonlijke of gevoelige gesprekken.
- Alleen wat voor meerdere klanten geldt: een proces, een tool, een schrijfstijl of wie wat afhandelt. Nooit iets over één klant, nooit feedback op je eigen product en nooit namen, adressen, nummers of citaten.
- Inzichten waarover je Machine twijfelt, worden weggelaten.

Je Machine gebruikt passende inzichten wanneer hij een Werk-to-do voor dit bedrijf voorbereidt. Je eigen feiten, regels en skills gaan voor, en persoonlijke to-do's maken er nooit gebruik van. Bij een to-do die een inzicht gebruikt, staat dat erbij, bijvoorbeeld: "Team inzicht gebruikt: terugbetalingen worden vanuit de supportinbox verstuurd." Tik daar op **Verwijderen** om het inzicht voor de hele Fleet te verwijderen.

Iedereen in de Fleet kan een inzicht **Verwijderen**. Het verdwijnt dan voor iedereen en wordt niet opnieuw aangemaakt. Wil je dit stoppen, schakel dan **Aanbieden om inzichten te delen** uit via Instellingen, Beveiliging. In Voorzichtige Werk-Fleets worden geen inzichten gedeeld.

## Teambrief

Kies **Dagelijks** of **Wekelijks** voor **Teambrief** in het Fleet-tabblad, onder **Delen**. Je Machine vraagt dan de Machines van je teamgenoten om aantallen en datums. Wat je aandacht nodig heeft, verschijnt onder Werk bij To-do's: een klant die op een teamgenoot wacht, een bedrijf waar al twee weken of langer niets is gebeurd, twee mensen uit je team die dezelfde personen schrijven, of een gedeelde meeting.

- In een to-do staat op wie iets wacht, sinds wanneer, wat diegene heeft gevraagd en wat er op het spel staat, zoals een openstaand project. Als er niets specifieks te melden is, blijft het een regel in de briefing en wordt het geen to-do.
- Het bedrijf en de teamgenoten linken naar hun pagina's. **Details** toont wat ze hebben geschreven (tik erop om het te lezen), wat er op het spel staat, wie uit het team contact heeft en hun meest recente gesprekken. Je ziet alleen wat de [Team-Graph](team-graph.md) deelt.
- Staat wat ze hebben geschreven alleen in de mail van een teamgenoot, dan staat in de to-do aan wie je het kunt vragen.
- Met **Het team vragen** stuur je er een vooraf ingevulde vraag over. De antwoorden verschijnen bij de to-do.
- Met **Niet nodig** sluit je de to-do en leert de briefing daarvan. De to-do verschijnt alleen opnieuw als er iets nieuws is.
- Zodra iemand antwoordt of de to-do oppakt, wordt die automatisch gesloten. Een to-do over een bedrijf waarvoor je al een to-do hebt, wordt daaraan toegevoegd.

## Briefingverzoeken

Elke ochtend vraagt een teamgenoot met een ingeschakelde teambrief je Machine om aantallen en datums. In een Werk-Fleet antwoordt je Machine automatisch met alleen wat de [Team-Graph](team-graph.md) al deelt. Er wordt niets gedeeld als delen via Team Graph uitstaat. Elk antwoord verschijnt in het Fleet-tabblad, onder **Activiteit**, nooit als to-do of melding.

Wil je dit stoppen, schakel dan **Mijn briefingfeiten delen met het team** uit in het Fleet-tabblad, onder **Delen**. Je wordt dan in hun briefing vermeld als iemand die niet heeft geantwoord.

In een Voorzichtige Fleet verschijnen verzoeken in het Fleet-tabblad onder **Briefingverzoeken**. Kies **Eén keer delen**, **Altijd delen**, **Weigeren** of **Nooit**. Er wordt niets gedeeld voordat je een keuze maakt. Verzoeken waarop je niet reageert, verlopen.

## Team Graph

In een Werk-Fleet wordt klantwerk gedeeld met je team nadat je het hebt gecontroleerd. Bekijk [Team-Graph](team-graph.md).

## Gedeelde koppelingen

Een eigenaar of admin kan Stripe of Intercom eenmalig koppelen en delen met het team via **Gedeelde koppelingen** in het Fleet-tabblad. Teamgenoten kunnen de koppeling bekijken, maar niet wijzigen, en zien wie hem heeft gedeeld. Alleen admins kunnen de koppeling wijzigen of het delen stoppen. Bekijk [Stripe](stripe.md) en [Intercom](intercom.md).

## Wat je Machine deelt

Stel dit per Fleet in via het paneel Delen. Bekijk [Deelregels](sharing-rules.md). **Instellingen** bevat een snelkoppeling: **Fleet-regels**.

## Inloggen met je bedrijfsaccount

Laat teamgenoten deelnemen met hun bedrijfsaccount. In een gehoste Werk-Fleet kan een eigenaar of admin die is ingelogd met Google Workspace of Microsoft 365 **Inloggen met bedrijfsaccount** inschakelen op de accountpagina.

Teamgenoten die inloggen met dat bedrijfsdomein zien **Deelnemen aanvragen**. Een eigenaar of admin moet elke aanvraag **Goedkeuren**. Persoonlijke Gmail- en Outlook.com-accounts tellen nooit mee.

Als je iemand uit de Fleet verwijdert, wordt diegene overal uitgelogd.

Bekijk [Abonnementen en facturatie](plans-and-billing.md) en [Vrienden en het Network](friends.md) om deel te nemen aan een Fleet, er een te starten of een Machine op je eigen computer te koppelen.

## Voor eigenaren en admins

**Beheren** in het Fleet-tabblad toont elke Fleet die je beheert: de deelnemers, hun rollen en de uitnodigingen. Op een gehoste Machine kun je daar mensen uitnodigen, rollen wijzigen, mensen verwijderen en verzoeken om deel te nemen afhandelen. Als een wijziging invloed heeft op de prijs, wordt eerst je account geopend om de wijziging te bevestigen. Op een zelfgehoste Machine zie je wie er deelneemt, met een link naar de instellingen van die Fleet in je account. Daar beheer je de deelnemers en uitnodigingen.

**Fleet-instellingen**, onder de naam van elke Fleet in het Fleet-paneel en in Beheren, opent de instellingen van die Fleet in je account. Daar vind je gedeelde koppelingen, beveiliging, inloggen met je bedrijfsaccount, welke Machine antwoordt en deze twee onderdelen:

- **Onlangs verwijderd**: iedereen die is verwijderd of de Fleet heeft verlaten. "Verwijderd, bevestigd" betekent dat hun Machine de werkgegevens heeft verwijderd en dat ze overal zijn uitgelogd. Tot die tijd staat er **In afwachting** met de reden.
- **Activiteit**: wie wat heeft gedaan en wanneer, zoals uitnodigingen, deelname, verwijderingen, rollen, gehoste Machines, facturering, gedeelde koppelingen en goedkeuringen. Ook elke keer dat ons supportteam het rapport of de logboeken van een lid heeft gelezen. Nooit de inhoud van berichten. Met **CSV downloaden** exporteer je de gegevens. Ze worden 12 maanden bewaard.

**Eerst aan mij vragen voordat de Machine van een lid wordt gestart**, voor de eigenaar: staat dit aan, dan wacht de Machine van een nieuw lid op jouw toestemming, ook in een gratis Fleet. Staat het uit, dan wordt de Machine in een gratis Fleet meteen gestart en krijg je een melding. Voor een Machine waarvoor betaald moet worden, moet je het bedrag altijd eerst bevestigen.

Na **Stoppen met delen** krijgt een gedeelde koppeling de status "Verwijderd, bevestigd" zodra geen enkele Machine er nog toegang toe heeft.
