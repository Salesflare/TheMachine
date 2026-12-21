---
title: Rankshift
area: connections
summary: Dagelijkse cijfers over hoe vaak AI-antwoorden je merk noemen, van Rankshift. De koppeling leest alleen gegevens.
covers: connector:rankshift
code: connectors/rankshift.py, onboarding.py
site: Connect, Remove
translated: 28d9bf8cf2596a21
---
## Wat wordt gelezen

De cijfers die Rankshift bijhoudt over je eigen merk in AI-antwoorden van bijvoorbeeld ChatGPT, Perplexity en Gemini: de afgelopen 30 dagen op het moment dat je de koppeling maakt, en daarna elke nieuwe dag.

Per dag: je zichtbaarheid (in hoeveel AI-antwoorden je merk voorkomt), je aandeel in het totaal, hoe vaak je website werd geciteerd, je zichtbaarheid per AI-model en de concurrenten die Rankshift naast je bijhoudt. Elke dag wordt ook een overzicht van 30 dagen bijgewerkt met de websites die het vaakst in AI-antwoorden worden geciteerd.

[Pagina’s](pages.md) en chat kunnen deze cijfers gebruiken en ernaar verwijzen als bron. Ze maken nooit to-do's.

## Wat de koppeling kan doen

Niets in Rankshift. De koppeling leest alleen gegevens en wijzigt nooit je prompts, merken of instellingen.

## Wat de koppeling nodig heeft

Een Rankshift API-token. Eén token leest één project. API-toegang is inbegrepen bij de betaalde abonnementen van Rankshift.

## De koppeling maken

1. Ga in Rankshift naar **Integraties** en **API**. Maak een token aan en kopieer die.
2. Ga in het dashboard naar **Koppelingen**, **+ Toevoegen** en Rankshift. Op je eigen computer vraagt `assistant connect rankshift` er ook om.
3. Plak de token, laat **Werk** staan (of kies **Privé**) en druk op **Koppelen**.

De token wordt meteen gecontroleerd en de koppeling krijgt de naam van je merk. Als je in het project nog geen merk als je eigen merk hebt gemarkeerd, krijg je de melding dat je dat eerst in Rankshift moet doen. Als Rankshift de token later weigert, vraagt Rankshift in **Koppelingen** om een nieuwe token.

Rankshift wordt eerst op een paar Machines uitgeprobeerd, dus staat het misschien nog niet onder **+ Toevoegen**.

## De koppeling verwijderen

Ga in het dashboard naar **Koppelingen**, open Rankshift en kies **Details** en daarna **Ontkoppelen**. De gegevens die al zijn opgehaald, blijven staan.
