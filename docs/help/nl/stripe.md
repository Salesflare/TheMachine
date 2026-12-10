---
title: Stripe
area: connections
summary: Mislukte betalingen, geschillen, opzeggingen en grote nieuwe abonnementen. Stripe wordt alleen uitgelezen.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 6fa85b970e8685b0
---
## Wat Stripe uitleest

Gebeurtenissen in je Stripe-account waarvoor je mogelijk actie moet ondernemen: mislukte betalingen, geschillen, opzeggingen en grote nieuwe abonnementen, met de klant bij wie ze horen. Het e-mailadres van een klant koppelt de gebeurtenis aan die persoon en diens organisatie in de [Graph](graph.md).

Bij een mislukte betaling staat waarvoor die was (een eerste betaling, een verlenging) en wanneer Stripe het opnieuw probeert. De reden waarom de kaart is geweigerd staat er niet bij. Stripe laat die weg uit de gebeurtenis, dus open die in Stripe om de reden te bekijken.

## Wat Stripe kan doen

Niets in Stripe. Het voert nooit terugbetalingen uit, probeert betalingen niet opnieuw en wijzigt niets. De koppeling vraagt alleen leesrechten. Stripe laat dat zien voordat je de koppeling installeert.

## Stripe koppelen

Log eenvoudig in met Stripe:

1. Ga in het dashboard naar **Koppelingen**, **Klanten**, Stripe. Of ga op een gehoste Machine naar de installatiepagina op app.themachine.computer/setup en kies **Meer bronnen**, Stripe. Op je eigen computer koppel je eerst je account.
2. Druk op **Inloggen met Stripe**. Stripe vraagt welk account je wilt koppelen en laat zien wat The Machine mag uitlezen.
3. Druk op **Installeren**. Je keert terug naar waar je was en Stripe is gekoppeld.

Op je eigen computer kun je ook een beperkte sleutel plakken:

1. Maak in Stripe een beperkte sleutel aan met leesrechten voor Events, Customers en Account, en zonder rechten voor al het overige.
2. Zoek je account-ID (acct_...) onder Instellingen, Business details.
3. Open Stripe zoals hierboven (of voer `assistant connect stripe` uit), open **Of plak een beperkte sleutel**, plak de account-ID en de sleutel en druk op **Koppelen**.

Als Inloggen met Stripe op je eigen computer nog niet beschikbaar is, meldt Koppelingen dat en opent het meteen dit formulier.

## Eenmalig koppelen voor je team

In een Werk-Fleet koppelt een eigenaar of beheerder Stripe één keer en deelt die met het team:

1. Koppel Stripe op je eigen Machine (zie hierboven). In het vak **Gedeelde koppelingen** op het tabblad Fleet staat ook **Stripe koppelen**.
2. Open **Stripe delen** op het tabblad Fleet. Iedereen is geselecteerd. Deselecteer wie Stripe niet mag gebruiken. Druk op **Delen**.

De Machines van teamleden kunnen Stripe dan ook uitlezen. In Koppelingen zie je wie Stripe heeft gedeeld. Alleen beheerders van de Fleet kunnen de toegang wijzigen of stopzetten. Je Machine vernieuwt de toegang elk uur, dus zolang die uitstaat, wordt Stripe bij hen gepauzeerd. Niemand krijgt je login zelf. Als je opnieuw inlogt met Stripe, blijft de koppeling gedeeld. Meer informatie: [Fleets](fleet.md).

Heb je een geplakte sleutel gedeeld? Teamleden kunnen die nog steeds hebben. Als je met Stripe inlogt, komt die login ernaast te staan en blijft de sleutel gedeeld. Wil je overstappen? Kies **Stoppen met delen**, trek de sleutel in Stripe in en deel daarna de login.

Een teamlid dat hetzelfde Stripe-account ook zelf koppelt, leest het maar één keer uit. De gedeelde koppeling blijft dan ongebruikt.

Stripe dat is gekoppeld via een dienst waarvan één sleutel ook andere apps opent, kan niet worden gedeeld. Koppel Stripe rechtstreeks voor het team.

## Stripe verwijderen

- Ga in het dashboard naar **Koppelingen**, open Stripe en kies **Details** en daarna **Ontkoppelen**. De gegevens die al zijn opgehaald, blijven staan.
- Op een gehoste Machine staat bij Stripe waarvoor je bent ingelogd **Ontkoppelen ↗**. Daarmee open je je installatiepagina. Druk daar naast Stripe op **Verwijderen**.
- Gedeeld met een Fleet? Kies eerst **Stoppen met delen** op het tabblad Fleet.

## Toegang intrekken in Stripe

- Ingelogd met Stripe: open in Stripe Settings, Installed apps en verwijder The Machine.
- Beperkte sleutel: open in Stripe Developers, API keys en verwijder de sleutel of roteer deze.
