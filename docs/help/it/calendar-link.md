---
title: Proton Calendar e link del calendario (ICS)
area: connections
summary: Riunioni dai link condivisi dei calendari: Proton Calendar, calendari pubblicati, calendari scolastici o sportivi. Solo lettura.
covers: connector:proton_calendar, connector:ics
code: machine/sources/ics_feed.py, machine/sources/ical.py, machine/sources/calendar_setup.py
order: 15
translated: 4d06005da669f706
---
## Cosa legge

Gli eventi del calendario collegato, inclusi quelli ricorrenti e i fusi orari: la settimana precedente e il mese successivo, poi ogni modifica. Compaiono in Calendario e nella preparazione delle riunioni.

Il link consente solo la lettura, quindi non modifica mai una riunione. Il link viene controllato al massimo ogni 15 minuti. Proton avvisa che le modifiche possono impiegare alcune ore per comparire nel link.

## Collega Proton Calendar

Proton Calendar non offre altri modi per consentire l’accesso alle app, quindi usa un link condiviso.

1. Apri Proton Calendar sul web, all’indirizzo calendar.proton.me. Non puoi creare link condivisi nelle app per telefono.
2. Vai su "Impostazioni", "Tutte le impostazioni", "Calendari" e scegli il calendario.
3. In "Condividi con chiunque", premi "Crea link" e scegli "Vista completa". La vista limitata mostra solo quando sei occupato.
4. Premi "Copia link".
5. Nella dashboard, apri **Connessioni**, poi **Calendario**, scegli **Proton Calendar**, incolla il link e premi **Collega**.

## Collega un link di un altro calendario

Scegli **Link del calendario (ICS)** e incolla il link: un indirizzo https o webcal che termina in .ics, come un calendario pubblico di iCloud, un calendario pubblicato di Outlook o il calendario scolastico di tuo figlio.

## Mantieni privato il link

Chiunque abbia il link può leggere il calendario. La Machine lo conserva come una password: non compare mai nei log né sullo schermo. Per interrompere la condivisione, elimina il link dove l’hai creato, poi premi **Disconnetti** qui.

## Quando smette di funzionare

- **Il link del calendario non funziona più**: il link è stato eliminato o modificato. Creane uno nuovo e collegalo di nuovo.
- **Il server del calendario non è raggiungibile**: il sistema riprova automaticamente.
