---
title: Salesflare CRM
area: connections
summary: Account, contatti e trattative, per sapere chi conta. Legge i dati usando la tua chiave API.
covers: connector:salesflare
code: assistant.py, onboarding.py
site: More sources, Connect, Remove
translated: 364dc0cd354a00f2
---
## Cosa legge

I tuoi account, contatti e trattative in Salesflare, e il feed di ogni account: le email dei colleghi di cui non eri destinatario e le riunioni con i relativi appunti.

Nella [Posta in arrivo](inbox.md), una conversazione email di Salesflare compare sotto il nome del cliente e ne mostra l’oggetto, come in Gmail. Apri la conversazione per leggere i messaggi inviati. Se dall’email più recente è nata un’attività contrassegnata come Fatto o Non serve, la relativa riga conserva il link. Le attività contrassegnate come **Sembra fatto** non compaiono nella riga della Posta in arrivo.

Le email mantengono la spaziatura tra i paragrafi e le interruzioni di riga singole, con una riga vuota tra la firma e il messaggio citato sotto. Le email meno recenti recuperano la spaziatura quando vengono importate con una sincronizzazione normale.

## Cosa può modificare

Niente. (Sul tuo computer, l’impostazione `join_pipelines` può aggiungerti agli account nelle pipeline selezionate. È disattivata per impostazione predefinita.)

## Collega

1. In Salesflare, apri [Impostazioni, Chiavi API](https://app.salesflare.com/#/settings/apikeys) e crea una chiave.
2. Su una Machine ospitata: apri la pagina di configurazione su app.themachine.computer/setup, vai a **Altre fonti**, apri Salesflare CRM, incolla la chiave e premi **Collega**.
3. Nella dashboard: **Connessioni**, **Clienti**, Salesflare CRM, incolla la chiave e premi **Collega**. La scheda mostra quindi a che punto è la sincronizzazione.

## Dettagli della sincronizzazione

In **Connessioni**, **Clienti**, la scheda di Salesflare mostra a che punto è: gli account controllati in questo ciclo, quelli eventualmente ignorati perché Salesflare era troppo lento e quelli che la tua chiave API non può aprire (**senza accesso**). Se un ciclo dura ore, la scheda indica che potrebbe essersi bloccato.

I riquadri contano gli account letti questa settimana e le email e le riunioni importate.

Non c’è nulla da fare se alcuni account non sono accessibili: gli altri vengono importati normalmente. Se la tua chiave API non riesce ad aprire nessun account, la scheda mostra **Serve il tuo aiuto**: usa la chiave di un utente che può visualizzarli. Una nuova chiave riparte da zero e legge di nuovo l’ultima settimana. Se Salesflare continua ad andare in timeout, ma ogni nuovo tentativo riesce, la scheda indica che Salesflare è **a volte lento**.

Se Salesflare non ha attivato per il tuo team l’accesso ai feed tramite chiavi API, la scheda lo indica: non verranno importate email o riunioni finché il supporto di Salesflare non lo attiva. Il controllo viene ripetuto ogni 10 minuti il primo giorno, poi circa ogni ora. Quando funziona, la sincronizzazione riprende automaticamente.

- **Ferma**: non verrà importato nulla di nuovo finché non premi **Avvia**. La sincronizzazione riprende da dove si era interrotta.
- **Riavvia sincronizzazione**: ricomincia da capo e legge di nuovo l’ultima settimana. Non perdi nulla di ciò che è già stato importato.
- **Chiavi API**: apre la pagina delle chiavi API di Salesflare, dove puoi crearne una nuova.

## Rimuovi

- Nella dashboard: **Connessioni**, apri Salesflare, **Dettagli**, poi **Disconnetti**. I dati già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Salesflare nella pagina di configurazione.

## Revoca l’accesso in Salesflare

Elimina la chiave API in Salesflare, in Impostazioni, Chiavi API.
