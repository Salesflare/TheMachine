---
title: Exchange Server
area: connections
summary: Riunioni da un Exchange Server gestito dalla tua azienda (dal 2013 al 2019 o Subscription Edition). Solo lettura.
covers: connector:exchange
code: machine/sources/ews_calendar.py, machine/sources/calendar_setup.py
order: 16
translated: 13b3e249b4e7a640
---
## Cosa legge

Le riunioni, con partecipanti, sale e note: quelle dell’ultima settimana e del mese successivo al momento della connessione, poi ogni modifica. Sono visibili in Calendario e nella preparazione delle riunioni.

È in sola lettura: non aggiunge, sposta o elimina mai una riunione. Non legge ancora la posta di Exchange Server.

## Microsoft 365 o Exchange Server?

Exchange Server è gestito dalla tua azienda. Microsoft 365 (Exchange Online) è il servizio cloud di Microsoft: scegli **Calendario Outlook**.

Inserisci prima il tuo indirizzo. Se è associato a Microsoft 365, il modulo te lo segnala e al posto della password mostra **Accedi con Microsoft**. Si apre la schermata di accesso di Calendario Outlook, senza password. Se non viene rilevato entro pochi secondi o la tua azienda gestisce un proprio server, il modulo della password rimane.

## Collegalo

1. Nella dashboard, apri **Connessioni**, poi **Calendario** e scegli **Exchange Server**.
2. Inserisci l’indirizzo email di lavoro e la password di Windows.
3. Premi **Collega**.

Il server viene individuato dal tuo indirizzo (Autodiscover). Non viene trovato? Apri **Impostazioni del server** e inserisci il server che il team IT ti indica per Outlook, ad esempio `mail.example.com`. Se accedi con un nome diverso dal tuo indirizzo, inseriscilo come `DOMAIN\name` in **Nome utente**.

L’accesso avviene tramite NTLM o Basic, solo su https.

## Se smette di funzionare

- **Il server del calendario ha rifiutato la password**: la password di Windows è cambiata. Collegalo di nuovo.
- **Una casella Microsoft 365**: la tua casella è stata trasferita a Microsoft 365. Disconnetti questa connessione e collega **Calendario Outlook**.
- **Il server del calendario non è raggiungibile**: verrà effettuato un nuovo tentativo automaticamente. Alcuni server sono raggiungibili solo dalla rete aziendale o tramite VPN.

## Rimuovilo

Apri **Connessioni**, seleziona il calendario, poi **Dettagli** e **Disconnetti**. I dati già importati restano.
