---
title: Salesforce
area: connections
summary: Deals, taken en activiteit uit Salesforce bij je personen en projecten. Als je dit aanzet, kan The Machine daar contactgegevens bijwerken.
covers: connector:salesforce
code: connectors/salesforce.py, machine/people/crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: 9d1d70dab167ed04
---
## Wat het leest

Nieuwe deals en deals die naar een andere fase gaan of waarvan het bedrag verandert. Je openstaande taken, telefoongesprekken en andere taken die als gedaan zijn geregistreerd, met notities, en meetings met een beschrijving. De laatste 7 dagen op het moment dat je koppelt, daarna elke 15 minuten nieuwe gegevens.

Elke deal wordt een project in je Graph. De contactpersonen erbij verschijnen bij hun persoonspagina, als Salesforce-contactpersoon bij hun account.

## Wat het kan aanpassen

Niets, totdat je **Contactgegevens bijwerken** aanzet. Je Salesforce-login blijft op je Machine.

## Koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup en ga naar **Meer bronnen**.
2. Open Salesforce en klik op **Salesforce koppelen**.
3. Log in bij Salesforce en geef The Machine (gemaakt door Salesflare) toestemming.

Of in het dashboard: **Koppelingen**, **Klanten**, kies Salesforce en klik op **Inloggen met Salesforce**. Op je eigen computer koppel je eerst je account.

Je Salesforce-gebruiker heeft API-toegang nodig. Die is inbegrepen bij de meeste edities.

## Contactgegevens bijwerken

Als je Machine nieuwere gegevens heeft over een van je Salesforce-contactpersonen, kan hij die daar bijwerken: functietitel, telefoonnummer en de LinkedIn-link, als je organisatie een LinkedIn-veld voor contactpersonen heeft.

1. Open Salesforce in **Koppelingen**. Klik daarna op **Contactgegevens bijwerken** op de kaart en vervolgens op **Toon wat er zou veranderen**.
2. Controleer de lijst en klik op **Aanzetten** of **Niet nu**.

Waar de functie zich aan houdt:

- Alleen gegevens in de eigen woorden van de persoon, zoals op diens LinkedIn- of Slack-profiel, of gegevens die je op de persoonspagina hebt ingesteld. Nooit een vermoeden.
- Alleen als de gegevens nieuwer zijn dan de laatste wijziging van de contactpersoon in Salesforce. Een wijziging daar gaat voor.
- Alleen velden die verschillen, en nooit een leeg veld. Het e-mailadres en account worden nooit aangepast.
- Elke wijziging verschijnt als een gedateerde regel op de persoonspagina.

Klik op **Uitzetten** om te stoppen. Een koppeling die je Fleet deelt, kan alleen lezen.

## Verwijderen

- In het dashboard: open Salesforce via **Koppelingen**, kies **Details** en klik op **Ontkoppelen**. Gegevens die al zijn geïmporteerd, blijven staan.
- Op een gehoste Machine kun je ook op **Verwijderen** naast Salesforce op je installatiepagina klikken.

## Toegang intrekken in Salesforce

Open in Salesforce je persoonlijke instellingen en ga naar Connected Apps OAuth Usage. Je kunt ook je beheerder vragen om The Machine de toegang te ontzeggen. Daarna kan hij niets meer lezen of aanpassen.
