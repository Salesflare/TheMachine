---
title: X
area: connections
summary: Le menzioni, le risposte e i messaggi diretti che ricevi su X, letti nel browser della tua Machine. Invia solo dopo la tua approvazione.
covers: connector:x
code: connectors/x.py, integrations/x_inbox.py
site: Connect, More sources, Remove
translated: fb0c25064edfc2fe
---
## Cosa legge

Le menzioni, le risposte e i messaggi diretti che ricevi su X, nel browser della tua Machine, connessa con il tuo account. Non segna nulla come letto e non può leggere i messaggi crittografati di X Chat.

## Cosa può inviare

Un messaggio diretto quando premi **Invia** in [Posta in arrivo](inbox.md), oppure una risposta o un messaggio diretto che approvi su un’attività. La tua Machine usa l’account collegato alla conversazione e attende se sta ancora cambiando account per un’altra richiesta di X.

X sta trasferendo gli account a una nuova app web. Se il tuo account è già passato alla nuova app, per ora le risposte non possono essere inviate tramite la tua Machine. Una risposta che approvi si interrompe prima della pubblicazione e ti avvisa. I messaggi diretti continuano a essere inviati.

Questa connessione non usa l’API ufficiale di X. È molto improbabile che leggere e inviare ogni tanto una risposta che hai approvato causi problemi. L’invio massivo o automatizzato può far bloccare un account.

Per reagire a un messaggio diretto, usa X. Questa connessione non può inviare reazioni.

## Connetti X

Su una Machine ospitata:

1. Apri la pagina di configurazione su app.themachine.computer/setup e vai a **Altre fonti**.
2. Apri X, inserisci il tuo handle senza @, poi accedi a X nel browser della tua Machine quando richiesto e premi **Collega**.

Sul tuo computer:

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli X.
2. Scegli **Lavoro** e la relativa azienda, oppure **Personale**. Inserisci il tuo handle senza @ e premi **Collega**.
3. Premi **Accedi a X** e accedi nel browser della tua Machine. La connessione si attiva automaticamente quando hai effettuato l’accesso.

Oppure esegui `assistant connect x` in un terminale.

Se X disconnette la tua Machine, consulta [Disconnessione da un sito](signed-out.md).

## Rimuovi X

- Nella dashboard: apri **Connessioni**, seleziona X, poi **Dettagli** e **Disconnetti**. La connessione smette di leggere i contenuti. Quelli già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a X nella pagina di configurazione.

## Disconnetti la Machine da X

Su X, apri Impostazioni, Sicurezza e accesso all’account, App e sessioni, Sessioni, quindi disconnetti la sessione del browser della tua Machine.
