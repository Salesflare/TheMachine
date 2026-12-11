---
title: X
area: connections
summary: Le tue menzioni, risposte e messaggi diretti su X, letti nel browser della tua Machine. Invia solo dopo la tua approvazione.
covers: connector:x
code: connectors/x.py, integrations/x_inbox.py
site: Connect, More sources, Remove
translated: 312c9243079d65e0
---
## Cosa legge

Le tue menzioni, risposte e messaggi diretti su X, nel browser della tua Machine, con il tuo account. Non segna nulla come letto e non può leggere i messaggi criptati di X Chat.

## Cosa può inviare

Un messaggio diretto quando premi **Invia** in [Posta in arrivo](inbox.md), oppure una risposta o un messaggio diretto che approvi per un’attività. La tua Machine usa l’account associato alla conversazione e attende se il cambio di account è ancora in corso per un’altra richiesta X.

X sta spostando gli account su una nuova app web. Se il tuo account è già passato alla nuova app, per ora la tua Machine non può inviare risposte. Una risposta che approvi si interrompe prima della pubblicazione e te lo segnala. I messaggi diretti continuano a essere inviati.

Questo non passa dall’API ufficiale di X. È molto improbabile che leggere e inviare occasionalmente una risposta che hai approvato causi problemi. Gli invii di massa o automatizzati possono portare al blocco dell’account.

## Collegalo

Su una Machine ospitata:

1. Apri la pagina di configurazione su app.themachine.computer/setup e vai a **Altre fonti**.
2. Apri X, inserisci il tuo handle senza @, accedi a X nel browser della tua Machine quando te lo chiede, poi premi **Collega**.

Sul tuo computer:

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli X.
2. Scegli **Lavoro** con la relativa azienda, oppure **Personale**; inserisci il tuo handle senza @ e premi **Collega**.
3. Premi **Accedi a X** e accedi nel browser della tua Machine. La connessione viene stabilita automaticamente quando hai effettuato l’accesso.

Oppure esegui `assistant connect x` in un terminale.

Se X disconnette la tua Machine, consulta [Disconnessione da un sito](signed-out.md).

## Rimuovilo

- Nella dashboard: apri **Connessioni**, seleziona X, poi **Dettagli** e **Disconnetti**. La tua Machine smette di leggere. Quello che ha già importato resta.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a X nella pagina di configurazione.

## Disconnetti la tua Machine da X

Su X, apri Impostazioni, Sicurezza e accesso all’account, App e sessioni, Sessioni, poi disconnetti la sessione del browser della tua Machine.
