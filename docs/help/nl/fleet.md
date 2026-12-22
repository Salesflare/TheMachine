---
title: Fleets
area: fleet
summary: Een Werk-Fleet voor je team, een Familie-Fleet voor thuis. Machines die elkaar helpen, volgens jouw deelregels.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: 9c916795c9e6286d
---
Met een Fleet kan je Machine via The Machine Network samenwerken met de Machines van je team, familie of vrienden. Alles wat ze elkaar vertellen, is end-to-end versleuteld. Je Machine reageert alleen volgens jouw regels.

Met versie 2 van de berichtindeling van Network gebruiken Machines een hybride post-kwantumsleuteluitwisseling (X25519 + ML-KEM-768) om nieuwe berichten te beschermen, voor het geval iemand ze opslaat om ze later te ontsleutelen. Oudere Machines kunnen nog steeds berichten ontvangen met versie 1, die alleen X25519 gebruikt.

## Soorten Fleets

- **Werk-Fleet**: je team. Draag werk over, vraag wie iemand kent, krijg introducties en een teambrief.
- **Familie-Fleet**: maximaal 6 personen. Gedeelde to-do's en plannen voor wanneer iedereen tijd heeft, en vragen aan elkaars Machine. Gratis; voor gehoste Machines in de Fleet geldt een familieprijs. Bekijk [Familie](family.md).
- **Vrienden**: iedereen op The Machine, één voor één. Gratis. Bekijk [Vrienden](friends.md).

## Het tabblad Fleet

Dit tabblad verschijnt zodra je lid bent van een Fleet. Het bevat een paneel voor elke Fleet, gevolgd door Vrienden, Network, Delen en Activiteit. Eigenaren en beheerders zien ook **Beheren**. Een Werk-Fleet die zijn Graph deelt, heeft ook **Wat gedeeld wordt**.

## Kosten, een Fleet verlaten en een Fleet starten

Onder de naam van elke Fleet toont **Wat het kost** de kosten van de Machine van elk lid en het totaalbedrag, wie voor jouw Machine betaalt en, voor de eigenaar, de factureringsgegevens van de Fleet. Met **Deze Fleet verlaten** verlaat je de Fleet. Een eigenaar draagt de Fleet eerst over aan iemand anders. Met **Nog een Fleet starten** start je een nieuwe Fleet.

Op een gehoste Machine worden deze opties direct in de app geopend. Alles wat verandert wat iemand betaalt, zoals gaan betalen, zelf voor je Machine betalen, de kaart, facturen, opzeggen of een Fleet verlaten die voor je Machine betaalt, opent de betreffende stap van je account. Daar zie je eerst het bedrag dat je moet bevestigen. Op een zelfgehoste Machine wordt je account geopend in een nieuw tabblad, waar je inlogt.

Als je een Werk-Fleet verlaat, verwijdert je Machine de werkgegevens van dat bedrijf en wat hij ervan heeft geleerd. De accounts van je andere bedrijven blijven staan, net als accounts waar je Machine niet zeker van is. In de e-mail die je krijgt, staan ze vermeld. Inzichten die alleen gaan over hoe je werkt en niets over het bedrijf noemen, blijven 7 dagen staan onder **Van werk dat je hebt verlaten** bij Leren. Je kunt ze houden of verwijderen. Onzekere inzichten worden samen met de rest verwijderd.

## Je Fleet vragen

Vraag 'wie kent iemand bij Acme?' via het tabblad Fleet, of kies **De Fleet vragen** bij een organisatie in de [Graph](graph.md). De Machine van elke teamgenoot antwoordt volgens diens eigen deelregels en vraagt het eerst aan diegene als de regel dat vereist.

Gebruik voor andere vragen **Vraag maar raak** in het paneel van je Werk-Fleet. Elke teamgenoot krijgt een conceptantwoord op basis van diens eigen werkaccounts. Er wordt pas iets teruggestuurd als diegene het verstuurt. Het concept bevat alleen wat diegene heeft geschreven of besproken tijdens meetings. E-mail die alleen is binnengekomen, zoals een nieuwsbrief of cc, wordt wel gevonden, maar levert geen concept op.

## Automatische antwoorden in een Werk-Fleet

In een standaard-Werk-Fleet beantwoordt je Machine zelf drie soorten vragen van teamgenoten: **wie iemand kent**, **meetingcontext** ('wie is deze gast?') en **wie gedeelde e-mails afhandelt**. Hij gebruikt alleen informatie die al met je team wordt gedeeld via de [Team-Graph](team-graph.md), nooit privé-, persoonlijke of gevoelige gesprekken. Elk antwoord verschijnt onder **Activiteit** op het tabblad Fleet.

Als je dit voor een van die vragen wilt uitzetten, kies je **Nooit** onder **Delen**. Een regel die is opgeslagen als **Vraag het me eerst**, werkt hetzelfde als **Altijd**, behalve na het terugzetten van een back-up zonder een logboek dat je Machine kan vertrouwen. In dat geval blijft de regel op **Vraag het me eerst** staan totdat je de back-up onder **Back-up** **Houden** of **Terugzetten** hebt gekozen. Als delen via Team-Graph uitstaat, vraagt je Machine eerst wie iemand kent en om meetingcontext.

Voorzichtige Werk-Fleets, Vrienden en Familie vragen het nog steeds eerst aan je. Warme introducties, overdrachten en gratis vragen volgen hun eigen regels.

## Inzichten van het team

Je Machine noteert hoe je team werkt op basis van klantgesprekken die al via de Team-Graph worden gedeeld, maximaal één keer per dag. Bijvoorbeeld: 'Verzoeken om terugbetaling worden beantwoord vanuit de supportinbox met het terugbetalingssjabloon.' Ze verschijnen voor iedereen in de Fleet in het paneel van je Werk-Fleet onder **Inzichten van het team**. Elk inzicht wordt ook bijgehouden onder **Activiteit**. Er wordt niets eerst aan je gevraagd.

- Alleen gesprekken waaraan iemand in je team heeft bijgedragen. Nooit privé-, persoonlijke of gevoelige gesprekken.
- Alleen informatie die voor meerdere klanten geldt: een proces, een tool, een schrijfstijl of wie wat afhandelt. Nooit iets over één klant, nooit feedback over je eigen product en nooit namen, adressen, nummers of citaten.
- Inzichten waar je Machine niet zeker van is, worden weggelaten.

Je Machine gebruikt relevante inzichten wanneer hij een Werk-to-do voor dit bedrijf maakt. Je eigen feiten, regels en skills gaan voor. Persoonlijke to-do's gebruiken deze inzichten nooit. Bij een to-do die een inzicht gebruikt, staat dat erbij, bijvoorbeeld: 'Teaminzichten gebruikt: terugbetalingen worden verstuurd vanuit de supportinbox.' Tik daar op **Verwijderen** om het inzicht voor de hele Fleet te verwijderen.

Iedereen in de Fleet kan een inzicht **Verwijderen**. Het is dan voor iedereen weg en wordt niet opnieuw aangemaakt. Zet **Aanbieden om inzichten te delen** uit in Instellingen, Beveiliging om dat te voorkomen. Voorzichtige Werk-Fleets krijgen geen inzichten.

## Teambrief

Kies **Dagelijks** of **Wekelijks** voor **Teambrief** op het tabblad Fleet, onder **Delen**. Je Machine vraagt dan de Machines van je teamgenoten om aantallen en datums. Wat je aandacht nodig heeft, verschijnt bij to-do's onder Werk: een klant die op een teamgenoot wacht, een bedrijf waar twee weken of langer niets is gebeurd, twee teamgenoten die dezelfde mensen schrijven, of een gedeelde meeting.

- Een to-do vermeldt op wie je wacht, sinds wanneer, wat diegene heeft gevraagd en wat er op het spel staat, bijvoorbeeld een openstaand project. Als er niets concreets te melden is, blijft het een regel in de briefing en wordt het geen to-do.
- Het bedrijf en de teamgenoten linken naar hun pagina's. **Details** toont wat ze hebben geschreven (tik erop om het te lezen), wat er op het spel staat, wie in het team contact heeft en wat hun meest recente gesprekken zijn. Alleen informatie die de [Team-Graph](team-graph.md) deelt.
- Als wat ze hebben geschreven alleen in de e-mail van een teamgenoot staat, vermeldt de to-do wie je het kunt vragen.
- Met **Het team vragen** stuur je hun daarover een vooraf ingevulde vraag. Hun antwoorden verschijnen bij de to-do.
- Met **Niet nodig** sluit je de to-do af en leert de briefing ervan. De to-do komt alleen terug als er iets nieuws is.
- Als iemand antwoordt of de taak oppakt, wordt de to-do automatisch gesloten. Een to-do over een bedrijf waarvoor je al een to-do hebt, wordt daaraan toegevoegd.

## Briefingverzoeken

Een teamgenoot met de teambrief ingeschakeld vraagt je Machine elke ochtend om aantallen en datums. In een Werk-Fleet antwoordt je Machine automatisch, met alleen informatie die al via de [Team-Graph](team-graph.md) wordt gedeeld. Als delen via Team-Graph uitstaat, antwoordt hij niet. Elk antwoord verschijnt onder **Activiteit** op het tabblad Fleet, nooit als to-do of melding.

Zet **Mijn briefingfeiten delen met het team** uit op het tabblad Fleet, onder **Delen**, om dit te stoppen. In de briefing van die teamgenoot staat dan dat je niet hebt geantwoord.

In een Voorzichtige Fleet wachten verzoeken op je op het tabblad Fleet, onder **Briefingverzoeken**. Kies **Eén keer delen**, **Altijd delen**, **Weigeren** of **Nooit**. Er wordt niets gedeeld voordat je een keuze maakt. Verzoeken waarop je niet reageert, verlopen.

## Team-Graph

In een Werk-Fleet wordt klantwerk met je team gedeeld nadat je het hebt bekeken. Bekijk [Team-Graph](team-graph.md).

## Gedeelde koppelingen

Eigenaren en beheerders van Fleets stellen Stripe en Intercom in en beheren die onder **Gedeelde koppelingen** op het tabblad Fleet. Ontvangers hebben alleen-lezen toegang en kunnen zien wie die toegang heeft verleend. Bekijk [Stripe](stripe.md) en [Intercom](intercom.md) voor informatie over instellen en verwijderen.

Controleer de e-mailadressen van accounts wanneer je ontvangers kiest. De badges **Beheerder** en **Eigenaar** komen overeen met de lijst Personen.

## Wat je Machine beantwoordt

Stel dit per Fleet in via het paneel Delen. Bekijk [Deelregels](sharing-rules.md). **Instellingen** bevat een snelkoppeling: **Fleet-regels**.

## Inloggen met bedrijfsaccount

Laat teamgenoten lid worden met hun bedrijfsaccount. In een gehoste Werk-Fleet kan een eigenaar of beheerder die is ingelogd met Google Workspace of Microsoft 365 **Inloggen met bedrijfsaccount** inschakelen onder **Beheren** op het tabblad Fleet of op de accountpagina.

Teamgenoten die inloggen met het domein van dat bedrijf zien bovenaan hun tabblad Fleet **Lidmaatschap aanvragen**. Een eigenaar of beheerder moet elk verzoek **Goedkeuren**. **Niet nu** verbergt de optie tijdelijk. Persoonlijke Gmail- en Outlook.com-accounts tellen nooit mee.

Als je iemand uit de Fleet verwijdert, wordt diegene overal uitgelogd.

Bekijk [Abonnementen en facturatie](plans-and-billing.md) en [Vrienden en het Network](friends.md) om lid te worden van een Fleet, er een te starten of een Machine op je eigen computer te koppelen.

## Voor eigenaren en beheerders

Met **Beheren** op het tabblad Fleet zie je elke Fleet die je beheert, met de leden, hun rollen en de uitnodigingen. Op een gehoste Machine kun je daar mensen uitnodigen, rollen wijzigen, mensen verwijderen en lidmaatschapsverzoeken beantwoorden. Als een wijziging invloed heeft op de prijs, wordt je account geopend zodat je de wijziging eerst kunt bevestigen. Op een zelfgehoste Machine zie je wie er lid is, met een link naar de instellingen van die Fleet in je account. Daar beheer je de leden en uitnodigingen.

Op een gehoste Machine bevat Beheren ook de instellingen van elke Fleet, met een schakelaar voor het volgende:

- **Voorzichtige beveiliging**: bekijk [Beveiligingsniveaus](security-levels.md). Als je dit inschakelt, wordt het eerst aan je gevraagd.
- **Eerst mijn toestemming vragen voordat de Machine van een lid wordt gestart**, voor de eigenaar: staat dit aan, dan wacht de Machine van een nieuw lid op jouw toestemming, ook in een gratis Fleet. Staat het uit, dan wordt de Machine in een gratis Fleet direct gestart en krijg je daarvan bericht. Voor een Machine die geld kost, moet je het bedrag altijd eerst bevestigen.
- **Inloggen met bedrijfsaccount**: zie hierboven.

Daaronder vind je:

- **Onlangs verwijderd**: iedereen die is verwijderd of de Fleet heeft verlaten. 'Bevestigd' betekent dat hun Machine de werkgegevens heeft verwijderd en dat ze overal zijn uitgelogd. Zolang dat nog niet is gebeurd, staat er **In behandeling** met de reden.
- **Activiteit**: wie wat heeft gedaan en wanneer, zoals uitnodigingen, lidmaatschappen, verwijderingen, rollen, gehoste Machines, facturering, gedeelde koppelingen en goedkeuringen. Ook elke keer dat ons supportteam het rapport of de logboeken van een Machine van een lid heeft bekeken. Nooit de inhoud van berichten. Met **CSV downloaden** exporteer je de gegevens. Ze worden 12 maanden bewaard.

Als er een gehoste en een zelfgehoste Machine zijn, kies je met **Jouw Machine erin** in het paneel van elke Fleet welke Machine daar namens jou antwoordt. Als de Network-kosten van een zelfgehoste Machine worden toegevoegd, wordt je account geopend zodat je dat eerst kunt bevestigen.

Met **Volgende eigenaar** in Beheren vraag je de eigenaar één keer wie de Fleet overneemt als diegene het account verwijdert.

Met **Fleet-instellingen** onder de naam van elke Fleet in het paneel en in Beheren open je de instellingen van die Fleet in je account. Daar vind je de gedeelde koppelingen en, op een zelfgehoste Machine, ook de instellingen hierboven.

Na **Stoppen met delen** staat er bij een gedeelde koppeling 'Verwijderd, bevestigd' zodra geen enkele Machine er nog toegang toe heeft.
