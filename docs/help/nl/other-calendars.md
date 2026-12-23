---
title: iCloud en andere agenda’s (CalDAV)
area: connections
summary: Meetings uit iCloud-agenda of een CalDAV-agenda, zoals Fastmail, Nextcloud of Zoho. Alleen-lezen.
covers: connector:icloud_calendar, connector:caldav
code: machine/sources/caldav_calendar.py, machine/sources/ical.py, machine/sources/calendar_setup.py
order: 14
translated: 265ca7be3a970814
---
## Wat wordt gelezen

Je meetings, met gasten, ruimtes en notities: de afgelopen week en de komende maand wanneer je koppelt, daarna elke wijziging. Ze verschijnen in Agenda en bij de voorbereiding van meetings, net als meetings uit Google of Outlook. Alle agenda’s van het account worden gelezen, of alleen de agenda die je opgeeft.

De koppeling is alleen-lezen: er wordt nooit een meeting toegevoegd, verplaatst of verwijderd.

## iCloud-agenda koppelen

1. Maak een app-specifiek wachtwoord aan op [appleid.apple.com](https://appleid.apple.com), onder **Inloggen en beveiliging**. Het wachtwoord dat je voor iCloud Mail hebt gemaakt, werkt ook.
2. Open in het dashboard **Koppelingen**, daarna **Agenda**, en kies **iCloud-agenda**.
3. Vul je Apple ID en het app-specifieke wachtwoord in en druk op **Koppelen**.

## Een andere agenda koppelen

1. Open **Koppelingen**, daarna **Agenda**, en kies **Andere agenda**.
2. Vul je e-mailadres en wachtwoord in. Veel providers vragen hier om een appwachtwoord, dat je aanmaakt in je accountinstellingen.
3. Druk op **Koppelen**.

De server wordt automatisch gevonden bij Fastmail, Yahoo, Zoho en servers die hun adres bekendmaken. Wordt die van jou niet gevonden? Open **Serverinstellingen** en vul het CalDAV-adres in, zoals `nextcloud.example.com/remote.php/dav`. Met **Alleen deze agenda** wordt één agenda op naam gelezen.

Gebruik je Google- of Microsoft-agenda’s? Kies dan **Google Calendar** of **Outlook-agenda**.

## Als de koppeling wegvalt

- **De agendaserver weigerde het wachtwoord**: je hebt het gewijzigd of het appwachtwoord is verwijderd. Koppel de agenda opnieuw met een nieuw wachtwoord.
- **De agendaserver was niet bereikbaar**: er wordt automatisch opnieuw geprobeerd. Blijft het misgaan, controleer dan het adres bij Serverinstellingen.

## Verwijderen

Open **Koppelingen**, open de agenda, kies **Details** en daarna **Ontkoppelen**. Wat al is opgehaald, blijft staan. Verwijder ook het appwachtwoord bij je provider.
