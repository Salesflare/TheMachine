---
title: Fleets
area: fleet
summary: Een Werk-Fleet voor je team, een Familie-Fleet voor thuis. Machines die elkaar helpen, volgens jouw deelregels.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: fb342153e5bf35f5
---
Met een Fleet kan je Machine via The Machine Network samenwerken met de Machines van je team, familie of vrienden. Alles wat ze elkaar vertellen, is end-to-end versleuteld. Je Machine antwoordt alleen volgens jouw regels.

Met versie 2 van het berichtformaat van Network gebruiken Machines een hybride post-quantum-sleuteluitwisseling (X25519 + ML-KEM-768) om nieuwe berichten te beschermen als iemand ze opslaat om ze later te ontsleutelen. Oudere Machines kunnen nog steeds berichten ontvangen met versie 1, die alleen X25519 gebruikt.

## Soorten Fleet

- **Werk-Fleet**: je team. Draag werk over, vraag wie iemand kent, maak contact en ontvang een teambriefing.
- **Familie-Fleet**: maximaal 6 personen. Zie wanneer iedereen tijd heeft, gedeelde to-do's en plannen, en stel vragen aan elkaars Machine. Gratis; voor gehoste Machines in de Fleet geldt een familietarief. Zie [Familie](family.md).
- **Vrienden**: iedereen op The Machine, één voor één. Gratis. Zie [Vrienden](friends.md).

## Het tabblad Fleet

Dit tabblad verschijnt zodra je lid bent van een Fleet. Je ziet een paneel voor elke Fleet, gevolgd door Vrienden, Network, Delen en Activiteit. Eigenaren en beheerders zien ook **Beheren**. Een Werk-Fleet die zijn Graph deelt, heeft ook **Wat gedeeld wordt**.

## Kosten, een Fleet verlaten en een nieuwe Fleet starten

Onder de naam van elke Fleet laat **Wat het kost** zien wat de Machine van elk lid kost en wat het totaalbedrag is, wie voor jouw Machine betaalt en, voor de eigenaar, de factuurgegevens van de Fleet. Met **Deze Fleet verlaten** verlaat je de Fleet. Een eigenaar moet de Fleet eerst aan iemand anders overdragen. Met **Nog een Fleet starten** start je een nieuwe Fleet.

Op een gehoste Machine openen deze opties direct in de app. Elke wijziging die invloed heeft op wat iemand betaalt, zoals beginnen met betalen, zelf voor je Machine betalen, de kaart, facturen, opzeggen of een Fleet verlaten die voor je Machine betaalt, opent de betreffende stap van je account. Daar zie je eerst het bedrag dat je moet bevestigen. Op een zelf gehoste Machine wordt je account geopend in een nieuw tabblad, waar je inlogt.

Als je een Werk-Fleet verlaat, verwijdert je Machine de werkgegevens van dat bedrijf en wat hij daaruit heeft geleerd. Inzichten die alleen gaan over hoe jij werkt en niets over het bedrijf noemen, blijven 7 dagen staan onder **Van werk dat je hebt verlaten** bij Leren. Je kunt ze houden of verwijderen. Onzekere inzichten worden samen met de rest verwijderd.

## Stel je Fleet een vraag

Vraag "wie kent iemand bij Acme?" via het tabblad Fleet, of kies **De Fleet vragen** bij een organisatie in de [Graph](graph.md). De Machine van elk teamlid antwoordt volgens diens eigen deelregels en vraagt het eerst aan diegene als de regel dat voorschrijft.

Gebruik voor andere vragen **Vraag maar raak** in het paneel van je Werk-Fleet. Elk teamlid krijgt een conceptantwoord op basis van diens eigen werkaccounts. Er wordt pas iets teruggestuurd als diegene het verstuurt. Het concept telt alleen mee wat diegene zelf heeft geschreven of heeft besproken tijdens een meeting. Mail die alleen is binnengekomen, zoals een nieuwsbrief of een CC, wordt wel gevonden, maar levert geen concept op.

## Automatische antwoorden in een Werk-Fleet

In een Standard Werk-Fleet beantwoordt je Machine zelf drie soorten vragen van teamleden: **wie iemand kent**, **meetingcontext** ("wie is deze gast?") en **wie gedeelde e-mails afhandelt**. Hij gebruikt alleen wat de [Team-Graph](team-graph.md) al met je team deelt, nooit privé-, persoonlijke of gevoelige gesprekken. Elk antwoord staat in het tabblad Fleet, onder **Activiteit**.

Je kunt dit stoppen door de instelling op **Nooit** te zetten onder **Delen**. Een regel die is opgeslagen als **Vraag het me eerst** werkt als **Altijd**, behalve na een herstel dat je zonder een logboek hebt uitgevoerd dat je Machine kan vertrouwen. Dan blijft de instelling op **Vraag het me eerst** staan totdat je onder **Back-up** kiest voor **Houden** of **Terugzetten**. Als delen via Team Graph uitstaat, vraagt je Machine je eerst wie iemand kent en naar meetingcontext.

In Werk-Fleets met voorzichtige beveiliging, Friends en Familie-Fleets vraagt je Machine het nog steeds eerst aan jou. Voor warme introducties, overdrachten en gratis vragen gelden hun eigen regels.

## Inzichten van het team

Je Machine noteert hoe je team werkt, op basis van klantgesprekken die de Team-Graph al deelt, maximaal één keer per dag. Bijvoorbeeld: "Terugbetalingsverzoeken worden beantwoord vanuit de supportinbox met de terugbetalingssjabloon." De inzichten staan in het paneel van je Werk-Fleet, onder **Inzichten van het team**, en zijn zichtbaar voor iedereen in de Fleet. Elk inzicht wordt ook bijgehouden onder **Activiteit**. Er wordt niemand eerst om toestemming gevraagd.

- Alleen gesprekken waaraan iemand van je team heeft bijgedragen. Nooit privé-, persoonlijke of gevoelige gesprekken.
- Alleen zaken die voor meerdere klanten gelden: een proces, een tool, een schrijfstijl of wie wat afhandelt. Nooit iets over één klant, nooit feedback over je eigen product en nooit namen, adressen, nummers of citaten.
- Inzichten waarover je Machine twijfelt, worden weggelaten.

Je Machine gebruikt passende inzichten wanneer hij een Werk-to-do voor dit bedrijf maakt. Je eigen feiten, regels en skills gaan voor, en persoonlijke to-do's gebruiken deze inzichten nooit. Bij een to-do waarin een inzicht is gebruikt, staat dat erbij, bijvoorbeeld: "Teaminzicht gebruikt: terugbetalingen worden verstuurd vanuit de supportinbox." Tik daar op **Verwijderen** om het inzicht voor de hele Fleet te verwijderen.

Iedereen in de Fleet kan een inzicht **Verwijderen**. Het verdwijnt dan voor iedereen en wordt niet opnieuw aangemaakt. Zet **Aanbieden om inzichten te delen** uit in Instellingen, Beveiliging om dit te stoppen. In Werk-Fleets met voorzichtige beveiliging worden geen inzichten gedeeld.

## Teambriefing

Kies **Dagelijks** of **Wekelijks** voor **Teambriefing** in het tabblad Fleet, onder **Delen**. Je Machine vraagt dan de Machines van je teamgenoten om aantallen en datums. Wat jouw aandacht nodig heeft, verschijnt bij To-do's onder Werk: een klant die op een teamgenoot wacht, een bedrijf waar twee weken of langer niets is gebeurd, twee teamleden die dezelfde mensen benaderen of een gedeelde meeting.

- Een to-do vermeldt op wie er wordt gewacht, sinds wanneer, wat diegene heeft gevraagd en wat er op het spel staat, zoals een open project. Als er niets specifieks te melden is, blijft het een regel in de briefing en wordt het geen to-do.
- Het bedrijf en de teamgenoten linken naar hun pagina's. **Details** toont wat ze hebben geschreven (tik erop om het te lezen), wat er op het spel staat, wie in het team contact heeft en hun nieuwste gesprekken, alleen wat de [Team-Graph](team-graph.md) deelt.
- Als wat ze hebben geschreven alleen in de mail van een teamgenoot staat, vermeldt de to-do wie je ernaar kunt vragen.
- Met **Het team vragen** stuur je hun een vooraf ingevulde vraag hierover. Hun antwoorden verschijnen bij de to-do.
- Met **Niet nodig** sluit je de to-do en leert de briefing ervan. Hij komt alleen terug als er iets nieuws is.
- Als iemand antwoordt of de taak oppakt, wordt de to-do automatisch gesloten. Een to-do over een bedrijf waarvoor je al een to-do hebt, wordt daaraan toegevoegd.

## Briefingverzoeken

Een teamgenoot die de teambriefing heeft ingeschakeld, vraagt je Machine elke ochtend om aantallen en datums. In een Werk-Fleet antwoordt je Machine automatisch, met alleen wat de [Team-Graph](team-graph.md) al deelt. Er wordt niets gedeeld als delen via Team Graph uitstaat. Elk antwoord staat in het tabblad Fleet, onder **Activiteit**, nooit als to-do of melding.

Zet **Mijn briefingfeiten delen met het team** uit in het tabblad Fleet, onder **Delen**, om dit te stoppen. In de briefing van je teamgenoten staat dan dat je niet hebt geantwoord.

In een Fleet met voorzichtige beveiliging wachten verzoeken op jou in het tabblad Fleet, onder **Briefingverzoeken**. Kies **Eén keer delen**, **Altijd delen**, **Weigeren** of **Nooit**. Er wordt niets gedeeld totdat je een keuze maakt. Verzoeken waarop je niet reageert, verlopen.

## Team-Graph

In een Werk-Fleet wordt klantwerk met je team gedeeld nadat je het hebt nagekeken. Zie [Team-Graph](team-graph.md).

## Gedeelde koppelingen

Eigenaren en beheerders van een Fleet stellen Stripe en Intercom in en beheren ze onder **Gedeelde koppelingen** in het tabblad Fleet. Ontvangers hebben alleen-lezen toegang en kunnen zien wie die toegang heeft gegeven. Zie [Stripe](stripe.md) en [Intercom](intercom.md) voor informatie over instellen en verwijderen.

Controleer de e-mailadressen van accounts wanneer je ontvangers kiest. De badges **Beheerder** en **Eigenaar** komen overeen met de lijst Mensen.

## Wat je Machine beantwoordt

Stel dit per Fleet in via het deelvenster Delen. Zie [Deelregels](sharing-rules.md). In **Instellingen** staat een snelkoppeling: **Fleet-regels**.

## Inloggen met bedrijfsaccount

Laat teamgenoten lid worden met hun bedrijfsaccount. In een gehoste Werk-Fleet kan een eigenaar of beheerder die is ingelogd met Google Workspace of Microsoft 365 **Inloggen met bedrijfsaccount** inschakelen onder **Beheren** in het tabblad Fleet of op de accountpagina.

Teamgenoten die inloggen met het domein van hun bedrijf zien bovenaan het tabblad Fleet **Lidmaatschap aanvragen**. Een eigenaar of beheerder moet elke aanvraag **Goedkeuren**. **Niet nu** verbergt de optie tijdelijk. Persoonlijke Gmail- en Outlook.com-accounts tellen nooit mee.

Als je iemand uit de Fleet verwijdert, wordt diegene overal uitgelogd.

Zie [Abonnementen en facturatie](plans-and-billing.md) en [Vrienden en het Network](friends.md) om lid te worden van een Fleet, er een te starten of een Machine op je eigen computer te koppelen.

## Voor eigenaren en beheerders

**Beheren** in het tabblad Fleet toont elke Fleet die je beheert, met de leden, hun rollen en de uitnodigingen. Op een gehoste Machine kun je daar mensen uitnodigen, rollen wijzigen, mensen verwijderen en lidmaatschapsverzoeken afhandelen. Een wijziging die invloed heeft op de prijs opent je account, waar je die eerst moet bevestigen. Op een zelf gehoste Machine zie je wie er lid is, met een link naar de instellingen van die Fleet in je account. Daar beheer je de leden en uitnodigingen.

Op een gehoste Machine vind je onder Beheren ook de instellingen van elke Fleet, met een schakelaar voor elke instelling:

- **Voorzichtige beveiliging**: zie [Beveiligingsniveaus](security-levels.md). Als je dit inschakelt, wordt er eerst om toestemming gevraagd.
- **Vraag het me voordat je de Machine van een lid start**, voor de eigenaar: staat dit aan, dan wacht de Machine van een nieuw lid op jouw goedkeuring, zelfs in een gratis Fleet. Staat het uit, dan start de Machine in een gratis Fleet meteen en krijg je bericht. Voor een Machine die geld kost, moet je het bedrag altijd eerst bevestigen.
- **Inloggen met bedrijfsaccount**: zie hierboven.

Daaronder vind je:

- **Onlangs verwijderd**: iedereen die is verwijderd of de Fleet heeft verlaten. "Bevestigd" betekent dat hun Machine de werkgegevens heeft verwijderd en ze overal zijn uitgelogd. Tot die tijd staat er **In behandeling**, met de reden.
- **Activiteit**: wie wat heeft gedaan en wanneer, zoals uitnodigingen, lidmaatschappen, verwijderingen, rollen, gehoste Machines, facturering, gedeelde koppelingen en goedkeuringen. Ook elke keer dat ons supportteam het Machinerapport of de logs van een lid heeft bekeken. Nooit de inhoud van berichten. Met **CSV downloaden** exporteer je de gegevens. Ze worden 12 maanden bewaard.

Als je een gehoste Machine en een zelf gehoste Machine hebt, kies je met **Jouw Machine erin** in het paneel van elke Fleet welke Machine daar namens jou antwoordt. Als hierdoor de kosten van Network voor een zelf gehoste Machine veranderen, wordt je account geopend om dit eerst te bevestigen.

Met **Fleet-instellingen**, onder de naam van elke Fleet in het bijbehorende paneel en in Beheren, open je de instellingen van die Fleet in je account. Je vindt er gedeelde koppelingen en, op een zelf gehoste Machine, ook de bovenstaande instellingen.

Na **Stoppen met delen** wordt bij een gedeelde koppeling "Verwijderd, bevestigd" weergegeven zodra elke Machine er geen toegang meer toe heeft.
