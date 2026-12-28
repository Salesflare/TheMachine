---
title: Passaggi
area: fleet
summary: Condividi un’attività con un collega o passala alla sua Machine con Passa… nell’attività. Ricontattalo più tardi o riprendila.
covers: handoffs
code: machine/fleet/requests.py, dashboard.html
order: 3
translated: efc4d69a7602820e
---
## Passa un’attività

1. Nell’attività, apri **…**, poi **Passa…** e scegli **Un collega**.
2. Scegli a chi passarla, controlla cosa includere (× esclude una parte) e aggiungi una nota. Non viene condiviso nulla da un account personale o di un’altra azienda.
3. Invia. La sua Machine gli mostrerà l’attività.

La sua Machine gli invia una notifica sul telefono o su Telegram. Se non ha configurato nessuno dei due, gli invia un’unica email con il nome di chi gliel’ha passata, il titolo e un link. Vedi [Notifiche](notifications.md).

Viene condivisa anche una conversazione di Intercom. Se la sua Machine legge lo stesso workspace Intercom, con **Leggi il messaggio** può aprirla e la sua risposta viene inviata su Intercom. Altrimenti, l’attività contiene un link alla conversazione.

Nel frattempo, l’attività mostra cosa hai chiesto e quando («Chiesto a Pat mar 3 nov: …»), ma solo se queste informazioni aggiungono qualcosa al titolo. L’attività appare in **Torna più tardi**, con la dicitura «Con Pat · in attesa» e una data per ricontattarlo. **Ricontatta ora** prepara un breve sollecito per Pat, che puoi inviare; **Cambia orario** sposta la data del promemoria.

Se la Machine di Pat non può inviargli notifiche, l’attività mostra «Pat non riceverà una notifica. Avvisalo tu.» Avvisa Pat direttamente. La dicitura scompare quando attiva le notifiche.

L’attività torna in cima solo quando c’è qualcosa da decidere: Pat ha risposto, ha rifiutato o l’ha completata, il passaggio non è riuscito oppure è arrivata una scadenza. La data per ricontattarlo dipende dalla scadenza: qualche ora se è per oggi, il giorno lavorativo precedente se è imminente, la mattina successiva se è urgente e, negli altri casi, dopo 3 giorni lavorativi.

Quando torna per un aggiornamento, l’attività mostra «Ancora con Pat». **Ricontatta ora** prepara un breve sollecito per Pat sul canale a cui hai scritto (Slack, WhatsApp, Telegram o email), nell’attività. Il messaggio non viene inviato finché non scegli **Invia**. Poi l’attività resta in attesa di Pat. Se nessuno dei servizi collegati può inviargli un messaggio, si apre la chat e te lo segnala. **Riprendi** e **Passa a qualcun altro** si trovano in **…**, poi **Passa…**.

La chat dell’attività mostra quando è stata passata («Passata alla Machine di Pat · 14:02») e cosa è successo: accettata, rifiutata (con la sua nota) o completata. Se non ha ancora risposto, puoi scegliere **Segna come fatto**, **Posticipa** e **Non serve**. Per sollecitarlo o riprendere l’attività, scrivilo nella chat.

Se il passaggio non è stato inviato, l’attività e la chat lo segnalano e mostrano **Riprova**.

## Cosa vedono

Solo quell’attività: la tua richiesta, la tua nota, la scadenza, il contatto e le copie dei messaggi condivisi (fino a tre, senza allegati). Non vedono la tua casella di posta né le tue altre attività. Possono scegliere **Accetta** o **Rifiuta**.

Quando accettano, l’attività diventa loro. La tua risulta completata oppure resta in attesa del loro esito se ha un **Fatto quando**. Non lavorate entrambi sulla stessa attività. Se vuoi che qualcuno la controlli senza smettere di occupartene tu, usa [Chiedi una revisione](ask-to-review.md).

## Passala a qualcun altro

Mentre ce l’ha un collega, l’attività lo indica in una riga («Con Pat · in attesa»), con **Riprendi** e **Passa a qualcun altro** in **…**, poi **Passa…**. **Riprendi** la rende di nuovo tua: la Machine di Pat riceve una notifica e la sua risposta non la sposta più.

**Passa a qualcun altro** apre il modulo per passare l’attività. Oppure scrivilo nella chat dell’attività («questa dovrebbe andare a Kim»): l’attività mostra «Ancora con Pat finché non la passi a Kim», con **Rivedi il passaggio a** Kim.

Un’attività può essere passata a ogni collega una sola volta: se Pat ce l’ha già, sceglierlo di nuovo nel modulo serve per ricontattarlo. **Chiedi un aggiornamento** prepara lo stesso sollecito, con una tua frase se ne aggiungi una.

**Riprendi da** Pat è attivo per impostazione predefinita. Disattivalo per lasciare l’attività a entrambi. Non viene inviato nulla finché non scegli **Passa**. La Machine di Pat riceve una notifica e la sua copia dell’attività scompare.

## Se rifiutano

Possono spiegare perché: non è una loro attività, è già stata completata oppure non hanno tempo questa settimana. Poi puoi scegliere **Lo faccio io**, **Posticipa** o **Segna come fatto**, oppure **Passa a qualcun altro** in **…**. Lo stesso vale se non rispondono in tempo. **Lo faccio io** rende di nuovo tua l’attività, che apparirà in Per te.

L’attività torna anche a te se chi l’ha accettata sceglie in seguito **Non serve**. Le novità che arrivano di notte ti vengono mostrate all’inizio della giornata.

## Qualcuno fuori dal Network

Scegli **Per email**: la tua Machine prepara una bozza email da inviare. Mentre scrivi, suggerisce prima le persone della tua Fleet, poi quelle della tua azienda. Aggiungi una pagina attività, così possono rispondere con un solo tocco: vedi [Pagine delle attività](task-pages.md).

Disponibile solo per le attività di lavoro. Seleziona cosa includere: qualche riga sull’attività, la bozza, i link e i file. I contenuti personali e quelli Solo tu restano esclusi. **Prepara email** aggiunge l’email all’attività. Leggila, poi inviala dalla tua casella di posta. Non viene fatto alcun tracciamento.

Le attività da Intercom o Slack non hanno una casella di posta propria, quindi l’email viene inviata dalla tua casella di posta di lavoro.

L’attività viene quindi seguita come una promessa, finché la persona non risponde che è stata completata o finché non la segni come completata. L’email termina con «Occupatene nella tua Machine»: se si iscrive da lì, può entrare nella tua Fleet e l’attività passa alla sua Machine. Disattiva questa frase in **Impostazioni**, nella sezione Fleet.
