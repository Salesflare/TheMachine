---
title: Fleets
area: fleet
summary: Een Werk-Fleet voor je team, een Familie-Fleet voor thuis. Machines die elkaar helpen, volgens jouw deelregels.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: dac162cfc8cbd610
---
Met een Fleet werkt je Machine samen met de Machines van je team, familie of vrienden via The Machine Network. Wat ze elkaar vertellen, is end-to-end versleuteld. Je Machine antwoordt alleen volgens jouw regels.

Met versie 2 van de berichtindeling van de Network gebruiken Machines hybride post-quantumsleuteluitwisseling (X25519 + ML-KEM-768) om nieuwe berichten te beschermen als iemand ze opslaat om later te ontsleutelen. Oudere Machines kunnen nog steeds berichten ontvangen met versie 1, dat alleen X25519 gebruikt.

## Soorten Fleet

- **Werk-Fleet**: je team. Draag werk over, vraag wie iemand kent, krijg introducties en ontvang een teambrief.
- **Familie-Fleet**: maximaal 6 mensen. Gedeelde to-do's en plannen voor momenten waarop iedereen kan, en vragen aan elkaars Machine. Gratis; voor gehoste Machines in de Fleet geldt een familietarief. Zie [Familie](family.md).
- **Vrienden**: iedereen op The Machine, één voor één. Gratis. Zie [Vrienden](friends.md).

## Het tabblad Fleet

Het verschijnt zodra je lid bent van een Fleet, met een paneel voor elke Fleet, gevolgd door Vrienden, Network, Delen en Activiteit. Eigenaren en beheerders zien ook **Beheren**. Een Werk-Fleet die zijn Graph deelt, heeft ook **Wat gedeeld wordt**.

## Kosten, een Fleet verlaten en een Fleet starten

Onder de naam van elke Fleet toont **Wat het kost** hoeveel plaatsen er zijn, wie voor je Machine betaalt en, voor de eigenaar, de betaalkaart en facturen van de Fleet. Met **Deze Fleet verlaten** verlaat je de Fleet. Een eigenaar draagt de Fleet eerst over aan iemand anders. Met **Nog een Fleet starten** start je een nieuwe Fleet.

Elke optie opent dat onderdeel van je account. Als de prijs verandert, zie je eerst het bedrag dat je moet bevestigen. Op een zelfgehoste Machine openen de opties je account in een nieuw tabblad, waar je inlogt.

Als je een Werk-Fleet verlaat, verwijdert je Machine de werkgegevens van dat bedrijf en de inzichten die hij daaruit heeft opgedaan. Inzichten die alleen gaan over hoe je werkt en niets over het bedrijf noemen, blijven 7 dagen onder **Van werk dat je hebt verlaten** bij Leren staan. Je kunt ze houden of verwijderen. Inzichten waarover je Machine twijfelt, worden samen met de rest verwijderd.

## Vraag het aan je Fleet

Vraag 'wie kent iemand bij Acme?' via het tabblad Fleet, of kies **Vraag het aan de Fleet** bij een organisatie in de [Graph](graph.md). De Machine van elke teamgenoot antwoordt volgens diens eigen deelregels en vraagt diegene eerst om toestemming als de regel dat voorschrijft.

Gebruik voor andere vragen **Vraag maar raak** in het paneel van je Werk-Fleet. Elke teamgenoot krijgt een conceptantwoord op basis van diens eigen werkaccounts. Er wordt pas iets teruggestuurd als diegene het verstuurt. Het concept bevat alleen informatie uit wat diegene heeft geschreven of besproken. Binnengekomen e-mail die diegene alleen heeft ontvangen, zoals een nieuwsbrief of een CC, wordt wel gevonden, maar levert geen concept op.

## Automatische antwoorden in een Werk-Fleet

In een Standaard-Werk-Fleet beantwoordt je Machine uit zichzelf drie soorten vragen van teamgenoten: **wie iemand kent**, **meetingcontext** ('wie is deze gast?') en **wie gedeelde e-mails afhandelt**. Hij gebruikt alleen wat de [Team-Graph](team-graph.md) al met je team deelt, nooit privé-, persoonlijke of gevoelige gesprekken. Elk antwoord verschijnt op het tabblad Fleet, onder **Activiteit**.

Zet een regel op **Nooit** onder **Delen** om dit uit te schakelen. Een regel die is opgeslagen als **Vraag het me eerst** werkt als **Altijd**, behalve na een herstel dat je hebt gekozen uit te voeren zonder een logboek dat je Machine kan vertrouwen. In dat geval blijft de regel op **Vraag het me eerst** staan totdat je hem **Houden** of **Terugzetten** hebt gekozen onder **Back-up**. Zolang delen via Team-Graph uitstaat, vraagt je Machine je eerst wie iemand kent en naar meetingcontext.

Voorzichtige Werk-Fleets, Vrienden en Familie vragen het je nog steeds eerst. Voor warme introducties, overdrachten en gratis vragen gelden hun eigen regels.

## Inzichten van het team

Je Machine noteert hoe je team werkt op basis van klantgesprekken die de Team-Graph al deelt, maximaal één keer per dag. Bijvoorbeeld: 'Terugbetalingsverzoeken worden beantwoord vanuit de support-inbox met de terugbetalingssjabloon.' Ze verschijnen in het paneel van je Werk-Fleet onder **Inzichten van het team**, voor iedereen in de Fleet. Elk inzicht wordt ook vastgelegd onder **Activiteit**. Er wordt niemand eerst om toestemming gevraagd.

- Alleen gesprekken waaraan iemand van je team heeft bijgedragen. Nooit privé-, persoonlijke of gevoelige gesprekken.
- Alleen informatie die voor meerdere klanten geldt: een proces, tool, schrijfstijl of wie wat afhandelt. Nooit iets over één klant, feedback over je eigen product of namen, adressen, nummers of citaten.
- Inzichten waar je Machine over twijfelt, worden weggelaten.

Je Machine gebruikt relevante inzichten wanneer hij een zakelijke to-do voor dit bedrijf maakt. Je eigen feiten, regels en skills gaan voor. Persoonlijke to-do's gebruiken deze inzichten nooit. Bij een to-do waarvoor een inzicht is gebruikt, staat dat erbij, bijvoorbeeld: 'Teaminzicht gebruikt: terugbetalingen worden vanuit de support-inbox verstuurd.' Tik daar op **Verwijderen** om het inzicht voor de hele Fleet te verwijderen.

Iedereen in de Fleet kan een inzicht **Verwijderen**. Het verdwijnt voor iedereen en wordt niet opnieuw aangemaakt. Schakel **Aanbieden om inzichten te delen** uit via Instellingen, Beveiliging om dit te stoppen. Voorzichtige Werk-Fleets krijgen geen inzichten.

## Teambrief

Kies **Dagelijks** of **Wekelijks** voor **Teambrief** op het tabblad Fleet, onder **Delen**. Je Machine vraagt dan de Machines van je teamgenoten om aantallen en datums. Zaken die je aandacht nodig hebben, verschijnen onder Werk bij To-do's: een klant die op een teamgenoot wacht, een bedrijf waar al minstens twee weken niets is gebeurd, twee teamgenoten die dezelfde mensen aanschrijven of een gedeelde meeting.

- In een to-do staat op wie je wacht, sinds wanneer, wat diegene heeft gevraagd en wat er op het spel staat, zoals een lopend project. Als er niets concreets te melden is, blijft het een regel in de brief en wordt het geen to-do.
- Het bedrijf en de teamgenoten linken naar hun pagina's. **Details** toont wat ze hebben geschreven (tik erop om het te lezen), wat er op het spel staat, wie van het team contact heeft en hun nieuwste gesprekken, maar alleen wat de [Team-Graph](team-graph.md) deelt.
- Als wat de teamgenoot heeft geschreven alleen in diens e-mail staat, vermeldt de to-do wie je ernaar kunt vragen.
- **Het team vragen** stuurt hun een vooraf ingevulde vraag. Hun antwoorden verschijnen bij de to-do.
- **Niet nodig** sluit de to-do af en de brief leert ervan. De to-do verschijnt alleen opnieuw als er iets nieuws is.
- Als iemand antwoordt of ermee aan de slag gaat, wordt de to-do automatisch afgesloten. Een to-do over een bedrijf waarvoor je al een to-do hebt, wordt daaraan toegevoegd.

## Briefingverzoeken

Een teamgenoot met de teambrief ingeschakeld vraagt je Machine elke ochtend om aantallen en datums. In een Werk-Fleet antwoordt je Machine automatisch, alleen met wat de [Team-Graph](team-graph.md) al deelt. Hij antwoordt niet zolang delen via Team-Graph uitstaat. Elk antwoord verschijnt op het tabblad Fleet, onder **Activiteit**, nooit als to-do of melding.

Schakel **Mijn briefingfeiten delen met het team** uit op het tabblad Fleet, onder **Delen**, om dit te stoppen. In de brief staat dan dat je niet hebt geantwoord.

In een Voorzichtige Fleet verschijnen verzoeken op het tabblad Fleet, onder **Briefingverzoeken**. Kies **Eén keer delen**, **Altijd delen**, **Weigeren** of **Nooit**. Er wordt niets gedeeld voordat je een keuze maakt. Verzoeken waarop je niet reageert, verlopen.

## Team-Graph

In een Werk-Fleet wordt klantwerk na jouw controle met je team gedeeld. Zie [Team-Graph](team-graph.md).

## Gedeelde koppelingen

Eigenaren en beheerders van een Fleet stellen Stripe en Intercom in en beheren die via **Gedeelde koppelingen** op het tabblad Fleet. Ontvangers hebben alleen-lezen toegang en kunnen zien wie die heeft gegeven. Zie [Stripe](stripe.md) en [Intercom](intercom.md) voor instellen en verwijderen.

Controleer de e-mailadressen van accounts wanneer je ontvangers kiest. De badges **Beheerder** en **Eigenaar** komen overeen met de lijst Mensen.

## Wat je Machine beantwoordt

Stel dit per Fleet in via het paneel Delen. Zie [Deelregels](sharing-rules.md). **Instellingen** bevat een snelkoppeling: **Fleet-regels**.

## Inloggen met bedrijfsaccount

Laat teamgenoten lid worden met hun bedrijfsaccount. In een gehoste Werk-Fleet kan een eigenaar of beheerder die is ingelogd met Google Workspace of Microsoft 365 **Inloggen met bedrijfsaccount** inschakelen via **Beheren** op het tabblad Fleet of op de accountpagina.

Teamgenoten die inloggen met dat bedrijfsdomein zien bovenaan hun tabblad Fleet **Lidmaatschap aanvragen**. Een eigenaar of beheerder moet elk verzoek **Goedkeuren**. **Niet nu** verbergt de optie tijdelijk. Persoonlijke Gmail- en Outlook.com-accounts tellen nooit mee.

Als je iemand uit de Fleet verwijdert, wordt diegene overal uitgelogd.

Zie [Abonnementen en facturatie](plans-and-billing.md) en [Vrienden en het Network](friends.md) als je lid wilt worden van een Fleet, er een wilt starten of een Machine op je eigen computer wilt koppelen.

## Voor eigenaren en beheerders

**Beheren** op het tabblad Fleet toont elke Fleet die je beheert, met de leden, hun rollen en de uitnodigingen. Op een gehoste Machine kun je daar mensen uitnodigen, rollen wijzigen, mensen verwijderen en lidmaatschapsverzoeken beantwoorden. Als een wijziging invloed heeft op de prijs, wordt je account geopend zodat je de wijziging eerst kunt bevestigen. Op een zelfgehoste Machine zie je wie er lid is, met een link naar de instellingen van die Fleet in je account. Daar beheer je de leden en uitnodigingen.

Op een gehoste Machine bevat Beheren ook de instellingen van elke Fleet, met voor elk ervan een schakelaar:

- **Voorzichtige beveiliging**: zie [Beveiligingsniveaus](security-levels.md). Als je dit inschakelt, wordt eerst om toestemming gevraagd.
- **Vraag het me voordat de Machine van een lid wordt gestart**, voor de eigenaar: als dit is ingeschakeld, wacht de Machine van een nieuw lid op jouw toestemming, ook in een gratis Fleet. Als het is uitgeschakeld, start de Machine in een gratis Fleet meteen en krijg je bericht. Een Machine waarvoor je moet betalen, wacht altijd totdat je het bedrag hebt bevestigd.
- **Inloggen met bedrijfsaccount**: zie hierboven.

Daaronder vind je:

- **Onlangs verwijderd**: iedereen die is verwijderd of de Fleet heeft verlaten. 'Bevestigd' betekent dat de Machine van die persoon de werkgegevens heeft verwijderd en diegene overal is uitgelogd. Tot die tijd staat er **In behandeling** met de reden.
- **Activiteit**: wie wat wanneer heeft gedaan, zoals uitnodigingen, lidmaatschappen, verwijderingen, rollen, gehoste Machines, facturering, gedeelde koppelingen en goedkeuringen. Ook elke keer dat ons supportteam het Machine-rapport of de logboeken van een lid heeft gelezen. Nooit de inhoud van berichten. Met **CSV downloaden** exporteer je de gegevens. Ze worden 12 maanden bewaard.

Als je zowel een gehoste als een zelfgehoste Machine hebt, kun je met **Jouw Machine erin** in het paneel van elke Fleet kiezen welke Machine daar namens jou antwoordt. Als een zelfgehoste Machine extra kosten voor Network met zich meebrengt, wordt je account geopend zodat je die eerst kunt bevestigen.

**Fleet-instellingen** onder de naam van elke Fleet in het paneel en in Beheren opent de instellingen van die Fleet in je account. Je vindt er de gedeelde koppelingen en, op een zelfgehoste Machine, ook de bovenstaande instellingen.

Na **Stoppen met delen** staat er bij een gedeelde koppeling 'Verwijderd, bevestigd' zodra geen enkele Machine er meer toegang toe heeft.
