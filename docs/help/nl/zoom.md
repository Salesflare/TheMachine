---
title: Zoom
area: connections
summary: Samenvattingen en transcripties van meetings die je host, gemaakt door AI Companion, en je eigen My Notes. De koppeling leest alleen gegevens.
covers: connector:zoom
code: connectors/zoom.py, meeting_notes.py, machine/meetings/meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 97c39c353b9563fb
---
## Wat de koppeling leest

De AI Companion-samenvatting van elke Zoom-meeting die je host, en de transcriptie als Zoom die heeft: de afgelopen 7 dagen wanneer je koppelt, en daarna nieuwe zodra ze beschikbaar zijn. De koppeling leest ook je Zoom-naam en e-mailadres, zodat hij weet van wie de meetings zijn.

Voor samenvattingen heb je een betaald Zoom-abonnement nodig, moet AI Companion tijdens de meeting ingeschakeld zijn en mag er geen end-to-endversleuteling zijn.

Bij een meeting die iemand anders host, bewaart Zoom je AI-notities (My Notes) in je eigen Zoom-account. Je Machine leest ze voor Zoom-meetings in je agenda, ook als een ander bedrijf ze host, zodra je Zoom-login toegang tot My Notes geeft.

Zoom stuurt je ook een e-mail wanneer de notities klaar zijn. Als is gecontroleerd dat de e-mail echt van Zoom komt en de samenvatting erin staat, zie je die bij de meeting totdat Zooms eigen kopie binnenkomt. Staat er alleen een link in de e-mail, dan zie je bij de meeting **Notities in Zoom**. Die opent de notities in Zoom.

## Wat de koppeling met de gegevens doet

Elke samenvatting wordt gekoppeld aan de meeting in je agenda. Je vindt die bij **Notities** in de meeting, en de transcriptie bij **Transcript**, met de markering **Van Zoom**, naast alles wat je zelf hebt toegevoegd. Je Machine maakt to-do's van de actiepunten die voor jou zijn. Er wordt niets verstuurd totdat je het zelf verstuurt.

## Wat de koppeling kan doen

De koppeling leest alleen gegevens, en alleen van je eigen meetings. Hij maakt, wijzigt of verwijdert nooit iets in Zoom. Je Zoom-login blijft op je Machine.

## De koppeling instellen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup en ga naar **Meer bronnen**.
2. Open Zoom, kies werk of persoonlijk en druk op **Zoom koppelen**.
3. Log in bij Zoom en geef The Machine (gemaakt door Salesflare) toestemming.

Of in het dashboard: **Koppelingen**, **Meetings**, kies Zoom en druk op **Inloggen met Zoom**. Als je klaar bent, ga je terug naar het dashboard.

Op je eigen computer, zodra die [gekoppeld is aan je account](friends.md#a-machine-on-your-own-computer): open **Koppelingen**, daarna **Meetings**, kies Zoom en druk op **Inloggen met Zoom**.

Een bestaande Maton-koppeling blijft werken. Open die koppeling en druk op **Inloggen met Zoom**. Gebruik hetzelfde Zoom-account om je geschiedenis en instellingen te behouden.

## De koppeling verwijderen

- In het dashboard: **Koppelingen**, open Zoom, **Details** en daarna **Ontkoppelen**. De koppeling stopt met lezen. De gegevens die al zijn opgehaald, blijven staan.
- Op een gehoste Machine kun je ook op je installatiepagina op **Verwijderen** naast de koppeling drukken.

## Zoom verwijderen

Log in op marketplace.zoom.us, open Manage en daarna Added Apps. Verwijder vervolgens The Machine. De koppeling kan dan niets meer lezen. De gegevens die al zijn opgehaald, blijven op je Machine staan totdat je ze verwijdert. Zie [Opzeggen en verwijderen](cancel-and-delete.md).
