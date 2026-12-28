---
title: Exchange Server
area: connections
summary: Meetings van een Exchange Server die je bedrijf zelf beheert (2013 tot 2019 of Subscription Edition). Alleen-lezen.
covers: connector:exchange
code: machine/sources/ews_calendar.py, machine/sources/calendar_setup.py
order: 16
translated: 13b3e249b4e7a640
---
## Wat wordt ingelezen

Je meetings, met de gasten, ruimtes en notities: de afgelopen week en de komende maand zodra je koppelt, daarna elke wijziging. Ze verschijnen in Agenda en bij de meetingvoorbereiding.

De koppeling is alleen-lezen: er worden nooit meetings toegevoegd, verplaatst of verwijderd. Mail uit Exchange Server wordt nog niet ingelezen.

## Microsoft 365 of Exchange Server?

Exchange Server draait bij je bedrijf. Microsoft 365 (Exchange Online) is de cloud van Microsoft: kies daarvoor **Outlook-agenda**.

Vul eerst je e-mailadres in. Als het bij Microsoft 365 hoort, geeft het formulier dat aan en zie je **Inloggen met Microsoft** in plaats van het wachtwoordveld. Daarmee open je de login voor Outlook-agenda, zonder wachtwoord. Wordt het adres niet binnen een paar seconden gevonden, of beheert je bedrijf een eigen server? Dan blijft het wachtwoordformulier staan.

## Koppelen

1. Open in het dashboard **Koppelingen**, daarna **Agenda**, en kies **Exchange Server**.
2. Vul je zakelijke e-mailadres en je Windows-wachtwoord in.
3. Klik op **Koppelen**.

De server wordt gevonden op basis van je adres (Autodiscover). Niet gevonden? Open **Serverinstellingen** en vul de server in die je IT-team voor Outlook heeft doorgegeven, bijvoorbeeld `mail.example.com`. Log je in met een andere naam dan je e-mailadres? Vul die dan als `DOMAIN\name` in bij **Gebruikersnaam**.

Inloggen gebeurt via NTLM of Basic, alleen via https.

## Als het niet meer werkt

- **De agendaserver weigerde het wachtwoord**: je Windows-wachtwoord is gewijzigd. Koppel opnieuw.
- **Een Microsoft 365-postvak**: je postvak is naar Microsoft 365 verhuisd. **Ontkoppel** deze koppeling en koppel **Outlook-agenda**.
- **De agendaserver was niet bereikbaar**: er wordt automatisch opnieuw geprobeerd. Sommige servers zijn alleen bereikbaar via het bedrijfsnetwerk of een VPN.

## Verwijderen

Ga naar **Koppelingen**, open de agenda en kies **Details** en daarna **Ontkoppelen**. Wat al is ingelezen, blijft staan.
