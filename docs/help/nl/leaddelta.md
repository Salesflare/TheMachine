---
title: LeadDelta
area: connections
summary: E-mailadressen, telefoonnummers en functies van je LinkedIn-connecties, gekoppeld aan mensen die je al kent. De integratie leest alleen.
covers: connector:leaddelta
code: connectors/leaddelta.py, machine/people/leaddelta.py, onboarding.py
site: Connect, More sources, Remove
translated: cafb583f1093a78b
---
## Wat wordt gelezen

Je LinkedIn-connecties zoals LeadDelta ze bijhoudt: naam, e-mailadressen, telefoonnummer, functietitel, bedrijf en locatie. De hele lijst wordt ongeveer één keer per dag gelezen.

Gegevens worden toegevoegd aan mensen die al in je [Graph](graph.md) staan. Er worden nooit nieuwe mensen toegevoegd. Een match wordt eerst op e-mailadres gemaakt, of op naam als die naam maar bij één persoon in je Graph en één connectie voorkomt. Bij een match worden de functietitel, het bedrijf, de locatie, het telefoonnummer en de e-mailadressen toegevoegd. Zo wordt een later e-mailbericht van die persoon vanaf het eerste bericht aan de juiste persoon gekoppeld.

Als iemands functietitel of bedrijf verandert, wordt dat één keer op de pagina van die persoon vermeld, net zoals LinkedIn dat bij connecties doet. Er worden geen berichten geïmporteerd en er worden geen to-do's aangemaakt.

## Wat het kan doen

Niets in LeadDelta. De integratie leest alleen en wijzigt, tagt of verwijdert nooit een contact.

## Waar het om vraagt

Een API-sleutel van LeadDelta, beschikbaar bij betaalde abonnementen. LeadDelta biedt apps geen login, alleen deze sleutel. Met de sleutel kun je ook je LeadDelta-gegevens wijzigen, dus The Machine vraagt er alleen je contactenlijst mee op.

## Koppelen

1. Ga in LeadDelta naar **Integrations**, **API Key**, **Generate API Key**. Kopieer de sleutel.
2. Ga in het dashboard naar **Koppelingen**, **Klanten**, LeadDelta. Of ga op een gehoste Machine naar de installatiepagina op app.themachine.computer/setup en kies **Meer bronnen**, LeadDelta. Op je eigen computer vraagt `assistant connect leaddelta` er ook om.
3. Plak de sleutel en druk op **Koppelen**.

De sleutel wordt meteen gecontroleerd. Als LeadDelta de sleutel later weigert, vraagt LeadDelta bij **Koppelingen** om een nieuwe sleutel.

## Verwijderen

- Ga in het dashboard naar **Koppelingen**, open LeadDelta en kies **Details** en daarna **Ontkoppelen**. Wat al is toegevoegd, blijft staan.
- Op een gehoste Machine kun je ook **Verwijderen** ernaast kiezen op de installatiepagina.
- Als je bij een persoon **Delete permanently** kiest, worden ook de gegevens verwijderd die LeadDelta over die persoon had. Die gegevens worden bij de volgende keer lezen niet opnieuw toegevoegd.

## De sleutel intrekken in LeadDelta

Ga in LeadDelta naar **Integrations**, **API Key** en maak een nieuwe sleutel of verwijder de bestaande.
