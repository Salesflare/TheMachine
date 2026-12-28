---
title: Trakkr
area: connections
summary: Dagelijkse scores van Trakkr over hoe AI-antwoorden je merk noemen. Trakkr leest alleen.
covers: connector:trakkr
code: connectors/trakkr.py, onboarding.py
site: Connect, Remove, API and MCP
translated: d7453e9a607e5249
---
## Wat Trakkr leest

De scores die Trakkr bijhoudt voor je merken in AI-antwoorden van onder andere ChatGPT, Claude, Perplexity en Gemini: de laatste 30 dagen op het moment dat je koppelt, en daarna elke nieuwe dag.

Per dag zie je je zichtbaarheidsscore (0 tot 100, hoger als AI-antwoorden je eerder noemen), je aanwezigheid (hoeveel antwoorden je überhaupt noemen), je gemiddelde positie en het aantal vermeldingen, en de scores van je concurrenten. Elke dag wordt ook een overzicht van 30 dagen bijgewerkt, met je score per AI-model en de websites die AI-antwoorden het vaakst citeren.

Vraag in de chat naar deze cijfers of zoek ze op via Zoeken. Ze leiden nooit tot to-do's.

## Wat Trakkr kan doen

Niets in Trakkr. Hij leest alleen en wijzigt nooit je merken, prompts of instellingen.

## Wat je nodig hebt

Je Trakkr-account moet een betaald abonnement hebben. Elk betaald abonnement is geschikt. Zonder het Scale-abonnement heb je geen API-sleutel nodig. Trakkr leest maximaal vijf actieve merken die je daar kunt zien.

Als je abonnement geen concurrenten of geciteerde websites bevat, ontbreken die hier ook. Met het Scale-abonnement kun je in plaats daarvan een API-sleutel gebruiken.

## Koppelen

1. Ga in het dashboard naar **Koppelingen**, **Statistieken** en Trakkr. Op je eigen computer werkt `assistant connect trakkr` ook.
2. Houd **Werk** geselecteerd (of kies **Privé**) en klik op **Inloggen met Trakkr**.
3. Klik op **Trakkr openen** en geef daar toestemming. Daarna gaat alles vanzelf. Als je browser een pagina toont die niet opent, kopieer dan het adres en plak het hier.

Een API-sleutel gebruiken? Klik op **Gebruik in plaats daarvan een API-sleutel**. Maak er een aan in Trakkr onder **Exporteren**, **API-sleutels**, plak de sleutel en klik op **Koppelen**.

Trakkr leest meteen je merken en geeft de koppeling de naam van je merken. Als Trakkr je login beëindigt of je sleutel weigert, vraagt Trakkr je in **Koppelingen** om opnieuw te koppelen. Een andere Trakkr-werkruimte is een aparte koppeling. Voeg die toe met **+ Toevoegen**.

Al gekoppeld met een API-sleutel? Log op dezelfde manier in. De koppeling behoudt de geschiedenis en er wordt niets dubbel geïmporteerd.

## Verwijderen

Ga in het dashboard naar **Koppelingen**, open Trakkr en klik op **Details** en daarna op **Ontkoppelen**. Wat al is opgehaald, blijft staan. De login wordt van je Machine verwijderd. Je kunt die ook beëindigen in Trakkr via **Instellingen**, **API en MCP**.
