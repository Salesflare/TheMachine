---
title: Shortcut
area: connections
summary: Stories waarvan de status verandert, met de toegewezen personen en deadlines. Leest alleen gegevens.
covers: connector:shortcut
code: connectors/shortcut.py
site: Sign in with Shortcut, Connect, More sources, Remove
translated: 1054739f57343832
---
## Wat het leest

Stories in je Shortcut-workspace waarvan de status verandert, met de toegewezen personen en deadlines.

## Wat het kan doen

Niets in Shortcut. De koppeling leest alleen.

## Koppelen

1. In het dashboard: **Koppelingen**, **Projecten en taken**, Shortcut. Of op de installatiepagina van een gehoste Machine op app.themachine.computer/setup: **Meer bronnen**, Shortcut. Op je eigen computer koppel je de Machine eerst aan je account.
2. Druk op **Inloggen met Shortcut** en geef leestoegang. Shortcut vraagt alleen om leestoegang.
3. Terug in The Machine controleert hij meteen de login en laat zien met welk account en in welke workspace je bent gekoppeld.

Heb je meer dan één Shortcut-workspace? Schakel dan eerst in Shortcut naar de juiste workspace. Voeg Shortcut opnieuw toe voor een andere workspace.

## Plak in plaats daarvan een token

Druk onder **Of plak een API-token** op **Je token ophalen**. Shortcut opent de pagina API Tokens in een nieuw tabblad: maak een token aan, kopieer en plak het en druk op **Koppelen**. Op je eigen computer vraagt `assistant connect shortcut` er ook om. Een token geeft volledige toegang tot je account, maar The Machine gebruikt het alleen om gegevens te lezen.

## Verwijderen

- In het dashboard: **Koppelingen**, open Shortcut, **Details** en daarna **Ontkoppelen**. Wat al is opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** naast Shortcut op je installatiepagina drukken.

## De toegang in Shortcut intrekken

Een geplakt token verwijder je op de pagina API Tokens. Als je bent ingelogd, stopt het lezen zodra je Shortcut hier ontkoppelt.
