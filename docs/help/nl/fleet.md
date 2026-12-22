---
title: Fleets
area: fleet
summary: Een Werk-Fleet voor je team, een Familie-Fleet voor thuis. Machines die elkaar helpen, volgens jouw deelregels.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: c3cd947b14b91a65
---
Met een Fleet kan je Machine samenwerken met de Machines van je team, familie of vrienden via The Machine Network. Wat ze elkaar vertellen, is end-to-end versleuteld. Je Machine antwoordt alleen volgens jouw regels.

Met versie 2 van de berichtindeling van Network gebruiken Machines een hybride postkwantumsleuteluitwisseling (X25519 + ML-KEM-768) om nieuwe berichten te beschermen als iemand ze opslaat om ze later te ontsleutelen. Oudere Machines kunnen nog steeds berichten ontvangen met versie 1, die alleen X25519 gebruikt.

## Soorten Fleets

- **Werk-Fleet**: je team. Draag werk over, vraag **wie iemand kent**, ontvang introducties en een teambrief.
- **Familie-Fleet**: maximaal 6 personen. Als iedereen beschikbaar is, kun je gedeelde to-do's en plannen maken en vragen stellen aan elkaars Machine. Gratis; voor gehoste Machines in de Fleet geldt een familietarief. Zie [Familie](family.md).
- **Vrienden**: één voor één iedereen op The Machine. Gratis. Zie [Vrienden](friends.md).

## Het tabblad Fleet

Dit verschijnt zodra je lid bent van een Fleet. Je ziet een paneel voor elke Fleet, gevolgd door Vrienden, Network, Delen en Activiteit. Eigenaren en beheerders zien ook **Beheren**. Een Werk-Fleet die zijn Graph deelt, heeft ook **Wat gedeeld wordt**.

## Wat het kost, een Fleet verlaten en een Fleet starten

Onder de naam van elke Fleet laat **Wat het kost** zien hoeveel de Machine van elk lid kost en wat het totaalbedrag is, wie voor jouw Machine betaalt en, voor de eigenaar, de factureringsgegevens van de Fleet. Met **Deze Fleet verlaten** verlaat je de Fleet. De eigenaar draagt de Fleet eerst over aan iemand anders. Met **Nog een Fleet starten** start je een nieuwe Fleet.

Op een gehoste Machine openen deze opties rechtstreeks in de app. Als er iets verandert aan wat iemand betaalt, bijvoorbeeld als je gaat betalen, zelf voor je Machine gaat betalen, de kaart of facturen aanpast, opzegt of een Fleet verlaat die voor je Machine betaalt, wordt die stap van je account geopend. Je ziet daar eerst het bedrag dat je moet bevestigen. Op een zelfgehoste Machine wordt je account geopend in een nieuw tabblad, waar je inlogt.

Als je een Werk-Fleet verlaat, verwijdert je Machine de werkgegevens van dat bedrijf en de inzichten die hij daaruit heeft opgedaan. De accounts van je andere bedrijven blijven staan, net als accounts waarover hij twijfelt. In de e-mail die je ontvangt, staan deze accounts vermeld. Inzichten die alleen gaan over hoe je werkt en niets over het bedrijf onthullen, blijven 7 dagen staan onder **Van werk dat je hebt verlaten** bij **Leren**. Je kunt ze houden of verwijderen. Accounts waarover je Machine twijfelt, worden samen met de rest verwijderd.

## Vraag het aan je Fleet

Vraag ‘wie kent iemand bij Acme?’ via het tabblad Fleet of kies **De Fleet vragen** bij een organisatie in de [Graph](graph.md). De Machine van elk teamlid antwoordt volgens diens eigen deelregels en vraagt het eerst aan diegene als de regel dat voorschrijft.

Gebruik voor al het andere **Vraag maar raak** in het paneel van je Werk-Fleet. Elk teamlid krijgt een conceptantwoord op basis van diens eigen werkaccounts. Er komt pas iets terug als diegene het verstuurt. Het concept bevat alleen informatie over wat diegene heeft geschreven of besproken tijdens meetings. Alleen ontvangen e-mail, zoals een nieuwsbrief of een cc, wordt wel getoond als gevonden, maar levert geen concept op.

## Automatische antwoorden in een Werk-Fleet

In een standaard Werk-Fleet beantwoordt je Machine zelfstandig drie soorten vragen van teamleden: **wie iemand kent**, **meetingcontext** (‘wie is deze gast?’) en **wie gedeelde e-mails afhandelt**. Hij gebruikt alleen wat de [Team-Graph](team-graph.md) al met je team deelt, nooit privé-, persoonlijke of gevoelige gesprekken. Elk antwoord verschijnt op het tabblad Fleet, onder **Activiteit**.

Je kunt dit stoppen door de instelling op **Nooit** te zetten onder **Delen**. Een regel die is opgeslagen als **Vraag het me eerst**, werkt als **Altijd**, behalve na een herstel dat je hebt gekozen uit te voeren zonder een journal dat je Machine kan vertrouwen. In dat geval blijft de instelling **Vraag het me eerst** totdat je het onder **Back-up** **Houden** of **Terugzetten** kiest. Als delen van de Team-Graph uitstaat, vraagt je Machine je eerst wie iemand kent en wat de meetingcontext is.

Voorzichtige Werk-Fleets, Vrienden en Familie vragen het altijd eerst aan je. Warme introducties, overdrachten en gratis vragen hebben hun eigen regels.

## Inzichten van het team

Je Machine legt vast hoe je team werkt, op basis van klantgesprekken die de Team-Graph al deelt. Dit gebeurt hooguit één keer per dag. Bijvoorbeeld: ‘Terugbetalingsverzoeken worden beantwoord vanuit de support-inbox met het terugbetalingssjabloon.’ De inzichten verschijnen in het paneel van je Werk-Fleet onder **Inzichten van het team**, voor iedereen in de Fleet. Elk inzicht wordt ook geregistreerd onder **Activiteit**. Er wordt niets eerst aan iemand gevraagd.

- Alleen gesprekken waaraan iemand van je team heeft bijgedragen. Nooit privé-, persoonlijke of gevoelige gesprekken.
- Alleen informatie die voor meerdere klanten geldt: een proces, tool, schrijfstijl of wie wat afhandelt. Nooit iets over één klant, feedback op je eigen product, namen, adressen, nummers of citaten.
- Inzichten waarover je Machine twijfelt, worden weggelaten.

Je Machine gebruikt passende inzichten wanneer hij een Werk-to-do voor dit bedrijf voorbereidt. Je eigen feiten, regels en skills gaan voor. Persoonlijke to-do's gebruiken deze inzichten nooit. Bij een to-do waarin een inzicht is gebruikt, staat dat erbij, bijvoorbeeld: ‘Team inzicht gebruikt: terugbetalingen gaan via de support-inbox.’ Tik daar op **Verwijderen** om het inzicht voor de hele Fleet te verwijderen.

Iedereen in de Fleet kan een inzicht **Verwijderen**. Het verdwijnt dan voor iedereen en wordt niet opnieuw aangemaakt. Je kunt dit stoppen door **Aanbieden om inzichten te delen** uit te zetten onder Instellingen, Beveiliging. Voorzichtige Werk-Fleets krijgen geen inzichten.

## Teambrief

Kies **Dagelijks** of **Wekelijks** bij **Teambrief** op het tabblad Fleet, onder **Delen**. Je Machine vraagt dan de Machines van je teamgenoten om aantallen en datums. Wat je aandacht nodig heeft, verschijnt onder Werk bij To-do's: een klant die op een teamgenoot wacht, een bedrijf waar al twee weken of langer niets is gebeurd, twee teamleden die dezelfde mensen benaderen of een gedeelde meeting.

- Bij een to-do staat op wie er wordt gewacht, sinds wanneer, wat diegene heeft gevraagd en wat er op het spel staat, bijvoorbeeld een lopend project. Als er niets specifieks te melden is, blijft het een regel in de teambrief en wordt het geen to-do.
- Het bedrijf en de teamgenoten linken naar hun pagina's. **Details** toont wat ze hebben geschreven (tik erop om het te lezen), wat er op het spel staat, wie in het team contact heeft en hun meest recente gesprekken. Alleen wat de [Team-Graph](team-graph.md) deelt, wordt getoond.
- Als wat ze hebben geschreven alleen in de e-mail van een teamgenoot staat, vermeldt de to-do aan wie je het kunt vragen.
- Met **Het team vragen** stuur je ze een vooraf ingevulde vraag hierover. Hun antwoorden verschijnen bij de to-do.
- **Niet nodig** sluit de to-do af en de teambrief leert hiervan. De to-do komt alleen terug als er iets nieuws is.
- Als iemand antwoordt of de taak oppakt, wordt de to-do automatisch afgesloten. Een to-do over een bedrijf waarvoor je al een to-do hebt, wordt daaraan toegevoegd.

## Verzoeken om informatie voor de teambrief

Een teamgenoot met de teambrief ingeschakeld vraagt je Machine elke ochtend om aantallen en datums. In een Werk-Fleet antwoordt je Machine zelfstandig, met alleen wat de [Team-Graph](team-graph.md) al deelt. Als delen van de Team-Graph uitstaat, antwoordt hij niet. Elk antwoord verschijnt op het tabblad Fleet, onder **Activiteit**, nooit als to-do of melding.

Je kunt dit stoppen door **Mijn briefingfeiten delen met het team** uit te zetten op het tabblad Fleet, onder **Delen**. In de teambrief staat dan dat je niet hebt geantwoord.

In een Voorzichtige Fleet wachten verzoeken op je op het tabblad Fleet, onder **Briefingverzoeken**. Kies **Eén keer delen**, **Altijd delen**, **Weigeren** of **Nooit**. Er wordt niets gedeeld totdat je een keuze maakt. Verzoeken die onbeantwoord blijven, verlopen.

## Team-Graph

In een Werk-Fleet wordt klantwerk met je team gedeeld nadat je het hebt gecontroleerd. Zie [Team-Graph](team-graph.md).

## Gedeelde koppelingen

Eigenaren en beheerders van een Fleet stellen Stripe en Intercom in en beheren ze onder **Gedeelde koppelingen** op het tabblad Fleet. Ontvangers hebben alleen-lezen toegang en kunnen zien wie die toegang heeft verleend. Zie [Stripe](stripe.md) en [Intercom](intercom.md) voor informatie over instellen en verwijderen.

Controleer de e-mailadressen van accounts wanneer je ontvangers kiest. De badges **Beheerder** en **Eigenaar** komen overeen met de lijst Personen.

## Wat je Machine beantwoordt

Stel dit per Fleet in via het paneel Delen. Zie [Deelregels](sharing-rules.md). In **Instellingen** staat een snelkoppeling: **Fleet-regels**.

## Inloggen met bedrijfsaccount

Laat teamgenoten lid worden met hun bedrijfsaccount. In een gehoste Werk-Fleet kan een eigenaar of beheerder die is ingelogd met Google Workspace of Microsoft 365 **Inloggen met bedrijfsaccount** inschakelen onder **Beheren** op het tabblad Fleet of op de accountpagina.

Teamgenoten die inloggen met het domein van dat bedrijf zien bovenaan hun tabblad Fleet **Lidmaatschap aanvragen**. Een eigenaar of beheerder moet elk verzoek **Goedkeuren**. **Niet nu** verbergt deze optie tijdelijk. Persoonlijke Gmail- en Outlook.com-accounts tellen nooit mee.

Als je iemand uit de Fleet verwijdert, wordt diegene overal uitgelogd.

Zie [Abonnementen en facturatie](plans-and-billing.md) en [Vrienden en het Network](friends.md) om lid te worden van een Fleet, er zelf een te starten of een Machine op je eigen computer te koppelen.

## Voor eigenaren en beheerders

Met **Beheren** op het tabblad Fleet zie je elke Fleet die je beheert, met de leden, hun rollen en de uitnodigingen. Op een gehoste Machine kun je daar mensen uitnodigen, rollen wijzigen, mensen verwijderen en lidmaatschapsverzoeken afhandelen. Als een wijziging invloed heeft op de prijs, wordt je account geopend zodat je de wijziging eerst kunt bevestigen. Op een zelfgehoste Machine zie je wie er lid is, met een link naar de instellingen van die Fleet in je account. Daar beheer je de leden en uitnodigingen.

Op een gehoste Machine vind je onder Beheren ook de instellingen van elke Fleet, met een schakelaar voor elk van deze opties:

- **Voorzichtige beveiliging**: zie [Beveiligingsniveaus](security-levels.md). Als je dit inschakelt, wordt er eerst om toestemming gevraagd.
- **Vraag het me voordat de Machine van een lid wordt gestart**, voor de eigenaar: als dit aanstaat, wacht de Machine van een nieuw lid op jouw goedkeuring, ook in een gratis Fleet. Als dit uitstaat, start de Machine direct in een gratis Fleet en krijg je een melding. Een Machine die geld kost, wacht altijd op jouw bevestiging van het bedrag.
- **Inloggen met bedrijfsaccount**: zie hierboven.

Daaronder vind je:

- **Onlangs verwijderd**: iedereen die is verwijderd of de Fleet heeft verlaten. ‘Bevestigd’ betekent dat de Machine de werkgegevens heeft verwijderd en overal is uitgelogd. Tot die tijd staat er **In behandeling**, met de reden.
- **Activiteit**: wie wat en wanneer heeft gedaan, zoals uitnodigingen, lid worden, verwijderingen, rollen, gehoste Machines, facturering, gedeelde koppelingen en goedkeuringen. Ook wordt elke keer vermeld wanneer ons supportteam het Machinerapport of de logboeken van een lid heeft gelezen. Nooit de inhoud van berichten. Met **CSV downloaden** exporteer je de gegevens. Ze worden 12 maanden bewaard.

Als je een gehoste en een zelfgehoste Machine hebt, kun je met **Jouw Machine erin** in het paneel van elke Fleet kiezen welke Machine daar voor jou antwoordt. Als je daarmee de netwerkkosten van een zelfgehoste Machine toevoegt, wordt je account geopend zodat je dit eerst kunt bevestigen.

Met **Fleet-instellingen**, onder de naam van elke Fleet in het bijbehorende paneel en onder Beheren, open je de instellingen van die Fleet in je account: gedeelde koppelingen en, op een zelfgehoste Machine, ook de bovenstaande instellingen.

Na **Stoppen met delen** wordt bij een gedeelde koppeling ‘Verwijderd, bevestigd’ weergegeven zodra geen enkele Machine er nog toegang toe heeft.
