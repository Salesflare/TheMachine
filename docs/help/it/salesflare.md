---
title: Salesflare CRM
area: connections
summary: Account, contatti e trattative, così sa chi conta. Legge i dati usando la tua chiave API.
covers: connector:salesflare
code: assistant.py, onboarding.py
site: More sources, Connect, Remove
translated: 901dec186142b216
---
## Cosa legge

I tuoi account, contatti e trattative in Salesflare, oltre al feed di ogni account: le email dei colleghi a cui non hai partecipato e le riunioni con le relative note.

Nella [Posta in arrivo](inbox.md), una conversazione email di Salesflare compare sotto il nome del cliente e ne mostra l'oggetto, come in Gmail. Apri la conversazione per leggere i messaggi inviati. Se dall'ultima email è nata un'attività segnata come fatta o come non necessaria, la riga mantiene il link. Le attività che si chiudono con lo stato **Sembra fatto** non compaiono nella riga della Posta in arrivo.

## Cosa può modificare

Niente. (Sul tuo computer, l'impostazione `join_pipelines` può aggiungerti agli account nelle pipeline scelte. È disattivata per impostazione predefinita.)

## Collegalo

1. In Salesflare, apri [Impostazioni, chiavi API](https://app.salesflare.com/#/settings/apikeys) e crea una chiave.
2. Su una Machine ospitata: apri la pagina di configurazione su app.themachine.computer/setup, vai su **Altre fonti**, apri Salesflare CRM, incolla la chiave e premi **Collega**.
3. Nella dashboard: apri **Connessioni**, **Clienti**, Salesflare CRM, incolla la chiave e premi **Collega**. La scheda mostrerà a che punto è.

## Dettagli della sincronizzazione

In **Connessioni**, **Clienti**, Salesflare mostra a che punto è: gli account controllati in questo ciclo, quelli saltati perché Salesflare era troppo lento e quelli che la tua chiave API non può aprire (**senza accesso**). Se un ciclo dura ore, potrebbe essere bloccato.

I riquadri contano gli account letti questa settimana e le email e le riunioni importate.

Non c'è nulla da fare se non riesce ad accedere a qualche account: il resto viene importato normalmente. Se la tua chiave API non riesce ad aprire nessun account, la scheda mostra **Serve il tuo aiuto**: usa la chiave di un utente che può visualizzarli. Con una nuova chiave, la sincronizzazione riparte da zero e legge di nuovo l'ultima settimana. Se Salesflare continua a non rispondere in tempo, ma ogni nuovo tentativo riesce, mostra che Salesflare è **a volte lento**.

Se Salesflare non ha attivato per il tuo team l'accesso ai feed tramite chiavi API, la scheda lo segnala: non verranno importate email o riunioni finché il supporto Salesflare non lo attiva. Il sistema riprova ogni 10 minuti il primo giorno, poi circa ogni ora, e riprende automaticamente quando l'accesso è disponibile.

- **Ferma**: non verrà importato nulla di nuovo finché non premi **Avvia**. La sincronizzazione riprenderà da dove si era interrotta.
- **Riavvia sincronizzazione**: ricomincia da capo e legge di nuovo l'ultima settimana. Non perderai nulla di ciò che è già stato importato.
- **Chiavi API**: apre la pagina delle chiavi API di Salesflare, dove puoi crearne una nuova.

## Rimuovilo

- Nella dashboard: apri **Connessioni**, seleziona Salesflare, poi **Dettagli** e **Disconnetti**. I dati già importati restano.
- Su una Machine ospitata puoi anche premere **Rimuovi** accanto a Salesflare nella pagina di configurazione.

## Revoca l'accesso in Salesflare

Elimina la chiave API in Salesflare, da Impostazioni, Chiavi API.
