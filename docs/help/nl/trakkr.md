---
title: Trakkr
area: connections
summary: Dagelijkse scores van Trakkr over hoe AI-antwoorden je merk noemen. Trakkr leest alleen.
covers: connector:trakkr
code: connectors/trakkr.py, onboarding.py
site: Connect, Remove
translated: a6b5993db8d62830
---
## Wat Trakkr leest

De scores die Trakkr bijhoudt voor je merken in AI-antwoorden van onder andere ChatGPT, Claude, Perplexity en Gemini: de laatste 30 dagen op het moment dat je koppelt, en daarna elke nieuwe dag.

Per dag zie je je zichtbaarheidsscore (0 tot 100, hoger als AI-antwoorden je eerder noemen), je aanwezigheid (hoeveel antwoorden je überhaupt noemen), je gemiddelde positie en het aantal vermeldingen, en de scores van je concurrenten. Elke dag wordt ook een overzicht van 30 dagen bijgewerkt, met je score per AI-model en de websites die AI-antwoorden het vaakst citeren.

Vraag in de chat naar deze cijfers of zoek ze op via Zoeken. Ze leiden nooit tot to-do's.

## Wat Trakkr kan doen

Niets in Trakkr. Hij leest alleen en wijzigt nooit je merken, prompts of instellingen.

## Wat je nodig hebt

Een Trakkr API-sleutel. De API van Trakkr is inbegrepen bij het Scale-abonnement. De sleutel geeft toegang tot maximaal vijf actieve merken, die Trakkr uitleest.

## Koppelen

1. Ga in Trakkr naar **Exports** en **API-sleutels**. Maak een sleutel aan en kopieer die.
2. Ga in het dashboard naar **Koppelingen**, **Statistieken** en Trakkr. Op je eigen computer vraagt `assistant connect trakkr` er ook om.
3. Plak de sleutel, laat **Werk** staan (of kies **Privé**) en klik op **Koppelen**.

Trakkr controleert de sleutel meteen en geeft de koppeling de naam van je merk. Als Trakkr de sleutel later weigert, vraagt Trakkr onder **Koppelingen** om een nieuwe.

## Verwijderen

Ga in het dashboard naar **Koppelingen**, open Trakkr en kies **Details** en daarna **Ontkoppelen**. Wat Trakkr al heeft opgehaald, blijft staan.
