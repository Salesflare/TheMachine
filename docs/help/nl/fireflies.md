---
title: Fireflies
area: connections
summary: Samenvattingen en transcripten van meetings die Fireflies heeft opgenomen. The Machine leest ze alleen.
covers: connector:fireflies
code: connectors/fireflies.py, machine/meetings/meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: 61f94ffe984c5aa2
---
## Wat het leest

De samenvattingen en transcripten die Fireflies heeft gemaakt van meetings waar je bij was: de afgelopen 7 dagen wanneer je koppelt, en daarna nieuwe zodra ze binnenkomen. Een meeting die Fireflies nog samenvat, wordt toegevoegd zodra die klaar is.

Elke samenvatting en elk transcript komt bij de bijbehorende afspraak in je agenda: de afspraak die Fireflies noemt, anders de afspraak met dezelfde Zoom- of Google Meet-link, en anders de afspraak op hetzelfde tijdstip. Het overzicht, de actiepunten en de trefwoorden van Fireflies komen onder Notities, het transcript met de sprekers onder Transcript, gemarkeerd als **Van Fireflies**. Wat je zelf hebt toegevoegd, blijft staan.

Na de meeting leest The Machine wat er is beloofd, besloten of nog openstaat, zoals 'Ik stuur de presentatie', en maakt hij alleen to-do's van duidelijke vervolgstappen. De deelnemers aan de meeting worden op basis van hun e-mailadres gekoppeld aan je [Graph](graph.md).

## Wat het kan doen

Niets in Fireflies. The Machine leest alleen en wijzigt, deelt of verwijdert nooit een meeting.

## Waar het om vraagt

Je Fireflies API-sleutel. The Machine leest de meetings die je in Fireflies kunt zien; alleen meetings waar je zelf bij was, worden toegevoegd. Het gratis abonnement van Fireflies staat 500 API-verzoeken per dag toe, wat genoeg is: The Machine controleert elke 15 minuten en leest elke meeting één keer.

## Koppelen

1. Ga in Fireflies naar **Integraties** en **Fireflies API**. Kopieer je API-sleutel.
2. Ga in het dashboard naar **Koppelingen**, **Meetings** en Fireflies. Of ga op een gehoste Machine naar de installatiepagina op app.themachine.computer/setup en kies **Meer bronnen** en Fireflies. Op je eigen computer wordt er ook om gevraagd in `assistant connect fireflies`.
3. Plak de sleutel, kies **Werk** of **Privé** en druk op **Koppelen**.

The Machine controleert de sleutel meteen en geeft de koppeling de naam van je Fireflies-adres. Als Fireflies de sleutel later weigert, vraagt Fireflies onder **Koppelingen** om een nieuwe. Als Fireflies een tijdje druk of offline is, probeert The Machine het vanzelf opnieuw.

## Verwijderen

- Ga in het dashboard naar **Koppelingen**, open Fireflies, kies **Details** en daarna **Ontkoppelen**. Wat Fireflies al heeft toegevoegd, blijft staan.
- Op een gehoste Machine kun je Fireflies ook verwijderen via **Verwijderen** naast de koppeling op je installatiepagina.
