---
title: Salesforce
area: connections
summary: Deals, taken en activiteiten uit Salesforce bij je personen en projecten. Als je dat aanzet, kan The Machine daar ook contactgegevens bijwerken.
covers: connector:salesforce
code: connectors/salesforce.py, machine/people/crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: 1df4c098db540112
---
## Wat The Machine leest

Nieuwe deals en deals die naar een andere fase gaan of waarvan het bedrag verandert. Je openstaande taken, gesprekken en andere taken die als voltooid zijn geregistreerd, met notities, en meetings met een beschrijving. De laatste 7 dagen op het moment dat je koppelt, daarna elke 15 minuten nieuwe items.

Elke deal wordt een project in je Graph. De contacten bij de deal verschijnen bij de bijbehorende personen, als Salesforce-contact bij hun account.

## Wat The Machine kan wijzigen

Niets, totdat je **Contactgegevens bijwerken** aanzet. Je Salesforce-login blijft op je Machine.

## Koppelen

Op een gehoste Machine:

1. Open je installatiepagina via app.themachine.computer/setup en ga naar **Meer bronnen**.
2. Open Salesforce en klik op **Salesforce koppelen**.
3. Log in bij Salesforce en geef The Machine (gemaakt door Salesflare) toestemming.

Of open in het dashboard **Koppelingen**, kies **Klanten**, selecteer Salesforce en klik op **Inloggen met Salesforce**. Op je eigen computer moet je eerst je account koppelen.

Je Salesforce-gebruiker heeft API-toegang nodig. Die is bij de meeste edities inbegrepen.

## Contactgegevens bijwerken

Als je Machine nieuwere gegevens heeft over een van je Salesforce-contacten, kan hij die contactgegevens daar bijwerken: functietitel, telefoonnummer en de LinkedIn-link als je organisatie een LinkedIn-veld voor contacten heeft.

1. Open Salesforce onder **Koppelingen**, kies **Contactgegevens bijwerken** op de kaart en klik op **Toon wat er zou veranderen**.
2. Controleer de lijst en klik op **Aanzetten** of **Niet nu**.

Hierbij gelden deze regels:

- Alleen gegevens die de persoon zelf heeft opgegeven, zoals op diens LinkedIn- of Slack-profiel, of gegevens die je op de pagina van die persoon hebt ingesteld. Nooit een gok.
- Alleen als de gegevens nieuwer zijn dan de laatste wijziging van het contact in Salesforce. Een wijziging in Salesforce gaat voor.
- Alleen velden waarvan de gegevens verschillen, en nooit een leeg veld. Het e-mailadres en de account worden nooit gewijzigd.
- Elke wijziging verschijnt als regel met datum op de pagina van de persoon.

Klik op **Uitzetten** om te stoppen. Een koppeling die je Fleet deelt, kan alleen lezen.

## Salesforce verwijderen

- In het dashboard: open Salesforce onder **Koppelingen**, kies **Details** en klik op **Ontkoppelen**. De gegevens die al zijn opgehaald, blijven staan.
- Op een gehoste Machine opent **Ontkoppelen ↗** je installatiepagina. Klik daar naast Salesforce op **Verwijderen**.

## Toegang intrekken in Salesforce

Open in Salesforce je persoonlijke instellingen en ga naar Connected Apps OAuth Usage. Je kunt ook je beheerder vragen The Machine daar in te trekken. Daarna kan The Machine niets meer lezen of wijzigen.
