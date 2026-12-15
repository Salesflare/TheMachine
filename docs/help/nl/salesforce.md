---
title: Salesforce
area: connections
summary: Deals, taken en activiteit uit Salesforce bij je mensen en projecten. Je Machine kan contactgegevens daar actueel houden als je dat aanzet.
covers: connector:salesforce
code: connectors/salesforce.py, crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: c278286d0e0e73a5
---
## Wat het leest

Nieuwe deals en deals die naar een andere fase gaan of waarvan het bedrag verandert. Je openstaande taken, telefoongesprekken en andere taken die als Gedaan zijn geregistreerd, met notities, en meetings met een beschrijving. De afgelopen 7 dagen aan gegevens wanneer je koppelt, daarna elke 15 minuten nieuwe gegevens.

Elke deal wordt een project in je Graph. De contactpersonen erop verschijnen bij hun mensen als Salesforce-contactpersoon bij hun account.

## Wat het kan wijzigen

Niets, totdat je **Contactgegevens bijwerken** aanzet. Je Salesforce-login blijft op je Machine.

## Koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup en ga naar **Meer bronnen**.
2. Open Salesforce en druk op **Salesforce koppelen**.
3. Log in bij Salesforce en geef The Machine (gemaakt door Salesflare) toestemming.

Of open in het dashboard **Koppelingen**, **Klanten**, kies Salesforce en druk op **Inloggen met Salesforce**. Op je eigen computer moet je eerst je Machine aan je account koppelen.

Je Salesforce-gebruiker heeft API-toegang nodig. De meeste edities hebben die.

## Contactgegevens bijwerken

Als je Machine nieuwere gegevens heeft over een van je Salesforce-contactpersonen, kan hij die contactpersoon daar bijwerken: functietitel, telefoonnummer en de LinkedIn-link, als je organisatie een LinkedIn-veld bij contactpersonen heeft.

1. Open Salesforce in **Koppelingen**. Open daarna **Contactgegevens bijwerken** op de kaart en druk op **Toon wat er zou veranderen**.
2. Controleer de lijst en druk op **Aanzetten** of **Niet nu**.

Wat het volgt:

- Alleen gegevens die de persoon zelf heeft opgegeven, zoals op diens LinkedIn- of Slack-profiel, of die je op diens pagina hebt gezet. Het doet nooit een gok.
- Alleen als de gegevens nieuwer zijn dan de laatste wijziging van de contactpersoon in Salesforce. Een wijziging daar heeft voorrang.
- Alleen velden waarvan de gegevens verschillen, nooit lege velden. Het wijzigt nooit het e-mailadres of de account.
- Elke wijziging verschijnt als een regel met datum op de pagina van de persoon.

Druk op **Uitzetten** om te stoppen. Een koppeling die je Fleet deelt, kan alleen lezen.

## Verwijderen

- In het dashboard: open Salesforce via **Koppelingen**, ga naar **Details** en druk op **Ontkoppelen**. Wat al is geïmporteerd, blijft staan.
- Op een gehoste Machine opent **Ontkoppelen ↗** daar je installatiepagina. Druk naast Salesforce op **Verwijderen**.

## De toegang intrekken in Salesforce

Open in Salesforce je persoonlijke instellingen en ga naar Connected Apps OAuth Usage, of vraag het aan je beheerder. Trek daar de toegang van The Machine in. Hij kan dan niets meer lezen of wijzigen.
