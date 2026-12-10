---
title: Fleets
area: fleet
summary: Een Werk-Fleet voor je team, een Familie-Fleet voor thuis. Machines die elkaar helpen, volgens jouw deelregels.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: b61213d6b571b27d
---
Met een Fleet kan je Machine via The Machine Network samenwerken met de Machines van je team, familie of vrienden. Wat ze elkaar vertellen, is end-to-end versleuteld. Je Machine antwoordt alleen volgens jouw regels.

Met versie 2 van het berichtformaat van het Network gebruiken Machines een hybride post-quantum-sleuteluitwisseling (X25519 + ML-KEM-768) om nieuwe berichten te beveiligen voor het geval iemand ze opslaat om later te ontsleutelen. Oudere Machines kunnen nog steeds berichten met versie 1 ontvangen, die alleen X25519 gebruikt.

## Soorten Fleet

- **Werk-Fleet**: je team. Draag werk over, vraag **wie iemand kent**, krijg introducties en een teambrief.
- **Familie-Fleet**: maximaal 6 mensen. Als iedereen tijd heeft, gedeelde to-do's en plannen, en vragen aan elkaars Machine. Gratis; voor gehoste Machines in deze Fleet geldt een familieprijs. Bekijk [Familie](family.md).
- **Vrienden**: iedereen op The Machine, één voor één. Gratis. Bekijk [Vrienden](friends.md).

## Het tabblad Fleet

Dit verschijnt zodra je lid bent van een Fleet. Je ziet een paneel voor elke Fleet, gevolgd door Vrienden, Network, Delen en Activiteit. Eigenaren en beheerders zien ook **Beheren**. Een Werk-Fleet die zijn Graph deelt, heeft ook **Wat gedeeld wordt**.

## Kosten, een Fleet verlaten en een Fleet starten

Onder de naam van elke Fleet laat **Wat het kost** zien hoeveel plaatsen er zijn, wie voor je Machine betaalt en, voor de eigenaar, de betaalkaart en facturen van de Fleet. Met **Deze Fleet verlaten** verlaat je de Fleet. Een eigenaar moet de Fleet eerst aan iemand anders overdragen. Met **Nog een Fleet starten** start je een nieuwe Fleet.

Elke optie opent die stap in je account. Als de prijs verandert, zie je eerst het bedrag ter bevestiging. Op een zelfgehoste Machine openen ze je account in een nieuw tabblad, waar je inlogt.

Als je een Werk-Fleet verlaat, verwijdert je Machine de werkgegevens van dat bedrijf en de inzichten die hij daaruit heeft opgedaan. Inzichten die alleen gaan over hoe jij werkt en niets over het bedrijf noemen, blijven 7 dagen staan onder **Van werk dat je hebt verlaten** bij Leren. Je kunt ze houden of verwijderen. Inzichten waarover je Machine twijfelt, worden samen met de rest verwijderd.

## Je Fleet vragen

Vraag "wie kent iemand bij Acme?" via het tabblad Fleet, of kies **De Fleet vragen** bij een organisatie in de [Graph](graph.md). De Machine van elk teamlid antwoordt volgens diens eigen deelregels en vraagt het eerst aan diegene als de regel dat voorschrijft.

Gebruik voor al het andere **Vraag maar raak** in het paneel van je Werk-Fleet. Elk teamlid krijgt een conceptantwoord op basis van diens eigen werkaccounts. Er komt pas iets terug als diegene het verstuurt. Het concept houdt alleen rekening met wat diegene heeft geschreven of besproken tijdens meetings. Mail die alleen is binnengekomen, zoals een nieuwsbrief of een cc, wordt wel gevonden maar levert geen concept op.

## Antwoorden in een Werk-Fleet

In een standaard Werk-Fleet antwoordt je Machine zelf op drie soorten vragen van teamleden: **wie iemand kent**, **meetingcontext** ("wie is deze gast?") en **wie gedeelde e-mails afhandelt**. Hij gebruikt alleen wat de [Team-Graph](team-graph.md) al met je team deelt, nooit privé-, persoonlijke of gevoelige gesprekken. Elk antwoord verschijnt op het tabblad Fleet, onder **Activiteit**.

Wil je dit stoppen, stel het dan in op **Nooit** onder **Delen**. Een regel die is ingesteld op **Vraag het me eerst** werkt als **Altijd**, behalve na een herstel dat je hebt gekozen uit te voeren zonder een journal dat je Machine kan vertrouwen. In dat geval blijft de instelling **Vraag het me eerst** totdat je bij **Back-up** op **Houden** of **Terugzetten** tikt. Als delen via Team Graph uitstaat, vraagt je Machine je eerst wie iemand kent en naar meetingcontext.

Voorzichtige Werk-Fleets, Vrienden en Familie vragen het nog steeds eerst aan je. Warme introducties, overdrachten en gratis vragen volgen hun eigen regels.

## Inzichten van het team

Je Machine legt vast hoe je team werkt, op basis van klantgesprekken die de Team Graph al deelt, maximaal één keer per dag. Bijvoorbeeld: "Terugbetalingen worden afgehandeld vanuit de supportinbox met de terugbetalingssjabloon." Je vindt ze in het paneel van je Werk-Fleet, onder **Inzichten van het team**. Iedereen in de Fleet kan ze zien en elk inzicht wordt geregistreerd onder **Activiteit**. Er wordt niets eerst gevraagd.

- Alleen gesprekken waaraan iemand van je team heeft bijgedragen. Nooit privé-, persoonlijke of gevoelige gesprekken.
- Alleen informatie die voor meerdere klanten geldt: een proces, een tool, een schrijfstijl of wie wat afhandelt. Nooit iets over één klant, nooit feedback op je eigen product en nooit namen, adressen, nummers of citaten.
- Inzichten waar je Machine over twijfelt, worden verwijderd.

Je Machine gebruikt passende inzichten wanneer hij een werk-to-do voor dit bedrijf opstelt. Je eigen feiten, regels en skills gaan voor. Persoonlijke to-do's gebruiken deze inzichten nooit. Bij een to-do die een inzicht gebruikt, staat dat erbij, bijvoorbeeld: "Teaminzicht gebruikt: terugbetalingen worden afgehandeld vanuit de supportinbox." Tik daar op **Verwijderen** om het inzicht voor de hele Fleet te verwijderen.

Iedereen in de Fleet kan een inzicht **Verwijderen**. Het verdwijnt voor iedereen en wordt niet opnieuw aangemaakt. Wil je dit stoppen, schakel dan **Aanbieden om inzichten te delen** uit via Instellingen, Beveiliging. Voorzichtige Werk-Fleets krijgen geen inzichten.

## Teambrief

Kies **Dagelijks** of **Wekelijks** voor **Teambrief** op het tabblad Fleet, onder **Delen**. Je Machine vraagt dan de Machines van je teamgenoten om aantallen en datums. Wat je aandacht nodig heeft, komt bij de to-do's onder Werk te staan: een klant die op een teamgenoot wacht, een bedrijf waar al twee weken of langer niets is gebeurd, twee teamleden die dezelfde mensen aanschrijven, of een gedeelde meeting.

- Een to-do vermeldt op wie er wordt gewacht, sinds wanneer, wat diegene heeft gevraagd en wat er op het spel staat, zoals een openstaand project. Als er niets specifieks te melden is, blijft het bij een regel in de brief en wordt het geen to-do.
- Het bedrijf en de teamgenoten linken naar hun pagina's. **Details** toont wat ze hebben geschreven (tik erop om het te lezen), wat er op het spel staat, wie van het team contact heeft en hun meest recente gesprekken, alleen wat de [Team-Graph](team-graph.md) deelt.
- Staat wat ze hebben geschreven alleen in de mail van een teamgenoot, dan vermeldt de to-do wie je ernaar kunt vragen.
- **Het team vragen** stuurt hun er een vooraf ingevulde vraag over. Hun antwoorden verschijnen bij de to-do.
- **Niet nodig** sluit de to-do af en de brief leert ervan. De to-do komt alleen terug als er iets nieuws is.
- Als iemand antwoordt of de taak oppakt, wordt de to-do vanzelf gesloten. Een to-do over een bedrijf waarvoor je al een to-do hebt, wordt daaraan toegevoegd.

## Briefingverzoeken

Een teamgenoot met de teambrief ingeschakeld vraagt je Machine elke ochtend om aantallen en datums. In een Werk-Fleet antwoordt je Machine vanzelf, alleen met wat de [Team-Graph](team-graph.md) al deelt en niets zolang delen via Team Graph uitstaat. Elk antwoord verschijnt op het tabblad Fleet, onder **Activiteit**, nooit als to-do of melding.

Wil je dit stoppen, schakel dan **Mijn briefingfeiten delen met het team** uit op het tabblad Fleet, onder **Delen**. In hun brief staat dan dat je niet hebt geantwoord.

In een Voorzichtige Fleet staan verzoeken op je te wachten op het tabblad Fleet, onder **Briefingverzoeken**. Kies **Eén keer delen**, **Altijd delen**, **Weigeren** of **Nooit**. Er wordt niets gedeeld totdat je een keuze maakt. Verzoeken waarop je niet reageert, verlopen.

## Team Graph

In een Werk-Fleet wordt klantwerk met je team gedeeld nadat je het hebt gecontroleerd. Bekijk [Team-Graph](team-graph.md).

## Gedeelde koppelingen

Eigenaren en beheerders van een Fleet stellen Stripe en Intercom in en beheren ze via **Gedeelde koppelingen** op het tabblad Fleet. Ontvangers hebben alleen-lezen toegang en kunnen zien wie die heeft verleend. Bekijk [Stripe](stripe.md) en [Intercom](intercom.md) voor informatie over instellen en verwijderen.

Controleer de e-mailadressen van accounts wanneer je ontvangers kiest. De badges **Beheerder** en **Eigenaar** komen overeen met de lijst Mensen.

## Wat je Machine beantwoordt

Stel dit per Fleet in via het paneel Delen. Bekijk [Deelregels](sharing-rules.md). Via **Instellingen** vind je een snelkoppeling: **Fleet-regels**.

## Inloggen met een bedrijfsaccount

Laat teamgenoten deelnemen met hun bedrijfsaccount. In een gehoste Werk-Fleet kan een eigenaar of beheerder die is ingelogd met Google Workspace of Microsoft 365 **Inloggen met bedrijfsaccount** inschakelen op de Accountpagina.

Teamgenoten die inloggen met het domein van dat bedrijf zien **Lidmaatschap aanvragen**. Een eigenaar of beheerder moet elk verzoek **Goedkeuren**. Persoonlijke Gmail- en Outlook.com-accounts tellen nooit mee.

Als je iemand uit de Fleet verwijdert, wordt diegene overal uitgelogd.

Bekijk [Abonnementen en facturatie](plans-and-billing.md) en [Vrienden en het Network](friends.md) om lid te worden van een Fleet, er een te starten of een Machine op je eigen computer te koppelen.

## Voor eigenaren en beheerders

**Beheren** op het tabblad Fleet toont elke Fleet die je beheert, met de leden, hun rollen en de uitnodigingen. Op een gehoste Machine kun je daar mensen uitnodigen, rollen wijzigen, mensen verwijderen en verzoeken om lid te worden afhandelen. Als een wijziging invloed heeft op de prijs, wordt je account geopend zodat je die eerst kunt bevestigen. Op een zelfgehoste Machine zie je wie er lid is, met een link naar de instellingen van die Fleet in je account. Daar beheer je de leden en uitnodigingen.

**Fleet-instellingen**, onder de naam van elke Fleet in het bijbehorende paneel en in Beheren, opent de instellingen van die Fleet in je account: gedeelde koppelingen, beveiliging, inloggen met een bedrijfsaccount, welke Machine antwoordt en de volgende twee opties:

- **Onlangs verwijderd**: iedereen die is verwijderd of de Fleet heeft verlaten. "Verwijderd, bevestigd" betekent dat hun Machine de werkgegevens heeft verwijderd en dat ze overal zijn uitgelogd. Tot dat moment staat er **In behandeling**, met de reden.
- **Activiteit**: wie wat heeft gedaan en wanneer: uitnodigingen, deelname, verwijderingen, rollen, gehoste Machines, facturering, gedeelde koppelingen en goedkeuringen. Ook elke keer dat ons supportteam het rapport of de logboeken van een lid heeft gelezen. Nooit de inhoud van berichten. Met **CSV downloaden** exporteer je de gegevens. Ze worden 12 maanden bewaard.

**Eerst toestemming vragen voordat de Machine van een lid wordt gestart**, voor de eigenaar: staat dit aan, dan wacht de Machine van een nieuw lid op je goedkeuring, ook in een gratis Fleet. Staat het uit, dan start de Machine in een gratis Fleet meteen en krijg je een melding. Voor een Machine die geld kost, moet je het bedrag altijd eerst bevestigen.

Na **Stoppen met delen** staat bij een gedeelde koppeling "Verwijderd, bevestigd" zodra geen enkele Machine er meer toegang toe heeft.
