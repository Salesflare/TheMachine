---
title: Fleets
area: fleet
summary: Een Werk-Fleet voor je team, een Familie-Fleet voor thuis. Machines die elkaar helpen, volgens jouw deelregels.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: 95072f762532d382
---
Met een Fleet kan je Machine via The Machine Network samenwerken met de Machines van je team, familie of vrienden. Alles wat ze elkaar vertellen, is end-to-end versleuteld. Je Machine antwoordt alleen volgens jouw regels.

Met versie 2 van de berichtindeling van Network gebruiken Machines hybride post-kwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Zo zijn nieuwe berichten beschermd als iemand ze opslaat om later te ontsleutelen. Oudere Machines kunnen nog steeds berichten ontvangen met versie 1, die alleen X25519 gebruikt.

## Soorten Fleets

- **Werk-Fleet**: je team. Draag werk over, vraag wie iemand kent, krijg introducties en een teambriefing.
- **Familie-Fleet**: maximaal 6 personen. Gedeelde to-do's en plannen wanneer iedereen tijd heeft, en vragen aan elkaars Machine. Gratis. Voor gehoste Machines in de Fleet geldt een familietarief. Bekijk [Familie](family.md).
- **Vrienden**: iedereen op The Machine, één voor één. Gratis. Bekijk [Vrienden](friends.md).

## Het Fleet-tabblad

Op een gehoste Machine staat het tabblad er altijd. Op je eigen computer verschijnt het zodra je lid bent van een Fleet. Voor elke Fleet is er een paneel, gevolgd door **Vrienden**, **Network**, **Delen** en **Activiteit**. Eigenaren en beheerders zien ook **Beheren**. In een Werk-Fleet die de Graph deelt, staat ook **Wat gedeeld wordt**.

## Kosten, een Fleet verlaten en een Fleet starten

Onder de naam van elke Fleet toont **Wat het kost** wat de Machine van elk lid kost en het totaalbedrag, wie jouw Machine betaalt en, voor de eigenaar, de factuurgegevens van de Fleet. Met **Deze Fleet verlaten** verlaat je de Fleet. Een eigenaar moet de Fleet eerst aan iemand anders overdragen. Met **Nog een Fleet starten** start je een nieuwe Fleet. Nog geen lid van een Fleet? Onder **Vrienden** staat **Een Fleet starten**.

Op een gehoste Machine worden ze meteen in de app geopend. Bij een nieuwe Fleet kun je daarna meteen mensen uitnodigen.

Als er iets verandert aan wat iemand betaalt, zoals beginnen met betalen, zelf betalen voor jouw Machine, de betaalkaart, facturen, opzeggen of een Fleet verlaten die jouw Machine betaalt, wordt het bijbehorende onderdeel van je account geopend. Daar zie je eerst het bedrag dat je moet bevestigen. Op een zelf gehoste Machine wordt je account in een nieuw tabblad geopend, waar je kunt inloggen.

Als je een Werk-Fleet verlaat, verwijdert je Machine de werkgegevens van dat bedrijf en de inzichten die hij daaruit heeft opgedaan. De accounts van je andere bedrijven blijven staan, net als accounts waarover hij twijfelt. In de e-mail die je krijgt, staan die accounts vermeld.

Gegevens die eerder zijn binnengekomen via accounts van dat bedrijf die je hebt losgekoppeld, worden ook verwijderd, maar alleen als je Machine zeker weet dat ze allemaal van dat account afkomstig zijn. Bij accounts die je vóór eind december 2026 hebt gekoppeld, kan hij dat niet zeker weten. De gegevens die via die accounts zijn binnengekomen, blijven dus staan. Deze accounts worden niet in de e-mail genoemd.

Inzichten die alleen gaan over hoe je werkt en niets over het bedrijf noemen, blijven 7 dagen onder **Van werk dat je hebt verlaten** in Leren staan. Je kunt ze houden of verwijderen. Onzekere inzichten worden samen met de rest verwijderd.

## Vraag het aan je Fleet

Stel in het Fleet-tabblad de vraag 'wie kent iemand bij Acme?' of kies **Vraag het aan de Fleet** bij een organisatie in de [Graph](graph.md). De Machine van elk teamlid antwoordt volgens de eigen deelregels en vraagt het teamlid eerst om toestemming als de regel dat aangeeft.

Gebruik voor andere vragen **Vraag maar raak** in het paneel van je Werk-Fleet. Elk teamlid krijgt een conceptantwoord op basis van de eigen werkaccounts. Er komt pas iets terug als diegene het verstuurt. Het concept houdt alleen rekening met wat diegene heeft geschreven of besproken tijdens meetings. E-mail die alleen is binnengekomen, zoals een nieuwsbrief of een cc, wordt wel gevonden, maar levert geen concept op.

## Automatische antwoorden in een Werk-Fleet

In een standaard Werk-Fleet beantwoordt je Machine drie soorten vragen van teamleden automatisch: **wie iemand kent**, **meetingcontext** ('wie is deze gast?') en **wie gedeelde e-mails afhandelt**. Hij gebruikt alleen informatie die de [Team-Graph](team-graph.md) al met je team deelt, nooit privé-, persoonlijke of gevoelige gesprekken. Elk antwoord verschijnt op het Fleet-tabblad, onder **Activiteit**.

Wil je dit voor een vraagtype uitschakelen? Stel het dan in op **Nooit** onder **Delen**. Een regel die is opgeslagen als **Vraag het me eerst**, werkt als **Altijd**, behalve na een herstelactie die je zonder een journal hebt gekozen uit te voeren dat je Machine kan vertrouwen. In dat geval blijft de regel op **Vraag het me eerst** staan totdat je onder **Back-up** kiest voor **Houden** of **Terugzetten**. Als delen via Team Graph is uitgeschakeld, vraagt je Machine je eerst om toestemming voor vragen over wie iemand kent en meetingcontext.

In Voorzichtige Work Fleets, Vrienden en Familie wordt altijd eerst jouw toestemming gevraagd. Warme introducties, overdrachten en gratis vragen hebben hun eigen regels.

## Inzichten van het team

Je Machine noteert hoe je team werkt op basis van klantgesprekken die de Team Graph al deelt, maximaal één keer per dag. Bijvoorbeeld: 'Terugbetalingsverzoeken worden beantwoord vanuit de supportinbox met de template voor terugbetalingen.' De inzichten staan in het paneel van je Werk-Fleet onder **Inzichten van het team**, zichtbaar voor iedereen in de Fleet. Elk inzicht wordt ook vastgelegd onder **Activiteit**. Er wordt niet eerst om toestemming gevraagd.

- Alleen gesprekken waaraan iemand van je team heeft bijgedragen. Nooit privé-, persoonlijke of gevoelige gesprekken.
- Alleen informatie die voor meerdere klanten geldt, zoals een proces, tool, schrijfstijl of wie wat afhandelt. Nooit iets over één klant, feedback over je eigen product of namen, adressen, nummers of citaten.
- Inzichten waarover je Machine twijfelt, worden weggelaten.

Als je Machine een Werk-to-do voor dit bedrijf maakt, gebruikt hij inzichten die daarbij passen. Je eigen feiten, regels en skills gaan voor. Voor persoonlijke to-do's worden de inzichten niet gebruikt. Bij een to-do die een inzicht gebruikt, staat dat erbij, bijvoorbeeld: 'Teaminzicht gebruikt: terugbetalingen worden vanuit de supportinbox verstuurd.' Tik daar op **Verwijderen** om het inzicht voor de hele Fleet te verwijderen.

Iedereen in de Fleet kan een inzicht **Verwijderen**. Het verdwijnt dan voor iedereen en wordt niet opnieuw aangemaakt. Wil je voorkomen dat er inzichten worden gemaakt? Schakel **Help The Machine verbeteren** uit onder Instellingen, Beveiliging. Voorzichtige Werk-Fleets krijgen geen inzichten.

## Teambriefing

Kies **Dagelijks** of **Wekelijks** voor **Teambriefing** op het Fleet-tabblad, onder **Delen**. Je Machine vraagt dan de Machines van je teamleden om aantallen en datums. Wat je aandacht nodig heeft, komt onder Werk bij je to-do's te staan: een klant die op een teamlid wacht, een bedrijf waar twee weken of langer niets is gebeurd, twee teamleden die dezelfde mensen schrijven of een gedeelde meeting.

- Een to-do vermeldt op wie je wacht, sinds wanneer, wat diegene heeft gevraagd en wat er op het spel staat, zoals een openstaand project. Als er niets specifieks te melden is, blijft het een regel in de briefing en wordt het geen to-do.
- Het bedrijf en de teamleden linken naar hun pagina's. **Details** toont wat ze hebben geschreven. Tik erop om het te lezen. Je ziet ook wat er op het spel staat, wie van het team contact heeft en wat hun nieuwste gesprekken zijn. Alleen informatie die de [Team-Graph](team-graph.md) deelt, wordt getoond.
- Als wat ze hebben geschreven alleen in de e-mail van een teamlid staat, vermeldt de to-do wie je ernaar kunt vragen.
- Met **Het team vragen** stuur je ze er een vooraf ingevulde vraag over. Hun antwoorden verschijnen bij de to-do.
- **Niet nodig** sluit de to-do af en de briefing leert ervan. Hij komt alleen terug als er iets nieuws is.
- Zodra iemand antwoordt of de taak oppakt, wordt de to-do automatisch gesloten. Een to-do over een bedrijf waarvoor je al een to-do hebt, wordt daaraan toegevoegd.

## Briefingverzoeken

Een teamlid met de teambriefing ingeschakeld, vraagt je Machine elke ochtend om aantallen en datums. In een Werk-Fleet antwoordt je Machine automatisch, alleen met informatie die de [Team-Graph](team-graph.md) al deelt. Hij antwoordt niet als delen via Team Graph is uitgeschakeld. Elk antwoord verschijnt op het Fleet-tabblad, onder **Activiteit**, nooit als to-do of melding.

Wil je dit uitschakelen? Schakel dan **Mijn briefingfeiten delen met het team** uit op het Fleet-tabblad, onder **Delen**. In de briefing staat dan dat je niet hebt geantwoord.

In een Voorzichtige Fleet wachten verzoeken op jouw keuze op het Fleet-tabblad, onder **Briefingverzoeken**: **Eén keer delen**, **Altijd delen**, **Weigeren** of **Nooit**. Er wordt niets gedeeld totdat je een keuze maakt. Verzoeken waarop je niet reageert, verlopen.

## Team Graph

In een Werk-Fleet wordt klantwerk met je team gedeeld nadat je het hebt bekeken. Bekijk [Team-Graph](team-graph.md).

## Gedeelde koppelingen

Eigenaren en beheerders van een Fleet stellen Stripe en Intercom in en beheren ze onder **Gedeelde koppelingen** op het Fleet-tabblad. Ontvangers hebben alleen-lezen toegang en kunnen zien wie de toegang heeft gegeven. Bekijk [Stripe](stripe.md) en [Intercom](intercom.md) voor het instellen en verwijderen.

Controleer de e-mailadressen van accounts wanneer je ontvangers kiest. De labels **Beheerder** en **Eigenaar** komen overeen met de lijst Personen.

## Wat je Machine beantwoordt

Stel dit per Fleet in via het paneel Delen. Bekijk [Deelregels](sharing-rules.md). Via **Instellingen** kun je er ook naartoe: **Fleet-regels**.

## Inloggen met een bedrijfsaccount

Laat teamleden deelnemen met hun bedrijfsaccount. In een gehoste Werk-Fleet kan een eigenaar of beheerder die is ingelogd met Google Workspace of Microsoft 365 **Inloggen met bedrijfsaccount** inschakelen onder **Beheren** op het Fleet-tabblad of op de accountpagina.

Teamleden die inloggen met het domein van dat bedrijf, zien bovenaan hun Fleet-tabblad **Lidmaatschap aanvragen**. Een eigenaar of beheerder moet elk verzoek **Goedkeuren**. Met **Niet nu** verberg je de optie tijdelijk. Persoonlijke Gmail- en Outlook.com-accounts tellen nooit mee.

Als je iemand uit de Fleet verwijdert, wordt diegene overal uitgelogd.

Bekijk [Abonnementen en facturatie](plans-and-billing.md) en [Vrienden en het Network](friends.md) om lid te worden van een Fleet, er een te starten of een Machine op je eigen computer te koppelen.

## Voor eigenaren en beheerders

Onder **Beheren** op het Fleet-tabblad staan alle Fleets die je beheert, met de leden, hun rollen en de uitnodigingen. Op een gehoste Machine kun je daar meteen mensen uitnodigen, rollen wijzigen, mensen verwijderen en verzoeken om lid te worden beantwoorden. Als een wijziging invloed heeft op de prijs, wordt je account geopend om de wijziging eerst te bevestigen. Op een zelf gehoste Machine zie je wie er lid is en staat er een link naar de instellingen van die Fleet in je account. Daar beheer je de leden en uitnodigingen.

Op een gehoste Machine staan in Beheren ook de instellingen van elke Fleet, met voor elke instelling een schakelaar:

- **Voorzichtige beveiliging**: bekijk [Veiligheidsniveaus](security-levels.md). Als je dit inschakelt, wordt eerst om toestemming gevraagd.
- **Mijn toestemming vragen voordat de Machine van een lid wordt gestart**, voor de eigenaar: als dit is ingeschakeld, wacht de Machine van een nieuw lid op jouw goedkeuring, ook in een gratis Fleet. Als dit is uitgeschakeld, start de Machine meteen in een gratis Fleet en krijg je een melding. Een Machine die geld kost, wacht altijd totdat je het bedrag hebt bevestigd.
- **Inloggen met bedrijfsaccount**: zie hierboven.

Daaronder vind je:

- **Onlangs verwijderd**: iedereen die is verwijderd of de Fleet heeft verlaten. 'Bevestigd' betekent dat de Machine van die persoon de werkgegevens heeft verwijderd en diegene overal is uitgelogd. Tot die tijd staat er **In behandeling** met de reden.
- **Activiteit**: wie wat heeft gedaan en wanneer. Bijvoorbeeld uitnodigingen, lidmaatschappen, verwijderingen, rollen, gehoste Machines, facturering, gedeelde koppelingen en goedkeuringen. Ook elke keer dat ons supportteam het rapport of de logboeken van een Machine van een lid heeft bekeken. Berichtinhoud wordt nooit getoond. Met **CSV downloaden** exporteer je de gegevens. Ze worden 12 maanden bewaard.

Als je een gehoste Machine en een zelf gehoste Machine hebt, kun je met **Jouw Machine erin** in het paneel van elke Fleet kiezen welke Machine daar namens jou antwoordt. Als je een zelf gehoste Machine toevoegt, worden de Network-kosten van die Machine in rekening gebracht en wordt je account geopend om dit eerst te bevestigen.

Met **Volgende eigenaar** onder Beheren kun je de eigenaar één keer vragen wie de Fleet overneemt als diegene het account verwijdert.

Met **Fleet-instellingen**, onder de naam van elke Fleet in het paneel en onder **Beheren**, opent een eigenaar of beheerder op een gehoste Machine de bovenstaande instellingen. Voor een lid en op je eigen computer worden de instellingen van die Fleet in je account geopend.

Na **Stoppen met delen** wordt bij een gedeelde koppeling 'Verwijderd, bevestigd' getoond zodra alle Machines er geen toegang meer toe hebben.
