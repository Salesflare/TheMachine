---
title: Zoom
area: connections
summary: AI Companion-samenvattingen en transcripties van meetings die je host, plus je eigen My Notes. De koppeling leest alleen gegevens.
covers: connector:zoom
code: connectors/zoom.py, meeting_notes.py, meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 2827abc29672d027
---
## Wat de koppeling leest

De AI Companion-samenvatting van elke Zoom-meeting die je host, en de transcriptie als Zoom die heeft: de laatste 7 dagen op het moment dat je koppelt, en daarna nieuwe zodra ze binnenkomen. De koppeling leest ook je Zoom-naam en e-mailadres, zodat duidelijk is van wie de meetings zijn.

Voor samenvattingen heb je een betaald Zoom-abonnement nodig, moet AI Companion tijdens de meeting zijn ingeschakeld en mag end-to-endencryptie niet zijn ingeschakeld.

Als iemand anders een meeting host, bewaart Zoom je AI-notities (My Notes) in je eigen Zoom-account. Je Machine leest ze voor de Zoom-meetings in je agenda, ook als een ander bedrijf ze host, zodra je Zoom-login toegang geeft tot My Notes.

Zoom stuurt je ook een e-mail wanneer de notities klaar zijn. Als is gecontroleerd dat de e-mail echt van Zoom komt en de samenvatting erin staat, wordt die bij de meeting getoond totdat Zooms eigen versie binnenkomt. Staat er alleen een link in, dan zie je bij de meeting **Notities in Zoom**. Die link opent de notities in Zoom.

## Wat de koppeling met de gegevens doet

Elke samenvatting wordt gekoppeld aan de meeting in je agenda. De samenvatting staat bij **Notities** van die meeting en de transcriptie bij **Transcript**, met de markering **Van Zoom**, naast alles wat je zelf hebt toegevoegd. Je Machine maakt to-do's van de actiepunten die voor jou zijn. Er wordt niets verstuurd totdat jij het verstuurt.

## Wat de koppeling kan doen

De koppeling leest alleen gegevens en alleen van je eigen meetings. Hij maakt, wijzigt of verwijdert nooit iets in Zoom. Je Zoom-login blijft op je Machine.

## De koppeling maken

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup en ga naar **Meer bronnen**.
2. Open Zoom, kies werk of persoonlijk en klik op **Zoom koppelen**.
3. Log in bij Zoom en geef The Machine (gemaakt door Salesflare) toestemming.

Of ga in het dashboard naar **Koppelingen**, **Meetings**, kies Zoom en klik op **Inloggen met Zoom**. Daarna ga je terug naar het dashboard.

Op je eigen computer, zodra die [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer): open **Koppelingen**, daarna **Meetings**, kies Zoom en klik op **Inloggen met Zoom**.

## De koppeling verwijderen

- In het dashboard: **Koppelingen**, open Zoom, **Details** en daarna **Ontkoppelen**. De koppeling leest dan geen gegevens meer. Wat al is opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op je installatiepagina op **Verwijderen** naast Zoom klikken.

## Zoom verwijderen

Log in op marketplace.zoom.us, open Beheren en daarna Toegevoegde apps, en verwijder The Machine. De koppeling kan dan niets meer lezen. Wat al is opgehaald, blijft op je Machine staan totdat je het verwijdert: zie [Opzeggen en verwijderen](cancel-and-delete.md).
