---
title: X
area: connections
summary: Menzioni, risposte e messaggi diretti su X nel browser della tua Machine. I messaggi vengono inviati solo dopo la tua approvazione.
covers: connector:x
code: connectors/x.py, integrations/x_inbox.py
site: Connect, More sources, Remove
translated: a92b40a9e9adfc4b
---
## Cosa legge

Le tue menzioni, risposte e messaggi diretti su X, nel browser della tua Machine, connesso al tuo account. Non contrassegna nulla come letto e non può leggere i messaggi crittografati di X Chat.

## Cosa può inviare

Un messaggio diretto quando premi **Invia** in [Posta in arrivo](inbox.md), oppure una risposta o un messaggio diretto che approvi in un’attività. La tua Machine usa l’account collegato alla conversazione e attende se è ancora in corso il cambio di account per un’altra richiesta X.

X sta trasferendo gli account a una nuova app web. Se il tuo account è già passato alla nuova app, per ora la tua Machine non può inviare risposte. Una risposta che approvi si interrompe prima della pubblicazione e te lo segnala. I messaggi diretti continuano a essere inviati.

Questa connessione non usa l’API ufficiale di X. È molto improbabile che la lettura e l’invio occasionale di una risposta che hai approvato causino problemi; l’invio massivo o automatizzato può far bloccare un account.

Le reazioni vengono mostrate sul messaggio diretto a cui sono associate. Per reagire a un messaggio diretto, usa X. Questa connessione non può inviare reazioni.

## Connetti X

Su una Machine ospitata:

1. Apri la pagina di configurazione su app.themachine.computer/setup e vai su **Altre fonti**.
2. Apri X, inserisci il tuo nome utente senza @, accedi a X nel browser della tua Machine quando richiesto, poi premi **Collega**.

Sul tuo computer:

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli X.
2. Scegli **Lavoro** e l’azienda, oppure **Personale**, inserisci il tuo nome utente senza @ e premi **Collega**.
3. Premi Accedi a X e accedi nel browser della tua Machine. La connessione viene stabilita automaticamente appena hai effettuato l’accesso.

In alternativa, esegui `assistant connect x` in un terminale.

Se X disconnette la tua Machine, consulta [Disconnessione da un sito](signed-out.md).

## Rimuovi la connessione

- Nella dashboard: apri **Connessioni**, scegli X, poi **Dettagli** e **Disconnetti**. La connessione smette di leggere. I dati già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a X nella pagina di configurazione.

## Esci da X

Su X, apri Impostazioni, Sicurezza e accesso all’account, App e sessioni, Sessioni, poi esci dalla sessione del browser della tua Machine.
