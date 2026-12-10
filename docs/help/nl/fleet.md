---
title: Fleets
area: fleet
summary: Een Werk-Fleet voor je team, een Familie-Fleet voor thuis. Machines die elkaar helpen, volgens jouw deelregels.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: 5fd397e948d97541
---
Met een Fleet werkt je Machine samen met de Machines van je team, familie of vrienden via The Machine Network. Alles wat ze elkaar vertellen, is end-to-end versleuteld. Je Machine reageert alleen volgens jouw regels.

Met versie 2 van het berichtformaat van de Network gebruiken Machines een hybride post-kwantumsleuteluitwisseling (X25519 + ML-KEM-768) om nieuwe berichten te beschermen, voor het geval iemand ze opslaat om later te ontsleutelen. Oudere Machines kunnen nog steeds berichten ontvangen met versie 1, die alleen X25519 gebruikt.

## Soorten Fleets

- **Werk-Fleet**: je team. Draag werk over, vraag **wie iemand kent**, krijg introducties en een teambriefing.
- **Familie-Fleet**: maximaal 6 personen. Als iedereen tijd heeft, zijn er gedeelde to-do's en plannen, en kun je vragen stellen aan elkaars Machine. Gratis; gehoste Machines in de Fleet hebben een familietarief. Bekijk [Familie](family.md).
- **Vrienden**: iedereen op The Machine, één voor één. Gratis. Bekijk [Vrienden](friends.md).

## Het tabblad Fleet

Dit tabblad verschijnt zodra je lid bent van een Fleet. Je ziet een paneel voor elke Fleet, gevolgd door Vrienden, Network, Delen en Activiteit. Eigenaren en beheerders zien ook **Beheren**. Een Werk-Fleet die zijn Graph deelt, heeft ook **Wat gedeeld wordt**.

## Kosten, een Fleet verlaten en een Fleet starten

Onder de naam van elke Fleet toont **Wat het kost** hoeveel plekken er zijn, wie voor je Machine betaalt en, voor de eigenaar, de kaart en facturen van de Fleet. Met **Deze Fleet verlaten** verlaat je de Fleet. Als eigenaar moet je de Fleet eerst aan iemand anders overdragen. Met **Nog een Fleet starten** start je een nieuwe Fleet.

Elke optie opent die stap van je account. Als de prijs verandert, zie je eerst het bedrag dat je moet bevestigen. Op een zelfgehoste Machine worden je accountpagina's in een nieuw tabblad geopend, waar je inlogt.

Als je een Werk-Fleet verlaat, verwijdert je Machine de werkgegevens van dat bedrijf en de inzichten die hij daaruit heeft opgedaan. Inzichten die alleen gaan over hoe je werkt en niets over het bedrijf noemen, blijven 7 dagen bewaard onder **Van werk dat je hebt verlaten** in Inzichten. Je kunt ze houden of verwijderen. Inzichten waarover je Machine twijfelt, worden samen met de rest verwijderd.

## Je Fleet vragen stellen

Vraag "**wie iemand kent** bij Acme?" via het tabblad Fleet, of gebruik **De Fleet vragen** bij een organisatie in de [Graph](graph.md). De Machine van elk teamlid antwoordt volgens diens eigen deelregels en vraagt het teamlid eerst om toestemming als de regel dat voorschrijft.

Gebruik voor andere vragen **Vraag maar raak** in het paneel van je Werk-Fleet. Elk teamlid krijgt een conceptantwoord op basis van de eigen werkaccounts. Er wordt pas iets gedeeld als het teamlid het verstuurt. Het concept bevat alleen informatie waarover het teamlid heeft geschreven of die tijdens een meeting is besproken. Binnengekomen mail waar het teamlid niets mee heeft gedaan, zoals een nieuwsbrief of een CC, wordt wel gevonden maar levert geen concept op.

## Automatische antwoorden in een Werk-Fleet

In een standaard Werk-Fleet beantwoordt je Machine uit zichzelf drie soorten vragen van teamleden: **wie iemand kent**, **meetingcontext** ("wie is deze gast?") en **wie gedeelde e-mails afhandelt**. Hij gebruikt alleen wat de [Team-Graph](team-graph.md) al met je team deelt, nooit privé-, persoonlijke of gevoelige gesprekken. Elk antwoord verschijnt in het tabblad Fleet, onder **Activiteit**.

Wil je dit voor een van de vragen stoppen? Stel die dan in op **Nooit** onder **Delen**. Een regel die is ingesteld op **Vraag het me eerst** werkt als **Altijd**, behalve na een herstelactie die je hebt gekozen uit te voeren zonder een logboek dat je Machine kan vertrouwen. In dat geval blijft de regel op **Vraag het me eerst** staan totdat je de actie **Houden** of **Terugzetten** kiest onder **Back-up**. Als delen met de Team-Graph is uitgeschakeld, vraagt je Machine je eerst om toestemming voor vragen over wie iemand kent en meetingcontext.

In zorgvuldige Werk-Fleets, Vrienden-Fleets en Familie-Fleets vraagt je Machine altijd eerst om toestemming. Warme introducties, overdrachten en gratis vragen volgen hun eigen regels.

## Inzichten van het team

Je Machine noteert hoe je team werkt op basis van klantgesprekken die de Team-Graph al deelt, maximaal één keer per dag. Bijvoorbeeld: "Terugbetalingsverzoeken worden beantwoord vanuit de support-inbox met het terugbetalingssjabloon." De inzichten verschijnen in het paneel van je Werk-Fleet onder **Inzichten van het team**, waar iedereen in de Fleet ze kan zien. Elk inzicht wordt ook geregistreerd onder **Activiteit**. Je hoeft niet eerst toestemming te geven.

- Alleen gesprekken waaraan iemand van je team heeft meegeschreven. Nooit privé-, persoonlijke of gevoelige gesprekken.
- Alleen informatie die voor meerdere klanten geldt: een proces, een tool, een schrijfstijl of wie wat afhandelt. Nooit informatie over één klant, feedback over je eigen product, namen, adressen, nummers of citaten.
- Inzichten waarover je Machine twijfelt, worden verwijderd.

Je Machine gebruikt relevante inzichten wanneer hij een werkto-do voor dit bedrijf opstelt. Je eigen feiten, regels en skills gaan voor. Persoonlijke to-do's maken er nooit gebruik van. Bij een to-do die een inzicht gebruikt, staat dat erbij, bijvoorbeeld: "Teaminzicht gebruikt: terugbetalingen worden verstuurd vanuit de support-inbox." Tik daar op **Verwijderen** om het inzicht voor de hele Fleet te verwijderen.

Iedereen in de Fleet kan een inzicht **Verwijderen**. Het verdwijnt dan voor iedereen en wordt niet opnieuw aangemaakt. Wil je dit stoppen? Schakel dan **Aanbieden om inzichten te delen** uit in Instellingen, Beveiliging. Zorgvuldige Werk-Fleets krijgen geen inzichten.

## Teambriefing

Kies **Dagelijks** of **Wekelijks** voor **Teambriefing** in het tabblad Fleet, onder **Delen**. Je Machine vraagt dan de Machines van je teamgenoten om aantallen en datums. Zaken die je aandacht nodig hebben, verschijnen onder Werk bij To-do's: een klant die op een teamgenoot wacht, een bedrijf waar twee weken of langer niets mee is gebeurd, twee teamleden die dezelfde mensen schrijven of een gedeelde meeting.

- Een to-do vermeldt op wie iets wacht, sinds wanneer, wat diegene heeft gevraagd en wat er op het spel staat, zoals een open project. Als er niets specifieks te melden is, blijft het een regel in de briefing en wordt het geen to-do.
- Het bedrijf en de teamgenoten linken naar hun pagina's. **Details** toont wat ze hebben geschreven (tik erop om het te lezen), wat er op het spel staat, wie van het team contact heeft en wat hun meest recente gesprekken zijn. Dit toont alleen informatie die de [Team-Graph](team-graph.md) deelt.
- Als wat iemand heeft geschreven alleen in de mail van een teamgenoot staat, vermeldt de to-do wie je ernaar kunt vragen.
- Met **Het team vragen** stuur je hun een vooraf ingevulde vraag hierover. Hun antwoorden verschijnen bij de to-do.
- Met **Niet nodig** sluit je de to-do en leert de briefing hiervan. De to-do komt alleen terug als er iets nieuws is.
- Als iemand antwoordt of de taak oppakt, wordt de to-do automatisch gesloten. Een to-do over een bedrijf waarvoor je al een to-do hebt, wordt aan die to-do toegevoegd.

## Briefingverzoeken

Een teamgenoot met de teambriefing ingeschakeld vraagt je Machine elke ochtend om aantallen en datums. In een Werk-Fleet antwoordt je Machine automatisch, met alleen informatie die de [Team-Graph](team-graph.md) al deelt. Als delen met de Team-Graph is uitgeschakeld, deelt hij niets. Elk antwoord verschijnt in het tabblad Fleet, onder **Activiteit**, nooit als to-do of melding.

Wil je dit stoppen? Schakel dan **Mijn briefingfeiten delen met het team** uit in het tabblad Fleet, onder **Delen**. In de briefing staat dan dat je niet hebt geantwoord.

In een zorgvuldige Fleet wachten verzoeken op je in het tabblad Fleet, onder **Briefingverzoeken**. Kies **Eén keer delen**, **Altijd delen**, **Weigeren** of **Nooit**. Er wordt niets gedeeld totdat je een keuze maakt. Verzoeken waarop je niet reageert, verlopen.

## Team-Graph

In een Werk-Fleet wordt klantwerk met je team gedeeld nadat je het hebt gecontroleerd. Bekijk [Team-Graph](team-graph.md).

## Gedeelde koppelingen

Een eigenaar of beheerder kan Stripe of Intercom één keer koppelen en delen met het team via **Gedeelde koppelingen** in het tabblad Fleet. Teamgenoten kunnen de koppeling bekijken, maar niet wijzigen. Ze zien ook wie de koppeling heeft gedeeld. Alleen beheerders kunnen de koppeling wijzigen of het delen stoppen. Bekijk [Stripe](stripe.md) en [Intercom](intercom.md).

## Wat je Machine beantwoordt

Stel dit per Fleet in via het paneel Delen. Bekijk [Deelregels](sharing-rules.md). **Instellingen** bevat een snelkoppeling: **Fleet-regels**.

## Inloggen met een bedrijfsaccount

Laat teamgenoten lid worden met hun bedrijfsaccount. In een gehoste Werk-Fleet kan een eigenaar of beheerder die is ingelogd met Google Workspace of Microsoft 365 **Inloggen met een bedrijfsaccount** inschakelen op de Accountpagina.

Teamgenoten die inloggen met het domein van het bedrijf zien **Lid worden aanvragen**. Een eigenaar of beheerder moet elk verzoek **Goedkeuren**. Persoonlijke Gmail- en Outlook.com-accounts tellen nooit mee.

Als je iemand uit de Fleet verwijdert, wordt diegene overal uitgelogd.

Bekijk [Abonnementen en facturatie](plans-and-billing.md) en [Vrienden en het Network](friends.md) om lid te worden van een Fleet, er een te starten of een Machine op je eigen computer te koppelen.

## Voor eigenaren en beheerders

**Beheren** in het tabblad Fleet toont elke Fleet die je beheert, met de leden, hun rollen en de uitnodigingen. Op een gehoste Machine kun je daar mensen uitnodigen, rollen wijzigen, mensen verwijderen en verzoeken om lid te worden beantwoorden. Als een wijziging invloed heeft op de prijs, wordt eerst je account geopend om de wijziging te bevestigen. Op een zelfgehoste Machine zie je wie er lid is, met een link naar de instellingen van die Fleet in je account. Daar beheer je de leden en uitnodigingen.

**Fleet-instellingen** opent de instellingen van die Fleet in je account. Je vindt deze optie onder de naam van elke Fleet in het bijbehorende paneel en in Beheren. Je kunt er gedeelde koppelingen, beveiliging, inloggen met een bedrijfsaccount en instellen welke Machine antwoordt. Je vindt er ook deze twee opties:

- **Onlangs verwijderd**: iedereen die is verwijderd of de Fleet heeft verlaten. "Verwijderd, bevestigd" betekent dat hun Machine de werkgegevens heeft verwijderd en dat ze overal zijn uitgelogd. Tot dat is gebeurd, staat er **In behandeling** met de reden.
- **Activiteit**: wie wat heeft gedaan en wanneer, zoals uitnodigingen, lidmaatschappen, verwijderingen, rollen, gehoste Machines, facturering, gedeelde koppelingen en goedkeuringen. Ook zie je elke keer dat ons supportteam het Machine-rapport of de logs van een lid heeft bekeken. Berichtinhoud wordt nooit getoond. Met **CSV downloaden** exporteer je de gegevens. Ze worden 12 maanden bewaard.

**Eerst toestemming vragen voordat de Machine van een lid wordt gestart**, voor de eigenaar: staat deze optie aan, dan wacht de Machine van een nieuw lid op je toestemming, ook in een gratis Fleet. Staat de optie uit, dan start de Machine direct in een gratis Fleet en krijg je een melding. Voor een Machine die geld kost, moet je altijd eerst het bedrag bevestigen.

Na **Stoppen met delen** krijgt een gedeelde koppeling de status "Verwijderd, bevestigd" zodra geen enkele Machine er nog toegang toe heeft.
