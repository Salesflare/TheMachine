---
title: Rankshift
area: connections
summary: Dagelijkse cijfers over hoe vaak AI-antwoorden je merk noemen, van Rankshift. Rankshift leest alleen gegevens.
covers: connector:rankshift
code: connectors/rankshift.py, onboarding.py
site: Connect, Remove
translated: 53f08d61096c45e5
---
## Wat Rankshift leest

De cijfers die Rankshift bijhoudt over je eigen merk in AI-antwoorden, zoals die van ChatGPT, Perplexity en Gemini: de afgelopen 30 dagen zodra je koppelt, en daarna elke nieuwe dag.

Per dag: je zichtbaarheid (in hoeveel AI-antwoorden je merk wordt genoemd), je aandeel in de vermeldingen, hoe vaak naar je website wordt verwezen, je zichtbaarheid per AI-model en de concurrenten die Rankshift naast je merk bijhoudt. Elke dag wordt ook een overzicht van 30 dagen bijgewerkt met de websites waar AI-antwoorden het vaakst naar verwijzen.

Stel vragen over deze cijfers in chat of bekijk ze in Zoeken. Ze leiden nooit tot to-do's.

## Wat Rankshift kan doen

Niets in Rankshift. Het leest alleen gegevens en verandert nooit je prompts, merken of instellingen.

## Waar Rankshift om vraagt

Een Rankshift API-token. Met één token kun je de gegevens van één project lezen. API-toegang is inbegrepen bij de betaalde abonnementen van Rankshift.

## Koppelen

1. Ga in Rankshift naar **Integraties** en **API**. Maak een token aan en kopieer het.
2. Ga in het dashboard naar **Koppelingen**, **Statistieken** en Rankshift. Op je eigen computer vraagt `assistant connect rankshift` er ook om.
3. Plak het token, laat **Werk** staan (of kies **Privé**) en druk op **Koppelen**.

De token wordt meteen gecontroleerd en de koppeling krijgt de naam van je merk. Als je project nog geen merk als je eigen merk heeft ingesteld, krijg je het verzoek dit eerst in Rankshift te doen. Als Rankshift de token later niet meer accepteert, vraagt Rankshift in **Koppelingen** om een nieuwe token.

## Verwijderen

Ga in het dashboard naar **Koppelingen**, open Rankshift en kies **Details** en daarna **Ontkoppelen**. Gegevens die al zijn opgehaald, blijven staan.
