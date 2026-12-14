---
title: Fireflies
area: connections
summary: Samenvattingen en transcripten van meetings die Fireflies heeft opgenomen. Fireflies leest alleen.
covers: connector:fireflies
code: connectors/fireflies.py, meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: d44f7eeec8bf92ce
---
## Wat Fireflies leest

De samenvattingen en transcripten die Fireflies heeft gemaakt van meetings waar je bij was: de laatste 7 dagen wanneer je koppelt, en daarna nieuwe zodra ze binnenkomen. Een meeting die Fireflies nog samenvat, wordt pas toegevoegd als de samenvatting klaar is.

Elke samenvatting komt bij de meeting in je agenda: bij de meeting die Fireflies noemt, anders bij de meeting met dezelfde Zoom- of Google Meet-link, en anders bij de meeting op hetzelfde tijdstip. Het overzicht, de actiepunten en de trefwoorden van Fireflies komen onder Notities, het transcript met de sprekers onder Transcript, met de markering **Van Fireflies**. Wat je zelf hebt toegevoegd, blijft staan.

Na de meeting leest The Machine ze om te zien wat er is beloofd, besloten of nog moet gebeuren, zoals ‘Ik stuur de presentatie’, en maakt hij alleen to-do's voor duidelijke vervolgstappen. De mensen in de meeting worden op basis van hun e-mailadres gekoppeld aan je [Graph](graph.md).

## Wat Fireflies kan doen

Niets in Fireflies. Het leest alleen en wijzigt, deelt of verwijdert nooit een meeting.

## Wat Fireflies nodig heeft

Je Fireflies API-sleutel. Fireflies leest de meetings die je kunt zien. Alleen meetings waar je zelf bij was, worden toegevoegd. Met het gratis abonnement van Fireflies kun je 500 API-aanvragen per dag doen. Dat is genoeg: The Machine controleert elke 15 minuten en leest elke meeting één keer.

## Fireflies koppelen

1. Ga in Fireflies naar **Integrations** en **Fireflies API**. Kopieer je API-sleutel.
2. Ga in het dashboard naar **Koppelingen**, **Meetings** en Fireflies. Of ga op een gehoste Machine naar de installatiepagina op app.themachine.computer/setup en kies **Meer bronnen** en Fireflies. Op je eigen computer vraagt `assistant connect fireflies` er ook om.
3. Plak de sleutel, kies **Werk** of **Privé** en druk op **Koppelen**.

De sleutel wordt meteen gecontroleerd en de koppeling krijgt de naam van je Fireflies-adres. Als Fireflies de sleutel later weigert, vraagt Fireflies in **Koppelingen** om een nieuwe. Als Fireflies een tijdje bezet of offline is, probeert het vanzelf opnieuw.

## Fireflies verwijderen

- Ga in het dashboard naar **Koppelingen**, open Fireflies en kies **Details** en daarna **Ontkoppelen**. Wat al is toegevoegd, blijft staan.
- Op een gehoste Machine kun je Fireflies ook verwijderen via **Verwijderen** ernaast op je installatiepagina.
