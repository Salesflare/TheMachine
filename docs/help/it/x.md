---
title: X
area: connections
summary: Le tue menzioni, risposte e messaggi diretti su X, letti nel browser della tua Machine. L’invio avviene solo dopo la tua approvazione.
covers: connector:x
code: connectors/x.py, integrations/x_inbox.py
site: Connect, More sources, Remove
translated: bdd4089feebbc102
---
## Cosa legge

Le tue menzioni, risposte e messaggi diretti su X, nel browser della tua Machine, connesso al tuo account. Non segna nulla come letto e non può leggere i messaggi cifrati di X Chat.

Un messaggio dalle [Notifiche Android](android.md) può anticipare il controllo successivo mentre sei sveglio. Se corrisponde a una chat in [Posta in arrivo](inbox.md), viene mostrata un’anteprima finché non arriva il messaggio completo.

## Cosa può inviare

Un messaggio diretto quando premi **Invia** in [Posta in arrivo](inbox.md), oppure una risposta o un messaggio diretto che approvi in un’attività. La tua Machine usa l’account collegato alla conversazione e aspetta se sta ancora cambiando account per un’altra richiesta di X.

X sta trasferendo gli account a una nuova app web. Se il tuo account è già stato trasferito, per ora la tua Machine non può inviare risposte. Una risposta che approvi si interrompe prima di essere pubblicata e te lo segnala. I messaggi diretti continuano a essere inviati.

Questa connessione non usa l’API ufficiale di X. È molto improbabile che la lettura e l’invio occasionale di una risposta che hai approvato causino problemi. L’invio massivo o automatizzato può far bloccare un account.

Le reazioni vengono mostrate sul messaggio diretto a cui si riferiscono. Per reagire a un messaggio diretto, usa X. Questa connessione non può inviare reazioni.

## Connettere X

Su una Machine ospitata:

1. Apri la pagina di configurazione su app.themachine.computer/setup e vai a **Altre fonti**.
2. Apri X, inserisci il tuo nome utente senza @, accedi a X nel browser della tua Machine quando richiesto, poi premi **Collega**.

Sul tuo computer:

1. Nella dashboard, apri **Connessioni**, poi **Chat**, e seleziona X.
2. Seleziona **Lavoro** e la relativa azienda, oppure **Personale**. Inserisci il tuo nome utente senza @ e premi **Collega**.
3. Premi **Accedi a X** e accedi nel browser della tua Machine. La connessione si attiva automaticamente dopo l’accesso.

Oppure esegui `assistant connect x` in un terminale.

Se X disconnette la tua Machine, consulta [Disconnessione da un sito](signed-out.md).

## Rimuovere X

- Nella dashboard: apri **Connessioni**, seleziona X, poi **Dettagli** e **Disconnetti**. La lettura si interrompe, ma i contenuti già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a X nella pagina di configurazione.

## Disconnettere la tua Machine da X

Su X, apri Impostazioni, Sicurezza e accesso all’account, App e sessioni, Sessioni, poi esci dalla sessione del browser della tua Machine.
