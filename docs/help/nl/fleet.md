---
title: Fleets
area: fleet
summary: Een Werk-Fleet voor je team, een Familie-Fleet voor thuis. Machines die elkaar helpen, volgens jouw deelregels.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: e602f9cacfacffbb
---
Met een Fleet kan je Machine via The Machine Network samenwerken met de Machines van je team, familie of vrienden. Wat ze elkaar vertellen, is end-to-end versleuteld. Je Machine antwoordt alleen volgens jouw regels.

Met versie 2 van de berichtindeling van Network gebruiken Machines een hybride post-kwantumsleuteluitwisseling (X25519 + ML-KEM-768) om nieuwe berichten te beschermen als iemand ze opslaat om ze later te ontsleutelen. Oudere Machines kunnen nog steeds berichten ontvangen met versie 1, die alleen X25519 gebruikt.

## Soorten Fleets

- **Werk-Fleet**: je team. Draag werk over, vraag wie iemand kent, krijg introducties en een teambriefing.
- **Familie-Fleet**: maximaal 6 personen. Als iedereen vrij is, zijn er gedeelde to-do's en plannen, en kun je vragen stellen aan elkaars Machine. Gratis. Voor gehoste Machines in de Fleet geldt een gezinsprijs. Bekijk [Familie](family.md).
- **Vrienden**: iedereen op The Machine, één voor één. Gratis. Bekijk [Vrienden](friends.md).

## Het Fleet-tabblad

Het tabblad verschijnt zodra je lid bent van een Fleet. Je ziet een paneel voor elke Fleet, gevolgd door Vrienden, Network, Delen en Activiteit. Eigenaren en beheerders zien ook **Beheren**. Een Werk-Fleet die zijn Graph deelt, heeft ook **Wat gedeeld wordt**.

## Kosten, een Fleet verlaten en een Fleet starten

Onder de naam van elke Fleet laat **Wat het kost** zien hoeveel de Machine van elk lid kost en wat het totaal is, wie voor jouw Machine betaalt en, voor de eigenaar, de factuurgegevens van de Fleet. Met **Deze Fleet verlaten** verlaat je de Fleet. Een eigenaar draagt de Fleet eerst over aan iemand anders. Met **Nog een Fleet starten** start je een nieuwe Fleet.

Op een gehoste Machine openen deze opties direct in de app. Alles wat verandert hoeveel iemand betaalt, zoals beginnen met betalen, zelf betalen voor je Machine, de kaart, facturen, opzeggen of een Fleet verlaten die voor je Machine betaalt, opent de betreffende stap van je account. Daar zie je eerst het bedrag dat je moet bevestigen. Op een zelfgehoste Machine openen deze opties je account in een nieuw tabblad, waar je inlogt.

Als je een Werk-Fleet verlaat, verwijdert je Machine de werkgegevens van dat bedrijf en de inzichten die hij daaruit heeft opgedaan. Inzichten die alleen gaan over hoe jij werkt en niets over het bedrijf noemen, blijven 7 dagen staan onder **Van werk dat je hebt verlaten** bij Leren. Je kunt ze houden of verwijderen. Twijfelgevallen worden samen met de rest verwijderd.

## Je Fleet vragen

Vraag "wie kent iemand bij Acme?" via het Fleet-tabblad, of kies **De Fleet vragen** bij een organisatie in de [Graph](graph.md). De Machine van elke teamgenoot antwoordt volgens diens eigen deelregels en vraagt het eerst aan diegene als de regel dat voorschrijft.

Gebruik voor al het andere **Vraag maar raak** in het paneel van je Werk-Fleet. Elke teamgenoot krijgt een conceptantwoord op basis van diens eigen werkaccounts. Er wordt niets teruggestuurd totdat diegene het verstuurt. Het concept bevat alleen wat diegene heeft geschreven of besproken tijdens meetings. E-mail die alleen is binnengekomen, zoals een nieuwsbrief of een cc, wordt wel gevonden maar levert geen concept op.

## Automatische antwoorden in een Werk-Fleet

In een standaard Werk-Fleet beantwoordt je Machine zelfstandig drie soorten vragen van teamgenoten: **wie iemand kent**, **meetingcontext** ("wie is deze gast?") en **wie gedeelde e-mails afhandelt**. Je Machine gebruikt alleen informatie die de [Team-Graph](team-graph.md) al met je team deelt, nooit privé-, persoonlijke of gevoelige gesprekken. Elk antwoord verschijnt in het Fleet-tabblad, onder **Activiteit**.

Stel een regel in op **Nooit** onder **Delen** om dit uit te zetten. Een regel die is opgeslagen als **Vraag het me eerst** werkt als **Altijd**, behalve nadat je ervoor hebt gekozen een back-up terug te zetten zonder een dagboek dat je Machine kan vertrouwen. In dat geval blijft de regel op **Vraag het me eerst** staan totdat je **Houden** of **Terugzetten** kiest onder **Back-up**. Als delen via de Team-Graph uitstaat, vraagt je Machine je eerst wie iemand kent en wat de meetingcontext is.

Voorzichtige Werk-Fleets, Vrienden en Familie vragen het nog steeds eerst aan je. Warme introducties, overdrachten en gratis vragen volgen hun eigen regels.

## Inzichten van het team

Je Machine legt maximaal één keer per dag vast hoe je team werkt, op basis van klantgesprekken die de Team-Graph al deelt. Bijvoorbeeld: "Terugbetalingsverzoeken worden beantwoord vanuit de supportinbox met de terugbetalingssjabloon." Deze inzichten verschijnen in het paneel van je Werk-Fleet onder **Inzichten van het team**, waar iedereen in de Fleet ze kan zien. Elk inzicht wordt ook geregistreerd onder **Activiteit**. Er wordt niets eerst aan iemand gevraagd.

- Alleen gesprekken waaraan iemand uit je team heeft bijgedragen. Nooit privé-, persoonlijke of gevoelige gesprekken.
- Alleen inzichten die voor meerdere klanten gelden: een proces, een tool, een schrijfstijl of wie wat afhandelt. Nooit iets over één klant, nooit feedback over je eigen product en nooit namen, adressen, nummers of citaten.
- Inzichten waarover je Machine twijfelt, worden weggelaten.

Je Machine gebruikt passende inzichten wanneer hij een werk-to-do voor dit bedrijf voorbereidt. Je eigen feiten, regels en skills gaan voor, en persoonlijke to-do's gebruiken deze inzichten nooit. Bij een to-do waarin een inzicht is gebruikt, staat dat erbij, bijvoorbeeld: "Team-inzicht gebruikt: terugbetalingen worden verstuurd vanuit de supportinbox." Tik daar op **Verwijderen** om het inzicht voor de hele Fleet te verwijderen.

Iedereen in de Fleet kan een inzicht **Verwijderen**. Het is dan voor iedereen weg en wordt niet opnieuw aangemaakt. Zet **Aanbieden om inzichten te delen** uit in Instellingen, Beveiliging om dit te stoppen. Voorzichtige Werk-Fleets krijgen geen inzichten.

## Teambriefing

Kies **Dagelijks** of **Wekelijks** voor **Teambriefing** op het Fleet-tabblad, onder **Delen**. Je Machine vraagt dan de Machines van je teamgenoten om aantallen en datums. Wat aandacht nodig heeft, verschijnt bij To-do's onder Werk: een klant die op een teamgenoot wacht, een bedrijf waar al minstens twee weken niets mee is gebeurd, twee teamgenoten die dezelfde mensen aanschrijven of een gedeelde meeting.

- Een to-do vermeldt op wie of wat er wordt gewacht, sinds wanneer, wat diegene heeft gevraagd en wat er op het spel staat, zoals een openstaand project. Als er niets specifieks te melden is, blijft het een regel in de briefing en wordt het geen to-do.
- Het bedrijf en de teamgenoten linken naar hun pagina's. **Details** toont wat ze hebben geschreven. Tik erop om het te lezen. Je ziet ook wat er op het spel staat, wie uit het team contact heeft en wat hun meest recente gesprekken zijn, alleen voor zover de [Team-Graph](team-graph.md) die deelt.
- Als wat ze hebben geschreven alleen in de e-mail van een teamgenoot staat, vermeldt de to-do wie je het kunt vragen.
- Met **Het team vragen** stuur je een vooraf ingevulde vraag. De antwoorden verschijnen bij de to-do.
- Met **Niet nodig** sluit je de to-do en leert de briefing daarvan. De to-do komt alleen terug als er iets nieuws is.
- Als iemand antwoordt of de taak oppakt, wordt de to-do automatisch gesloten. Een to-do over een bedrijf waarvoor je al een to-do hebt, wordt daaraan toegevoegd.

## Briefingverzoeken

Een teamgenoot met de teambriefing aan vraagt je Machine elke ochtend om aantallen en datums. In een Werk-Fleet antwoordt je Machine automatisch, alleen met informatie die de [Team-Graph](team-graph.md) al deelt. Zolang delen via de Team-Graph uitstaat, antwoordt je Machine niet. Elk antwoord verschijnt op het Fleet-tabblad onder **Activiteit**, nooit als to-do of melding.

Zet **Mijn briefingfeiten delen met het team** uit op het Fleet-tabblad, onder **Delen**, om dit te stoppen. Je verschijnt dan in de briefing van je teamgenoten als iemand die niet heeft geantwoord.

In een Voorzichtige Fleet wachten verzoeken op je op het Fleet-tabblad, onder **Briefingverzoeken**. Kies **Eén keer delen**, **Altijd delen**, **Weigeren** of **Nooit**. Er wordt niets gedeeld totdat je een keuze maakt. Verzoeken waarop je niet reageert, verlopen.

## Team-Graph

In een Werk-Fleet wordt klantwerk met je team gedeeld nadat je het hebt bekeken. Bekijk de [Team-Graph](team-graph.md).

## Gedeelde koppelingen

Eigenaren en beheerders van een Fleet configureren en beheren Stripe en Intercom onder **Gedeelde koppelingen** op het Fleet-tabblad. Ontvangers hebben alleen-lezen toegang en kunnen zien wie die heeft verleend. Bekijk [Stripe](stripe.md) en [Intercom](intercom.md) voor uitleg over instellen en verwijderen.

Controleer de e-mailadressen van accounts wanneer je ontvangers kiest. De badges **Beheerder** en **Eigenaar** komen overeen met de lijst Personen.

## Wat je Machine beantwoordt

Stel dit per Fleet in op het paneel Delen. Bekijk [Deelregels](sharing-rules.md). In **Instellingen** staat een snelkoppeling: **Fleet-regels**.

## Inloggen met een bedrijfsaccount

Laat teamgenoten deelnemen met hun bedrijfsaccount. In een gehoste Werk-Fleet kan een eigenaar of beheerder die is ingelogd met Google Workspace of Microsoft 365 **Inloggen met bedrijfsaccount** inschakelen onder **Beheren** op het Fleet-tabblad of op de accountpagina.

Teamgenoten die inloggen met het domein van hun bedrijf zien bovenaan hun Fleet-tabblad **Lidmaatschap aanvragen**. Een eigenaar of beheerder moet elk verzoek **Goedkeuren**. Met **Niet nu** verberg je de optie tijdelijk. Persoonlijke Gmail- en Outlook.com-accounts tellen nooit mee.

Als je iemand uit de Fleet verwijdert, wordt diegene overal uitgelogd.

Bekijk [Abonnementen en facturatie](plans-and-billing.md) en [Vrienden en het Network](friends.md) om lid te worden van een Fleet, er een te starten of een Machine op je eigen computer te koppelen.

## Voor eigenaren en beheerders

Met **Beheren** op het Fleet-tabblad zie je elke Fleet die je beheert, met de leden, hun rollen en de uitnodigingen. Op een gehoste Machine kun je daar mensen uitnodigen, rollen wijzigen, mensen verwijderen en deelnameverzoeken beantwoorden. Als een wijziging invloed heeft op de prijs, wordt je account geopend zodat je die eerst kunt bevestigen. Op een zelfgehoste Machine zie je wie er lid is, met een link naar de instellingen van die Fleet in je account. Daar beheer je de leden en uitnodigingen.

Op een gehoste Machine vind je onder Beheren ook de instellingen van elke Fleet, met een schakelaar voor elk van deze opties:

- **Voorzichtige beveiliging**: bekijk [Beveiligingsniveaus](security-levels.md). Als je dit inschakelt, wordt het eerst aan je gevraagd.
- **Vraag het me voordat je de Machine van een lid start**, voor de eigenaar: staat dit aan, dan wacht de Machine van een nieuw lid op je toestemming, zelfs in een gratis Fleet. Staat het uit, dan start de Machine in een gratis Fleet meteen en krijg je een melding. Een Machine die geld kost, wacht altijd totdat je het bedrag hebt bevestigd.
- **Inloggen met bedrijfsaccount**: zie hierboven.

Daaronder vind je:

- **Onlangs verwijderd**: iedereen die is verwijderd of de Fleet heeft verlaten. "Bevestigd" betekent dat hun Machine de werkgegevens heeft verwijderd en dat ze overal zijn uitgelogd. Tot die tijd staat er **In behandeling**, met de reden erbij.
- **Activiteit**: wie wat heeft gedaan en wanneer, zoals uitnodigingen, deelname, verwijderingen, rollen, gehoste Machines, facturering, gedeelde koppelingen en goedkeuringen. Ook elke keer dat ons supportteam het rapport of de logboeken van de Machine van een lid heeft ingezien. Nooit de inhoud van berichten. Met **CSV downloaden** exporteer je de gegevens. Ze worden 12 maanden bewaard.

Als je zowel een gehoste als een zelfgehoste Machine hebt, kies je met **Jouw Machine erin** in het paneel van elke Fleet welke Machine daar namens jou antwoordt. Als je zelfgehoste Machine hierdoor netwerkkosten veroorzaakt, wordt je account geopend zodat je die eerst kunt bevestigen.

Met **Fleet-instellingen** onder de naam van elke Fleet in het paneel en onder Beheren open je de instellingen van die Fleet in je account. Daar vind je de gedeelde koppelingen en, op een zelfgehoste Machine, ook de bovenstaande instellingen.

Nadat je **Stoppen met delen** hebt gekozen, wordt bij een gedeelde koppeling "Verwijderd, bevestigd" weergegeven zodra geen enkele Machine er nog toegang toe heeft.
