---
title: Stripe
area: connections
summary: Mislukte betalingen, geschillen, opzeggingen en grote nieuwe abonnementen. Je Machine kan alleen lezen.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: cc1d97a4e09c2569
---
## Wat je Machine leest

Gebeurtenissen in je Stripe-account die mogelijk je aandacht nodig hebben: mislukte betalingen, geschillen, opzeggingen en grote nieuwe abonnementen, met de klant bij wie ze horen. Het e-mailadres van een klant koppelt de gebeurtenis aan die persoon en diens organisatie in de [Graph](graph.md).

Bij een mislukte betaling staat waarvoor die was (een eerste betaling, een verlenging) en wanneer Stripe het opnieuw probeert. De reden waarom de kaart is geweigerd staat er niet bij: die informatie ontbreekt in de gebeurtenis van Stripe. Open de gebeurtenis in Stripe om de reden te bekijken.

In een Stripe-account dat je zelf hebt gekoppeld, wordt een mislukte betaling een to-do als Stripe het niet opnieuw probeert, en een geschil als er een reactie nodig is. Meerdere kleine gebeurtenissen kunnen samen één to-do vormen. Zolang Stripe het nog opnieuw probeert, of als een teamgenoot er al mee bezig is, verschijnt er geen to-do. Een mislukte betaling of een geschil markeert een to-do nooit als Gedaan. In een account dat een teamgenoot met je deelt, is het aan diegene om actie te ondernemen.

Je Machine leest elke 15 minuten nieuwe gebeurtenissen. Wil je ze meteen lezen, druk dan op **Nu checken** bij **To-do's**.

## Wat je Machine kan doen

Niets in Stripe. Je Machine betaalt nooit terug, probeert niets opnieuw en wijzigt niets. Hij vraagt alleen leestoegang aan. Stripe laat zien welke toegang dat is voordat je hem installeert.

## Koppelen

Log in bij Stripe. Dat is de makkelijkste manier:

1. Open in het dashboard **Koppelingen**, **Klanten** en Stripe. Of open op een gehoste Machine de installatiepagina via app.themachine.computer/setup en kies **Meer bronnen** en Stripe. Op je eigen computer moet je je Machine eerst aan je account koppelen.
2. Druk op **Inloggen met Stripe**. Stripe vraagt welk account je wilt gebruiken en laat zien wat The Machine mag lezen.
3. Druk op **Installeren**. Je keert terug naar waar je begon en Stripe is gekoppeld.

Op je eigen computer kun je ook een beperkte sleutel plakken:

1. Maak in Stripe een beperkte sleutel aan met leestoegang voor Events, Customers en Account, en zonder toegang voor al het andere. Voeg leestoegang voor Charges toe om te zien van welke klant een geschil afkomstig is.
2. Zoek je account-ID (acct_...) onder Instellingen, Bedrijfsgegevens.
3. Open Stripe zoals hierboven (of voer `assistant connect stripe` uit), open **Of plak een beperkte sleutel**, plak de account-ID en de sleutel en druk op **Koppelen**.

Op je eigen computer laat Koppelingen het weten als Inloggen met Stripe nog niet beschikbaar is. Het formulier wordt dan meteen geopend.

## Eén keer koppelen voor je team

In een Werk-Fleet koppelt een eigenaar of beheerder Stripe één keer en deelt die koppeling met het team:

1. Koppel Stripe op je eigen Machine (hierboven). In het vak **Gedeelde koppelingen** op het tabblad Fleet staat ook **Stripe koppelen**.
2. Open **Stripe delen** op het tabblad Fleet. Iedereen is geselecteerd. Schakel de teamgenoten uit die geen toegang mogen krijgen. Druk op **Delen**.

De Machines van je teamgenoten kunnen Stripe dan ook lezen. Bij Koppelingen staat wie Stripe heeft gedeeld. Alleen de beheerders van de Fleet kunnen de deling wijzigen of stopzetten. Je Machine verlengt hun toegang elk uur. Als hij uitstaat, wordt hun toegang tot Stripe dus gepauzeerd. Niemand krijgt je inloggegevens. Als je opnieuw inlogt bij Stripe, blijft de koppeling gedeeld. Meer informatie: [Fleets](fleet.md).

Een sleutel gedeeld die je zelf hebt geplakt? Je teamgenoten kunnen die sleutel nog steeds hebben. Als je inlogt bij Stripe, wordt die login naast de sleutel toegevoegd en blijft de sleutel gedeeld. Wil je overstappen, kies dan **Stoppen met delen**, trek de sleutel in bij Stripe en deel daarna de login.

Als een teamgenoot hetzelfde Stripe-account zelf ook koppelt, wordt het maar één keer gelezen. De gedeelde koppeling blijft dan ongebruikt.

Een Stripe-account dat is gekoppeld via een dienst waarvan één sleutel ook andere apps opent, kan niet worden gedeeld. Koppel Stripe rechtstreeks voor het team.

## Loskoppelen

- Open in het dashboard **Koppelingen**, open Stripe en kies **Details** en daarna **Ontkoppelen**. Wat al is opgehaald, blijft staan.
  Koppel je hetzelfde account opnieuw, dan gaat het verder waar het was gebleven. Er wordt niets dubbel opgehaald.
- Op een gehoste Machine kun je ook op je installatiepagina op **Verwijderen** naast Stripe drukken.
- Gedeeld met een Fleet? Kies dan eerst **Stoppen met delen** op het tabblad Fleet.

## Toegang intrekken in Stripe

- Ingelogd met Stripe: open in Stripe Instellingen en Geïnstalleerde apps en verwijder The Machine. De toegang wordt meteen ingetrokken. Op een gehoste Machine wordt Stripe daarna vanzelf losgekoppeld, meestal binnen een paar minuten. Op je eigen computer, of als je de koppeling met een Fleet deelt, blijft Stripe in de lijst staan en vraagt je Machine je opnieuw in te loggen totdat je de koppeling loskoppelt.
- Beperkte sleutel: open in Stripe Developers en API keys en verwijder de sleutel of roteer hem.
