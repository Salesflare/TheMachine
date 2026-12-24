---
title: Stripe
area: connections
summary: Mislukte betalingen, geschillen, opzeggingen en grote nieuwe abonnementen. De koppeling leest alleen mee.
covers: connector:stripe
code: connectors/stripe.py, machine/fleet/shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 7380af1e4ab5a608
---
## Wat wordt gelezen

Gebeurtenissen in je Stripe-account die mogelijk aandacht vragen: mislukte betalingen, geschillen, opzeggingen en grote nieuwe abonnementen, met de klant bij wie ze horen. Het e-mailadres van een klant koppelt de gebeurtenis aan die persoon en diens organisatie in de [Graph](graph.md).

Bij een mislukte betaling staat waarvoor die was, bijvoorbeeld een eerste betaling of een verlenging, en wanneer Stripe het opnieuw probeert. Er staat niet bij waarom de kaart is geweigerd. Stripe vermeldt dat niet bij de gebeurtenis, dus open die in Stripe om de reden te zien.

In een Stripe-account dat je zelf hebt gekoppeld, wordt een mislukte betaling een to-do als Stripe het niet opnieuw probeert, en een geschil als er een reactie nodig is. Meerdere kleine gebeurtenissen kunnen samen één to-do vormen. Zolang Stripe het nog opnieuw probeert, of als een teamgenoot er al mee bezig is, hoort er geen to-do te zijn. Een mislukte betaling of een geschil markeert een to-do nooit als gedaan. In een account dat een teamgenoot met je deelt, moet die teamgenoot actie ondernemen.

Je Machine leest elke 15 minuten nieuwe gebeurtenissen. Wil je ze meteen lezen? Druk dan op **Nu checken** bij **To-do's**.

## Wat ermee kan

Niets in Stripe. De koppeling betaalt nooit terug, probeert nooit opnieuw en wijzigt niets. Hij vraagt alleen leestoegang aan. Stripe laat zien welke toegang dat is voordat je de koppeling installeert.

## Koppelen

Log op de eenvoudige manier in met Stripe:

1. In het dashboard: **Koppelingen**, **Klanten**, Stripe. Of op de installatiepagina van een gehoste Machine op app.themachine.computer/setup: **Meer bronnen**, Stripe. Op je eigen computer koppel je je Machine eerst aan je account.
2. Druk op **Inloggen met Stripe**. Stripe vraagt welk account je wilt gebruiken en laat zien wat The Machine mag lezen.
3. Druk op **Installeren**. Je keert terug naar waar je was en Stripe is gekoppeld.

Op je eigen computer kun je ook een beperkte sleutel plakken:

1. Maak in Stripe een beperkte sleutel met leestoegang voor Events, Customers en Account, en zonder toegang voor al het andere. Voeg leestoegang voor Charges toe om te zien van welke klant een geschil komt.
2. Zoek je account-ID (acct_...) onder Settings, Business details.
3. Open Stripe zoals hierboven (of voer `assistant connect stripe` uit), open **Of plak een beperkte sleutel**, plak het account-ID en de sleutel en druk op **Koppelen**.

Op je eigen computer geeft Koppelingen aan wanneer Inloggen met Stripe nog niet beschikbaar is en opent het dit formulier meteen.

## Eén keer koppelen voor je team

In een Werk-Fleet koppelt een eigenaar of beheerder Stripe één keer en deelt de koppeling met het team:

1. Koppel Stripe op je eigen Machine (zie hierboven). In het vak **Gedeelde koppelingen** op het tabblad Fleet staat ook **Stripe koppelen**.
2. Open op het tabblad Fleet **Stripe delen**. Iedereen is geselecteerd. Haal het vinkje weg bij wie de koppeling niet mag krijgen. Druk op **Delen**.

De Machine van elke teamgenoot kan Stripe dan ook lezen. Koppelingen laat zien wie de koppeling heeft gedeeld. Alleen beheerders van de Fleet kunnen die wijzigen of stopzetten. Je Machine vernieuwt hun toegang elk uur. Als hij uitstaat, wordt hun Stripe-toegang gepauzeerd. Niemand krijgt je login zelf. Als je opnieuw inlogt met Stripe, blijft de koppeling gedeeld. Meer informatie: [Fleets](fleet.md).

Heb je een geplakte sleutel gedeeld? Teamgenoten kunnen die nog in bezit hebben. Als je inlogt met Stripe, wordt de login naast de sleutel toegevoegd en blijft de sleutel gedeeld. Wil je overstappen? Druk op **Stoppen met delen**, trek de sleutel in Stripe in en deel daarna de login.

Als een teamgenoot hetzelfde Stripe-account zelf ook koppelt, wordt het maar één keer gelezen. De gedeelde koppeling blijft ongebruikt.

Een Stripe-koppeling via een service waarvan één sleutel ook toegang geeft tot andere apps, kan niet worden gedeeld. Koppel Stripe rechtstreeks voor het team.

## Verwijderen

- In het dashboard: **Koppelingen**, open Stripe, **Details** en daarna **Ontkoppelen**. Gegevens die al zijn opgehaald, blijven staan.
  Koppel hetzelfde account opnieuw en het gaat verder waar het was. Er wordt niets dubbel opgehaald.
- Op een gehoste Machine kun je ook op **Verwijderen** ernaast drukken op je installatiepagina.
- Gedeeld met een Fleet? Druk dan eerst op **Stoppen met delen** op het tabblad Fleet.

## Intrekken in Stripe

- Ingelogd met Stripe: open in Stripe Settings, Installed apps en verwijder The Machine. De toegang wordt meteen beëindigd. Op een gehoste Machine wordt Stripe daarna vanzelf ontkoppeld, meestal binnen een paar minuten. Op je eigen computer, of als je de koppeling met een Fleet deelt, blijft die in de lijst staan en wordt gevraagd om opnieuw in te loggen totdat je de koppeling ontkoppelt.
- Beperkte sleutel: open in Stripe Developers, API keys en verwijder de sleutel of roteer die.
