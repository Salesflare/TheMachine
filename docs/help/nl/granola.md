---
title: Granola
area: connections
summary: Notities en transcripties van meetings in Granola. Alleen lezen.
covers: connector:granola
code: connectors/granola.py, machine/meetings/meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: 418adf8d0c15c712
---
## Wat het leest

De notities en transcripties van meetings waar je bij was: de laatste 7 dagen op het moment dat je Granola koppelt, en daarna nieuwe notities zodra die beschikbaar zijn. Notities waar nog aan wordt gewerkt, worden pas opgehaald als Granola klaar is.

Elke notitie komt bij de bijbehorende afspraak in je agenda te staan: de afspraak die Granola noemt, of anders de afspraak op hetzelfde tijdstip. De notities van Granola komen onder Notities te staan en het transcript onder Transcript, met de markering **Van Granola**. Wat je zelf hebt toegevoegd, blijft staan.

Na de meeting leest The Machine ze om te zien wat is beloofd, besloten of nog openstaat, zoals 'Ik stuur de presentatie'. Hij maakt alleen to-do's aan voor duidelijke vervolgstappen. De deelnemers worden op basis van hun e-mailadres gekoppeld aan je [Graph](graph.md).

## Wat het kan doen

Niets in Granola. De koppeling leest alleen en wijzigt, deelt of verwijdert nooit een notitie.

## Waar het om vraagt

Een persoonlijke API-sleutel van Granola. API-sleutels zijn beschikbaar bij de Business- en Enterprise-abonnementen van Granola. De sleutel geeft leesrechten op je eigen notities en de notities die met je zijn gedeeld, zoals je die in Granola ziet.

## Koppelen

1. Ga in de desktopapp van Granola naar **Instellingen**, **Integraties**, **API-sleutels**. Maak een sleutel met toegang tot Personal notes en kopieer die.
2. Ga in het dashboard naar **Koppelingen**, **Meetings**, Granola. Of ga op de installatiepagina van een gehoste Machine naar app.themachine.computer/setup en kies **Meer bronnen**, Granola. Op je eigen computer vraagt `assistant connect granola` er ook om.
3. Plak de sleutel, kies **Werk** of **Privé** en druk op **Koppelen**.

De sleutel wordt meteen gecontroleerd. Als Granola de sleutel later niet meer accepteert, vraagt Granola onder **Koppelingen** om een nieuwe sleutel.

## Verwijderen

- Ga in het dashboard naar **Koppelingen**, open Granola en kies **Details** en daarna **Ontkoppelen**. Wat al is opgehaald, blijft staan.
- Op een gehoste Machine kun je ook **Verwijderen** kiezen naast Granola op je installatiepagina.

## De sleutel intrekken in Granola

Ga in de desktopapp van Granola naar **Instellingen**, **Integraties**, **API-sleutels** en verwijder de sleutel.
