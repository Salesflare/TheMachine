---
title: LeadDelta
area: connections
summary: E-mailadressen, telefoonnummers en functies van je LinkedIn-connecties, toegevoegd aan mensen die je al kent. Alleen-lezen.
covers: connector:leaddelta
code: connectors/leaddelta.py, leaddelta_people.py, onboarding.py
site: Connect, More sources, Remove
translated: 035b7772da8d22e2
---
## Wat het leest

Je LinkedIn-connecties zoals LeadDelta ze bewaart: naam, e-mailadressen, telefoonnummer, functietitel, bedrijf en locatie. Ongeveer één keer per dag leest het de hele lijst.

Het voegt gegevens toe aan mensen die al in je [Graph](graph.md) staan en voegt nooit nieuwe mensen toe. Eerst wordt er gekoppeld op e-mailadres. Als dat niet kan, wordt er op naam gekoppeld als die naam maar bij één persoon in je Graph en één connectie voorkomt. Bij een match worden de functietitel, het bedrijf, de locatie, het telefoonnummer en de e-mailadressen toegevoegd. Zo wordt een later e-mailbericht van die persoon vanaf het eerste bericht aan de juiste persoon gekoppeld.

Als iemands functietitel of bedrijf verandert, staat dat één keer op de pagina van die persoon, op dezelfde regel die LinkedIn-connecties schrijven. Het haalt geen berichten op en maakt geen to-do's aan.

## Wat je ermee kunt doen

Niets in LeadDelta. Het leest alleen en wijzigt, tagt of verwijdert nooit een contact.

## Waar het om vraagt

Een API-sleutel van LeadDelta, beschikbaar bij de betaalde abonnementen. LeadDelta heeft geen login voor apps, alleen deze sleutel. Met de sleutel kun je ook je LeadDelta-gegevens wijzigen. Daarom vraagt The Machine alleen om je lijst met contacten. Hij vraagt nooit om iets anders.

## Koppelen

1. Ga in LeadDelta naar **Integraties**, **API-sleutel** en **API-sleutel genereren**. Kopieer de sleutel.
2. Ga in het dashboard naar **Koppelingen**, **Klanten** en LeadDelta. Of ga op een gehoste Machine naar de installatiepagina op app.themachine.computer/setup en kies **Meer bronnen** en LeadDelta. Op je eigen computer vraagt `assistant connect leaddelta` er ook om.
3. Plak de sleutel en druk op **Koppelen**.

De sleutel wordt meteen gecontroleerd. Als LeadDelta de sleutel later weigert, vraagt LeadDelta onder **Koppelingen** om een nieuwe sleutel.

## Verwijderen

- Ga in het dashboard naar **Koppelingen**, open LeadDelta en kies **Details** en daarna **Ontkoppelen**. Wat al is toegevoegd, blijft staan.
- Op een gehoste Machine kun je ook op de installatiepagina op **Verwijderen** ernaast drukken.
- Als je bij een persoon **Permanent verwijderen** kiest, worden ook de gegevens verwijderd die LeadDelta over die persoon had. Bij de volgende keer dat de lijst wordt gelezen, worden ze niet opnieuw toegevoegd.

## De sleutel intrekken in LeadDelta

Ga in LeadDelta naar **Integraties** en **API-sleutel**. Maak daarna een nieuwe sleutel of verwijder de sleutel.
