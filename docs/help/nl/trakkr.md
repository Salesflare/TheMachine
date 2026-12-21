---
title: Trakkr
area: connections
summary: Dagelijkse scores van Trakkr over hoe AI-antwoorden je merk noemen. De koppeling leest alleen.
covers: connector:trakkr
code: connectors/trakkr.py, onboarding.py
site: Connect, Remove
translated: a5897258e8152dc0
---
## Wat er wordt gelezen

De scores die Trakkr bijhoudt voor je merken in AI-antwoorden, bijvoorbeeld in ChatGPT, Claude, Perplexity en Gemini: de laatste 30 dagen op het moment dat je de koppeling maakt, en daarna elke nieuwe dag.

Per dag zie je je zichtbaarheidsscore (0 tot 100, hoger als AI-antwoorden je merk eerder noemen), je aanwezigheid (hoeveel antwoorden je überhaupt noemen), je gemiddelde positie en aantal vermeldingen, en de scores van je concurrenten. Elke dag wordt ook een overzicht van 30 dagen bijgewerkt, met je score per AI-model en de sites waarnaar AI-antwoorden het vaakst verwijzen.

[Pagina’s](pages.md) en chat kunnen deze cijfers gebruiken en ernaar linken als bronnen. Ze maken nooit to-do's.

## Wat het kan doen

Niets in Trakkr. De koppeling leest alleen en verandert nooit je merken, prompts of instellingen.

## Waar het om vraagt

Een Trakkr API-sleutel. De API van Trakkr is inbegrepen bij het Scale-abonnement. De sleutel kan maximaal vijf actieve merken uitlezen.

## Koppelen

1. Ga in Trakkr naar **Exports** en **API keys**. Maak een sleutel aan en kopieer die.
2. Ga in het dashboard naar **Koppelingen**, **+ Toevoegen** en Trakkr. Op je eigen computer vraagt `assistant connect trakkr` er ook om.
3. Plak de sleutel, laat **Werk** staan (of kies **Privé**) en druk op **Koppelen**.

De sleutel wordt meteen gecontroleerd en de koppeling krijgt de naam van je merk. Als Trakkr de sleutel later weigert, vraagt Trakkr onder **Koppelingen** om een nieuwe.

Trakkr wordt eerst op een paar Machines getest, dus staat hij misschien nog niet onder **+ Toevoegen**.

## Verwijderen

Ga in het dashboard naar **Koppelingen**, open Trakkr en kies **Details** en daarna **Ontkoppelen**. Wat al is geïmporteerd, blijft staan.
