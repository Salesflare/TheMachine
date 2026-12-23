---
title: Stripe
area: connections
summary: Mislukte betalingen, geschillen, opzeggingen en grote nieuwe abonnementen. De koppeling kan alleen gegevens lezen.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 73bfc4b90c338b08
---
## Wat de koppeling leest

Gebeurtenissen in je Stripe-account die mogelijk aandacht nodig hebben: mislukte betalingen, geschillen, opzeggingen en grote nieuwe abonnementen, met de klant die erbij hoort. Het e-mailadres van een klant koppelt de gebeurtenis aan die persoon en diens organisatie in de [Graph](graph.md).

Bij een mislukte betaling staat waarvoor die was (een eerste betaling, een verlenging) en wanneer Stripe het opnieuw probeert. De reden waarom de kaart is geweigerd staat er niet bij. Stripe laat die weg uit de gebeurtenis, dus open de gebeurtenis in Stripe om de reden te bekijken.

Je Machine leest elke 15 minuten nieuwe gebeurtenissen. Wil je ze meteen lezen, druk dan op **Nu checken** bij **To-do's**.

## Wat de koppeling kan doen

Niets in Stripe. De koppeling betaalt nooit terug, probeert betalingen nooit opnieuw en verandert niets. Hij vraagt alleen leestoegang aan. Stripe laat dat zien voordat je de koppeling installeert.

## Koppelen

Log eenvoudig in met Stripe:

1. Ga in het dashboard naar **Koppelingen**, **Klanten**, Stripe. Of ga op een gehoste Machine naar de installatiepagina op app.themachine.computer/setup en kies **Meer bronnen**, Stripe. Koppel je eigen computer eerst aan je account.
2. Druk op **Inloggen met Stripe**. Stripe vraagt welk account je wilt gebruiken en laat zien wat The Machine mag lezen.
3. Druk op **Installeren**. Je keert terug naar waar je begon en Stripe is gekoppeld.

Op je eigen computer kun je ook een beperkte sleutel plakken:

1. Maak in Stripe een beperkte sleutel aan met leestoegang voor Events, Customers en Account, en Geen toegang voor al het andere.
2. Je vindt je account-ID (acct_...) onder Settings, Business details.
3. Open Stripe zoals hierboven (of voer `assistant connect stripe` uit), open **Of plak een beperkte sleutel**, plak de account-ID en de sleutel en druk op **Koppelen**.

Als **Inloggen met Stripe** op je eigen computer nog niet beschikbaar is, laat Koppelingen dat weten en opent het formulier meteen.

## Eén keer koppelen voor je team

In een Werk-Fleet koppelt een eigenaar of beheerder Stripe één keer en deelt de koppeling met het team:

1. Koppel Stripe op je eigen Machine (zie hierboven). In het vak **Gedeelde koppelingen** op het tabblad Fleet staat ook **Stripe koppelen**.
2. Open op het tabblad Fleet **Stripe delen**. Iedereen is aangevinkt. Haal het vinkje weg bij wie de koppeling niet moet krijgen. Druk op **Delen**.

De Machines van je teamgenoten kunnen Stripe dan ook lezen. Bij Koppelingen zie je wie de koppeling heeft gedeeld. Alleen beheerders van de Fleet kunnen de koppeling wijzigen of stoppen. Je Machine vernieuwt elk uur hun toegang. Als hij uitstaat, wordt hun Stripe-toegang dus onderbroken. Niemand krijgt je login zelf. Als je opnieuw inlogt met Stripe, blijft de koppeling gedeeld. Meer informatie: [Fleets](fleet.md).

Heb je een geplakte sleutel gedeeld? Teamgenoten hebben die mogelijk nog, dus als je inlogt met Stripe wordt die login naast de sleutel toegevoegd en blijft de sleutel gedeeld. Wil je overstappen, druk dan op **Stoppen met delen**, trek de sleutel in bij Stripe en deel daarna de login.

Als een teamgenoot hetzelfde Stripe-account ook zelf koppelt, worden de gegevens maar één keer gelezen. De gedeelde koppeling blijft dan ongebruikt.

Een Stripe-koppeling via een dienst waarvan één sleutel ook andere apps opent, kun je niet delen. Koppel Stripe rechtstreeks voor het team.

## De koppeling verwijderen

- Ga in het dashboard naar **Koppelingen**, open Stripe en kies **Details** en daarna **Ontkoppelen**. De gegevens die al zijn binnengehaald, blijven staan.
- Op een gehoste Machine kun je ook op de installatiepagina naast Stripe op **Verwijderen** drukken.
- Gedeeld met een Fleet? Druk dan eerst op **Stoppen met delen** op het tabblad Fleet.

## De toegang intrekken in Stripe

- Ingelogd met Stripe: open in Stripe Settings, Installed apps en verwijder The Machine. De toegang stopt meteen. Op een gehoste Machine wordt Stripe daarna automatisch ontkoppeld, meestal binnen een paar minuten. Op je eigen computer, of als je de koppeling met een Fleet deelt, blijft hij in de lijst staan en vraagt hij je opnieuw in te loggen tot je hem ontkoppelt.
- Beperkte sleutel: open in Stripe Developers, API keys en verwijder de sleutel of rol hem.
