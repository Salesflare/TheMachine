---
title: Google Calendar
area: connections
summary: Le tue riunioni, per prepararti e fare i follow-up. Non cambia nulla finché non tocchi.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 74b3287cf49fcc96
---
## Cosa legge

I tuoi eventi da 7 giorni fa a 30 giorni in avanti, con gli eventi ricorrenti inclusi. Li trovi nella scheda [Calendario](calendar.md) e aiutano a gestire le attività relative a una riunione. Gli allegati agli inviti vengono conservati solo come titolo e link.

## Cosa può fare

Niente da sola. Non risponde mai a un invito e invita persone solo dopo che le approvi indicando nome e indirizzo.

Se l’accesso può modificare i calendari, puoi aggiungere, modificare o eliminare un evento senza invitati, sul tuo calendario o su un calendario condiviso che puoi modificare. Ogni modifica richiede un tuo tocco: da [Calendario](calendar.md) o da un’attività che offre questa opzione. Un accesso da **Collega Google** consente solo la lettura.

Sul tuo computer, un’attività può anche proporre una modifica su un altro calendario del tuo account Google, non presente in **Connessioni**. Indica il calendario e l’account e non cambia nulla finché non tocchi. Se chiedi tu la modifica, la tua Machine può anche farla direttamente.

Sul tuo calendario puoi anche invitare persone dal modulo di [Calendario](calendar.md). Il pulsante indica quante persone riceveranno un invito e Google invia gli inviti quando lo tocchi.

### Invitare persone da un’attività

Chiedilo in un’attività, per esempio: «mettilo giovedì alle 3 e invita Sam». L’attività mostra ogni invitato con nome e indirizzo e il pulsante indica quanti sono: **Aggiungi e invita 2**. Google invia loro l’invito via email dopo la tua approvazione, non prima. Se nel frattempo cambiano gli invitati, l’ora o il titolo dell’evento, non viene inviato nulla: l’attività te lo segnala e puoi richiederlo di nuovo.

- Può anche aggiungere invitati a un evento che organizzi o rimuoverli. Se un evento ha già degli invitati, da un’attività non cambia nient’altro.
- Gli invitati possono essere persone menzionate nei messaggi dell’attività o persone di cui indichi il nome o l’indirizzo. Se una persona ha due indirizzi o due persone hanno lo stesso nome, ti chiede quale scegliere.
- Più eventi, fino a 12, vengono raccolti in un unico elenco con un solo pulsante, per esempio **Aggiungi 9 eventi e invita 2**. L’elenco mostra tutte le date. Se non è possibile aggiungere un evento, la relativa riga spiega il motivo e il pulsante ti permette di riprovare solo con quello.
- Se l’evento è già nel tuo calendario con alcuni degli invitati, ti propone di aggiungere gli altri, così nessuno riceve due inviti.
- In [Parla](talk-live.md), la domanda indica gli invitati e tu rispondi di sì. Se gli invitati sono più di cinque, resta in attesa sullo schermo.
- Funziona sul tuo calendario se l’accesso può apportare modifiche. Su un calendario condiviso con te, propone l’evento senza invitati e te lo segnala. Non puoi modificare i calendari Outlook da The Machine.

## Collegarlo

Su una Machine ospitata, si collega insieme a Gmail: nella pagina di configurazione, sotto **Posta e calendario**, premi **Collega Google**.

Sul tuo computer, dopo averla [abbinata al tuo account](friends.md#a-machine-on-your-own-computer), apri **Connessioni**, poi **Calendario**, scegli Google Calendar e premi **Accedi con Google**. Si collega insieme a Gmail.

Con la tua app: esegui `assistant connect calendar` oppure apri **Usa la tua app**. Ti chiede quale calendario leggere.

## Rimuoverlo

- Su una Machine ospitata: nella pagina di configurazione, premi **Disconnetti** accanto all’indirizzo. In questo modo rimuovi Gmail e Calendario per quell’indirizzo.
- Sul tuo computer: apri **Connessioni**, seleziona il calendario, poi **Dettagli** e **Disconnetti**.

## Disinstallarlo da Google

Nel tuo Account Google, apri Sicurezza, poi Le tue connessioni ad app e servizi di terze parti e rimuovi l’app. Vedi [Gmail](gmail.md).
