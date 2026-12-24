---
title: Zoom
area: connections
summary: De AI Companion-samenvattingen en transcripties van meetings die je organiseert, en je eigen My Notes. Er wordt alleen gelezen.
covers: connector:zoom
code: connectors/zoom.py, machine/meetings/meeting_notes.py, machine/meetings/meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 1b9b7e274fc81df6
---
## Wat hij leest

De AI Companion-samenvatting van elke Zoom-meeting die je organiseert, en het transcript als Zoom dat heeft: de laatste 7 dagen wanneer je koppelt, en daarna nieuwe zodra die binnenkomen. Hij leest ook je Zoom-naam en e-mailadres, zodat hij weet van wie de meetings zijn.

Voor samenvattingen heb je een betaald Zoom-abonnement nodig, moet AI Companion tijdens de meeting aanstaan en mag end-to-end-versleuteling niet zijn ingeschakeld.

Voor een meeting die iemand anders organiseert, bewaart Zoom je AI-notities (My Notes) in je eigen Zoom-account. Je Machine leest ze voor Zoom-meetings in je agenda, ook als een ander bedrijf ze organiseert, zodra je Zoom-login toegang geeft tot My Notes.

Zoom stuurt je ook een e-mail zodra de notities klaar zijn. Als is gecontroleerd dat de e-mail echt van Zoom komt en de samenvatting erin staat, wordt die bij de meeting weergegeven totdat Zooms eigen versie binnenkomt. Staat er alleen een link in, dan wordt bij de meeting **Notities in Zoom** weergegeven. Die link opent de notities in Zoom.

## Wat hij ermee doet

Elke samenvatting wordt gekoppeld aan de meeting in je agenda. De samenvatting staat bij **Notities** en het transcript bij **Transcript**, met de aanduiding **Van Zoom**, naast alles wat je zelf hebt toegevoegd. Je Machine maakt to-do's van de vervolgstappen die voor jou zijn. Er wordt niets verstuurd totdat je het zelf verstuurt.

## Wat hij kan doen

Hij leest alleen, en alleen je eigen meetings. Hij maakt, wijzigt of verwijdert nooit iets in Zoom. Je Zoom-login blijft op je Machine.

## Koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup en ga naar **Meer bronnen**.
2. Open Zoom, kies werk of persoonlijk en klik op **Zoom koppelen**.
3. Log in bij Zoom en geef The Machine (gemaakt door Salesflare) toestemming.

Of in het dashboard: **Koppelingen**, **Meetings**, kies Zoom en klik op **Inloggen met Zoom**. Daarna ga je terug naar het dashboard.

Op je eigen computer, zodra die [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer): open **Koppelingen**, daarna **Meetings**, kies Zoom en klik op **Inloggen met Zoom**.

Een bestaande Maton-koppeling blijft werken. Open die koppeling en klik op **Inloggen met Zoom**. Gebruik hetzelfde Zoom-account om je geschiedenis en instellingen te behouden.

## Verwijderen

- In het dashboard: **Koppelingen**, open Zoom, **Details** en klik op **Ontkoppelen**. Daarna worden er geen gegevens meer gelezen. Wat al is binnengehaald, blijft staan.
- Op een gehoste Machine kun je ook op je installatiepagina naast Zoom op **Verwijderen** klikken.

## Verwijderen uit Zoom

Log in op marketplace.zoom.us, open Manage en daarna Added Apps. Verwijder The Machine. Daarna kan hij niets meer lezen. Wat al is binnengehaald, blijft op je Machine staan totdat je het verwijdert: zie [Opzeggen en verwijderen](cancel-and-delete.md).
