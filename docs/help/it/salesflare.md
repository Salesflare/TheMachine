---
title: Salesflare CRM
area: connections
summary: Account, contatti e trattative, così sa chi conta. Legge i dati tramite la tua chiave API.
covers: connector:salesflare
code: assistant.py, onboarding.py
site: More sources, Connect, Remove
translated: ebad7aa388906369
---
## Cosa legge

I tuoi account, contatti e trattative in Salesflare, e il feed di ogni account: le email dei colleghi in cui non eri tra i destinatari e le riunioni con le note.

Nella [Posta in arrivo](inbox.md), una conversazione email di Salesflare compare sotto il nome del cliente e mostra l’oggetto, come in Gmail. Apri la conversazione per leggere cosa è stato inviato.

## Cosa può modificare

Niente. (Sul tuo computer, l’impostazione `join_pipelines` può aggiungerti agli account nelle pipeline che scegli. È disattivata per impostazione predefinita.)

## Collegalo

1. In Salesflare, apri [Impostazioni, chiavi API](https://app.salesflare.com/#/settings/apikeys) e crea una chiave.
2. Su una Machine ospitata: apri la pagina di configurazione su app.themachine.computer/setup, vai su **Altre fonti**, apri Salesflare CRM, incolla la chiave e premi **Collega**.
3. Nella dashboard: **Connessioni**, **Clienti**, Salesflare CRM, incolla la chiave e premi **Collega**. La scheda mostra a che punto è la sincronizzazione.

## Dettagli della sincronizzazione

In **Connessioni**, **Clienti**, Salesflare mostra a che punto è la sincronizzazione: gli account controllati in questo ciclo, quelli eventualmente saltati perché Salesflare era troppo lento e quelli che la tua chiave API non riesce ad aprire (**senza accesso**). Se un ciclo dura ore, viene indicato che potrebbe essersi bloccato.

I riquadri mostrano il numero di account letti questa settimana e di email e riunioni importate.

Non c’è nulla da fare se alcuni account non sono accessibili: il resto viene importato normalmente. Se la tua chiave API non riesce ad aprire nessun account, la scheda mostra **Serve il tuo aiuto**: usa la chiave di un utente che può visualizzarli. Una nuova chiave ricomincia da capo e legge di nuovo l’ultima settimana. Se Salesflare continua ad andare in timeout, ma ogni nuovo tentativo riesce, viene indicato che Salesflare è **a volte lento**.

Se Salesflare non ha attivato per il tuo team l’accesso ai feed tramite chiavi API, la scheda lo segnala: non verranno importate email o riunioni finché l’assistenza di Salesflare non lo attiva. La verifica viene ripetuta ogni 10 minuti nel primo giorno, poi circa ogni ora. Quando l’accesso funziona, la sincronizzazione riprende automaticamente.

- **Ferma**: non verrà importato nulla di nuovo finché non premi **Avvia**. La sincronizzazione riprende da dove si era interrotta.
- **Riavvia sincronizzazione**: ricomincia da capo e legge di nuovo l’ultima settimana. Non perderai nulla di ciò che è già stato importato.
- **Chiavi API**: apre la pagina delle chiavi API di Salesflare per crearne una nuova.

## Rimuovilo

- Nella dashboard: apri **Connessioni**, seleziona Salesflare, poi **Dettagli** e **Disconnetti**. I dati già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Salesflare nella pagina di configurazione.

## Revoca l’accesso in Salesflare

Elimina la chiave API in Salesflare, in Impostazioni, Chiavi API.
