---
title: Stripe
area: connections
summary: Mislukte betalingen, geschillen, opzeggingen en grote nieuwe abonnementen. Hij kan alleen lezen.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 60538f290ede889c
---
## Wat hij leest

Gebeurtenissen in je Stripe-account die aandacht nodig kunnen hebben: mislukte betalingen, geschillen, opzeggingen en grote nieuwe abonnementen, met de klant bij wie ze horen. Het e-mailadres van een klant koppelt de gebeurtenis aan die persoon en diens organisatie in de [Graph](graph.md).

Bij een mislukte betaling staat waarvoor die was (een eerste betaling, een verlenging) en wanneer Stripe het opnieuw probeert. De reden waarom de kaart is geweigerd staat er niet bij: Stripe laat die weg uit de gebeurtenis. Open die in Stripe om de reden te bekijken.

In een Stripe-account dat je zelf hebt gekoppeld, wordt een mislukte betaling een to-do zodra Stripe het niet opnieuw probeert. Als er een antwoord nodig is, wordt het een geschil. Meerdere kleine gebeurtenissen kunnen samen één to-do vormen. Zolang Stripe het opnieuw probeert, of als een teamgenoot het al oppakt, verschijnt er geen to-do. Een mislukte betaling of een geschil markeert een to-do nooit als afgerond. In een account dat een teamgenoot met je deelt, is diegene aan zet.

Je Machine leest elke 15 minuten nieuwe gebeurtenissen. Druk op **Nu checken** bij **To-do's** om ze meteen te lezen.

## Wat hij kan doen

Niets in Stripe. Hij voert nooit terugbetalingen uit, probeert betalingen niet opnieuw en verandert niets. Hij vraagt alleen leestoegang aan. Stripe laat zien welke toegang dat is voordat je hem installeert.

## Koppelen

Log op de eenvoudige manier in met Stripe:

1. Ga in het dashboard naar **Koppelingen**, **Klanten** en Stripe. Op de installatiepagina van een gehoste Machine op app.themachine.computer/setup ga je naar **Meer bronnen** en Stripe. Koppel je eigen computer eerst aan je account.
2. Druk op **Inloggen met Stripe**. Stripe vraagt welk account je wilt gebruiken en laat zien wat The Machine mag lezen.
3. Druk op **Installeren**. Je keert terug naar waar je begon en Stripe is gekoppeld.

Op je eigen computer kun je ook een beperkte sleutel plakken:

1. Maak in Stripe een beperkte sleutel aan met leestoegang tot Events, Customers en Account, en zonder toegang tot al het andere. Voeg leestoegang tot Charges toe om te zien van welke klant een geschil komt.
2. Zoek je account-ID (acct_...) onder Instellingen, Bedrijfsgegevens.
3. Open Stripe zoals hierboven (of voer `assistant connect stripe` uit), open **Of plak een beperkte sleutel**, plak de account-ID en de sleutel en druk op **Koppelen**.

Als Inloggen met Stripe nog niet beschikbaar is op je eigen computer, laat Koppelingen dat weten en wordt dit formulier meteen geopend.

## Eenmalig koppelen voor je team

In een Werk-Fleet koppelt een eigenaar of beheerder Stripe één keer en deelt hij het met het team:

1. Koppel Stripe op je eigen Machine (hierboven). In het vak **Gedeelde koppelingen** op het Fleet-tabblad staat ook **Stripe koppelen**.
2. Open **Stripe delen** op het Fleet-tabblad. Iedereen is geselecteerd. Haal het vinkje weg bij iedereen die geen toegang mag krijgen. Druk op **Delen**.

Daarna kunnen de Machines van je teamgenoten Stripe ook lezen. In Koppelingen zie je wie het heeft gedeeld. Alleen de beheerders van de Fleet kunnen de toegang wijzigen of stopzetten. Je Machine vernieuwt hun toegang elk uur. Als hij uitstaat, wordt hun toegang tot Stripe gepauzeerd. Niemand krijgt je login zelf. Als je opnieuw inlogt met Stripe, blijft de koppeling gedeeld. Meer informatie: [Fleets](fleet.md).

Heb je een geplakte sleutel gedeeld? Teamgenoten hebben die mogelijk nog, dus als je inlogt met Stripe wordt die login ernaast toegevoegd en blijft de sleutel gedeeld. Als je wilt overstappen, druk je op **Stoppen met delen**, trek je de sleutel in bij Stripe en deel je daarna de login.

Als een teamgenoot hetzelfde Stripe-account ook zelf koppelt, wordt het maar één keer gelezen. De gedeelde koppeling blijft dan inactief.

Een Stripe-koppeling via een dienst waarvan één sleutel ook toegang geeft tot andere apps, kan niet worden gedeeld. Koppel Stripe rechtstreeks voor het team.

## Verwijderen

- Ga in het dashboard naar **Koppelingen**, open Stripe en kies **Details** en daarna **Ontkoppelen**. Wat al is opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op de installatiepagina op **Verwijderen** naast Stripe drukken.
- Gedeeld met een Fleet? Druk dan eerst op **Stoppen met delen** op het Fleet-tabblad.

## Toegang intrekken in Stripe

- Ingelogd met Stripe: open in Stripe Instellingen en Geïnstalleerde apps en verwijder The Machine. De toegang vervalt meteen. Op een gehoste Machine wordt Stripe daarna vanzelf ontkoppeld, meestal binnen een paar minuten. Op je eigen computer, of als je de koppeling met een Fleet deelt, blijft die in de lijst staan en wordt je gevraagd opnieuw in te loggen totdat je de koppeling zelf ontkoppelt.
- Beperkte sleutel: open in Stripe Developers en API keys en verwijder de sleutel of draai hem terug.
