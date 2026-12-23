---
title: iCloud e altri calendari (CalDAV)
area: connections
summary: Riunioni da Calendario iCloud o da qualsiasi calendario CalDAV, come Fastmail, Nextcloud o Zoho. Solo lettura.
covers: connector:icloud_calendar, connector:caldav
code: machine/sources/caldav_calendar.py, machine/sources/ical.py, machine/sources/calendar_setup.py
order: 14
translated: 265ca7be3a970814
---
## Cosa legge

Le tue riunioni, con invitati, sale e note: la settimana precedente e il mese successivo quando ti connetti, poi ogni modifica. Compaiono in Calendario e nella preparazione delle riunioni, come quelle di Google o Outlook. Vengono letti tutti i calendari dell’account, oppure solo quello che indichi.

È di sola lettura: non aggiunge, sposta o rimuove mai una riunione.

## Collega Calendario iCloud

1. Crea una password specifica per le app su [appleid.apple.com](https://appleid.apple.com), nella sezione **Accesso e sicurezza**. Puoi usare anche quella che hai creato per iCloud Mail.
2. Nella dashboard, apri **Connessioni**, poi **Calendario** e scegli **Calendario iCloud**.
3. Inserisci il tuo ID Apple e la password specifica per le app, poi premi **Collega**.

## Collega un altro calendario

1. Apri **Connessioni**, poi **Calendario** e scegli **Altro calendario**.
2. Inserisci il tuo indirizzo email e la password. Molti provider richiedono una password per le app, da creare nelle impostazioni del tuo account.
3. Premi **Collega**.

Il server viene individuato automaticamente per Fastmail, Yahoo, Zoho e i server che lo segnalano. Non trovi il tuo? Apri **Impostazioni del server** e inserisci il suo indirizzo CalDAV, per esempio `nextcloud.example.com/remote.php/dav`. **Solo questo calendario** legge un singolo calendario in base al nome.

Hai calendari Google o Microsoft? Scegli **Google Calendar** o **Calendario Outlook**.

## Quando la connessione si interrompe

- **Il server del calendario ha rifiutato la password**: l’hai cambiata oppure la password per le app è stata rimossa. Collegalo di nuovo con una nuova password.
- **Il server del calendario non è raggiungibile**: riprova automaticamente. Se continua a non funzionare, controlla l’indirizzo in Impostazioni del server.

## Rimuovi il calendario

Apri **Connessioni**, seleziona il calendario, poi **Dettagli** e **Disconnetti**. Quello che ha già importato resta. Rimuovi la password per le app anche dal tuo provider.
