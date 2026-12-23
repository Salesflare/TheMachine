---
title: Proton Calendar en agendalink (ICS)
area: connections
summary: Meetings via een gedeelde agendalink: Proton Calendar, openbare agenda’s en school- of sportagenda’s. Alleen-lezen.
covers: connector:proton_calendar, connector:ics
code: machine/sources/ics_feed.py, machine/sources/ical.py, machine/sources/calendar_setup.py
order: 15
translated: 4d06005da669f706
---
## Wat wordt ingelezen

De afspraken in de agenda achter de link, inclusief terugkerende afspraken en tijdzones: de afgelopen week en de komende maand, en daarna elke wijziging. Ze verschijnen in **Agenda** en bij de meetingvoorbereiding.

De link kan alleen worden gelezen en wijzigt dus nooit een meeting. De link wordt hooguit elke 15 minuten gecontroleerd. Proton geeft aan dat het een paar uur kan duren voordat wijzigingen in de link verschijnen.

## Proton Calendar koppelen

Proton Calendar heeft geen andere manier waarop apps toegang kunnen krijgen, dus gebruikt het een deellink.

1. Open Proton Calendar op het web via calendar.proton.me. Je kunt geen deellinks maken in de mobiele apps.
2. Ga naar **Instellingen**, **Alle instellingen**, **Agenda’s** en kies de agenda.
3. Kies onder **Delen met iedereen** **Link maken** en daarna **Volledige weergave**. In de beperkte weergave is alleen te zien wanneer je bezet bent.
4. Kies **Link kopiëren**.
5. Open in het dashboard **Koppelingen** en daarna **Agenda**. Kies **Proton Calendar**, plak de link en kies **Koppelen**.

## Een andere agendalink koppelen

Kies **Agendalink (ICS)** en plak de link: een https- of webcal-adres dat eindigt op .ics, zoals een openbare iCloud-agenda, een gepubliceerde Outlook-agenda of de schoolagenda van je kind.

## Houd de link privé

Iedereen met de link kan de agenda lezen. The Machine behandelt de link als een wachtwoord: hij verschijnt nooit in een logboek of op het scherm. Wil je de toegang stopzetten, verwijder dan de link op de plek waar je die hebt gemaakt en kies hier **Ontkoppelen**.

## Als de link niet meer werkt

- **De agendalink werkt niet meer**: de link is verwijderd of gewijzigd. Maak een nieuwe link en koppel die opnieuw.
- **De agendaserver was niet bereikbaar**: er wordt automatisch opnieuw geprobeerd.
