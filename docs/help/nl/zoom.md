---
title: Zoom
area: connections
summary: De AI Companion-samenvattingen en transcripties van meetings die je host, en je eigen My Notes. Je Machine leest alleen.
covers: connector:zoom
code: connectors/zoom.py, meeting_notes.py, meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 9d19950677f8f5c8
---
## Wat je Machine leest

De AI Companion-samenvatting van elke Zoom-meeting die je host, en de transcriptie als Zoom die heeft: de laatste 7 dagen wanneer je Zoom koppelt, en daarna nieuwe samenvattingen en transcripties zodra die beschikbaar zijn. Je Machine leest ook je Zoom-naam en e-mailadres, zodat hij weet van wie de meetings zijn.

Voor samenvattingen heb je een betaald Zoom-abonnement nodig, moet AI Companion tijdens de meeting zijn ingeschakeld en mag end-to-end-encryptie niet zijn ingeschakeld.

Voor een meeting die iemand anders host, bewaart Zoom je AI-notities (My Notes) in je eigen Zoom-account. Je Machine leest ze voor de Zoom-meetings in je agenda, ook als een ander bedrijf ze host, zodra je Zoom-login toegang geeft tot My Notes.

Zoom stuurt je ook een e-mail wanneer de notities klaar zijn. Als is gecontroleerd dat de e-mail echt van Zoom komt en de samenvatting bevat, wordt die bij de meeting weergegeven totdat Zooms eigen versie binnenkomt. Bevat de e-mail alleen een link, dan zie je bij de meeting **Notities in Zoom**. Daarmee open je de notities in Zoom.

## Wat je Machine ermee doet

Elke samenvatting wordt gekoppeld aan de meeting in je agenda. De samenvatting staat bij **Notities** en de transcriptie bij **Transcript**, met de markering **Van Zoom**, naast alles wat je zelf hebt toegevoegd. Je Machine maakt to-do's van de vervolgstappen die voor jou zijn. Er wordt niets verstuurd totdat je het zelf verstuurt.

## Wat je Machine kan doen

Je Machine leest alleen, en alleen je eigen meetings. Hij maakt, wijzigt of verwijdert nooit iets in Zoom. Je Zoom-login blijft op je Machine.

## Zoom koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup en ga naar **Meer bronnen**.
2. Open Zoom, kies werk of privé en druk op **Zoom koppelen**.
3. Log in bij Zoom en geef The Machine (gemaakt door Salesflare) toestemming.

Of in het dashboard: **Koppelingen**, **Meetings**, kies Zoom en druk op **Inloggen met Zoom**. Daarna ga je terug naar het dashboard.

Op je eigen computer, nadat die [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer): open **Koppelingen**, daarna **Meetings**, kies Zoom en druk op **Inloggen met Zoom**.

Een bestaande Maton-koppeling blijft werken. Open die koppeling en druk op **Inloggen met Zoom**. Gebruik hetzelfde Zoom-account om je geschiedenis en instellingen te behouden.

## Zoom verwijderen

- In het dashboard: **Koppelingen**, open Zoom, **Details** en daarna **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** naast Zoom op je installatiepagina drukken.

## Verwijderen uit Zoom

Log in op marketplace.zoom.us, open Beheren en daarna Toegevoegde apps. Verwijder The Machine. Je Machine kan dan niets meer lezen. Wat hij al heeft opgehaald, blijft op je Machine staan totdat je het verwijdert: zie [Opzeggen en verwijderen](cancel-and-delete.md).
