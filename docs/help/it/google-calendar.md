---
title: Google Calendar
area: connections
summary: Le tue riunioni, per prepararti e fare il punto dopo. Non cambia nulla finché non tocchi.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 8c52314dfe5009eb
---
## Cosa legge

I tuoi eventi dei 7 giorni precedenti e dei 30 giorni successivi, inclusi gli eventi ricorrenti. Appaiono nella scheda [Calendario](calendar.md) e aiutano con le attività relative a una riunione. Gli allegati agli inviti vengono conservati solo come titolo e link.

## Cosa può fare

Da sola, non fa nulla. Non risponde mai agli inviti e invita solo le persone che indichi tu.

Se l'accesso consente di modificare i calendari, puoi aggiungere, modificare o eliminare un evento senza invitati, sul tuo calendario o su un calendario condiviso che puoi modificare. Ogni modifica richiede un tuo tocco: nella scheda [Calendario](calendar.md) o tramite un'attività che lo consente. L'accesso con **Collega Google** consente solo di leggere.

Sul tuo computer, un'attività può anche proporti di modificare un altro calendario dello stesso account Google, che non si trova in **Connessioni**. Ti indica il nome del calendario e dell'account e non cambia nulla finché non tocchi. Quando chiedi tu di apportare la modifica, la tua Machine può anche farla direttamente.

Sul tuo calendario puoi anche invitare persone dal modulo di [Calendario](calendar.md). Il pulsante indica quante persone riceveranno un invito e, quando lo tocchi, Google invia gli inviti. Un'attività non invita mai nessuno.

## Collegamento

Su una Machine ospitata, si collega insieme a Gmail: nella pagina di configurazione, sotto **Posta e calendario**, premi **Collega Google**.

Sul tuo computer, dopo averla [associata al tuo account](friends.md#a-machine-on-your-own-computer), apri **Connessioni**, poi **Calendario**, seleziona Google Calendar e premi **Accedi con Google**. Si collega insieme a Gmail.

Con la tua app: esegui `assistant connect calendar` oppure apri **Usa la tua app**. Ti chiede quale calendario leggere.

## Rimozione

- Su una Machine ospitata: nella pagina di configurazione, premi **Disconnetti** accanto all'indirizzo. Questo rimuove Gmail e Calendar per quell'indirizzo.
- Sul tuo computer: apri **Connessioni**, seleziona il calendario, poi **Dettagli** e **Disconnetti**.

## Rimuovi l'app da Google

Nel tuo Account Google, apri Sicurezza, poi Le tue connessioni ad app e servizi di terze parti e rimuovi l'app. Vedi [Gmail](gmail.md).
