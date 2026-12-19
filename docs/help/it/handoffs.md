---
title: Passaggi
area: fleet
summary: Condividi un’attività con un collega o passala alla sua Machine con **Passa…**. Ricontattalo più tardi o riprendila.
covers: handoffs
code: fleet_requests.py, dashboard.html
order: 3
translated: 39a578de6d90a75f
---
## Passa un’attività

1. Nell’attività, apri **…**, poi **Passa…** e scegli **Un collega**.
2. Scegli a chi passarla, controlla cosa includere (× esclude una parte) e aggiungi una nota. Non viene incluso nulla da un account personale o da un’altra azienda.
3. Invia. La sua Machine gli mostra l’attività.

La sua Machine gli invia una notifica sul telefono o su Telegram. Se non ha configurato nessuno dei due, gli invia una sola email con il nome di chi l’ha passata, il titolo e un link. Scopri di più in [Notifiche](notifications.md).

Viene passata anche una conversazione di Intercom. Se la sua Machine legge lo stesso spazio di lavoro Intercom, **Leggi il messaggio** la apre e la risposta viene inviata su Intercom. Altrimenti, l’attività contiene un link alla conversazione.

Mentre aspetti, l’attività indica cosa hai chiesto e quando ("Chiesto a Pat mar 3 nov: …"), ma solo se queste informazioni aggiungono qualcosa al titolo. Compare sotto **Torna più tardi**, con lo stato "Con Pat · in attesa" e una data per ricontattarlo. **Ricontatta ora** prepara un breve sollecito per Pat da inviare; **Cambia orario** sposta il ricontatto.

Se la Machine di Pat non può inviargli notifiche, l’attività mostra "Pat non riceverà una notifica. Avvisalo." Avvisa Pat tu. La frase scompare quando attiva le notifiche.

L’attività torna in cima solo quando c’è qualcosa da decidere: Pat ha risposto, rifiutato o completato l’attività, il passaggio non è riuscito oppure è arrivata una scadenza. Il ricontatto segue la scadenza: dopo qualche ora se scade oggi, il giorno lavorativo prima se è imminente, la mattina dopo se è urgente, altrimenti dopo 3 giorni lavorativi.

Quando torna per il ricontatto, l’attività mostra "Ancora con Pat". **Ricontatta ora** prepara un breve sollecito per Pat nel canale in cui hai fatto la richiesta (Slack, WhatsApp, Telegram o email), direttamente nell’attività. Non viene inviato nulla finché non scegli **Invia**; poi l’attività torna in attesa di Pat. Se nessuno dei servizi che hai collegato può inviare un messaggio a Pat, si apre la chat con una nota che te lo spiega. Trovi **Riprendi** e **Passa a qualcun altro** in **…**, poi **Passa…**.

La chat dell’attività mostra quando è stata passata ("Passata alla Machine di Pat · 14:02") e cosa è successo: accettata, rifiutata (con la sua nota) o completata. Se non ha ancora risposto, trovi **Segna come fatto**, **Posticipa** e **Non serve**. Per sollecitarlo o riprendere l’attività, scrivilo nella chat.

Se il passaggio non è riuscito, l’attività e la chat lo indicano, con **Riprova**.

## Cosa vede

Solo quell’attività: la tua richiesta, la nota, la scadenza e il contatto, e le copie dei messaggi inclusi (fino a tre, senza allegati). Non vede la tua casella di posta né le altre tue attività. Può scegliere **Accetta** o **Rifiuta**.

Quando accetta, l’attività diventa sua. La tua risulta completata oppure resta in attesa del suo esito se ha un campo **Fatto quando**. Non lavorate entrambi sulla stessa attività: per chiedere a qualcuno di darle un’occhiata senza passarla, usa [Chiedi una revisione](ask-to-review.md).

## Passala a qualcun altro

Mentre è assegnata a un collega, l’attività lo indica con una riga ("Con Pat · in attesa") e trovi **Riprendi** e **Passa a qualcun altro** in **…**, poi **Passa…**. **Riprendi** te la assegna di nuovo: la Machine di Pat riceve una notifica e la sua risposta non modifica più l’attività.

**Passa a qualcun altro** apre il modulo per passare l’attività. Puoi anche scriverlo nella chat dell’attività ("questa dovrebbe andare a Kim"): l’attività mostra quindi "Resta con Pat finché non la passi a Kim", con **Rivedi il passaggio a** Kim.

Un’attività può essere passata a ogni collega una sola volta: se Pat ce l’ha già, sceglierlo di nuovo nel modulo serve per ricontattarlo. **Chiedi un aggiornamento** prepara lo stesso sollecito, con una tua frase se ne aggiungi una.

**Riprendi da** Pat è attivo per impostazione predefinita; disattivalo per lasciare l’attività a entrambi. Non viene inviato nulla finché non scegli **Passa**. La Machine di Pat riceve una notifica e la sua copia dell’attività viene rimossa.

## Se rifiuta

Può spiegare il motivo: non è una sua attività, è già stata completata oppure non ha tempo questa settimana. Poi scegli **Lo faccio io**, **Posticipa** o **Segna come fatto**, oppure **Passa a qualcun altro** in **…**. Lo stesso vale se non risponde in tempo. **Lo faccio io** ti assegna di nuovo l’attività, che compare sotto Per te.

## Una persona fuori dal Network

Scegli **Per email**: la tua Machine prepara un’email da inviare. Mentre scrivi, ti suggerisce prima le persone della tua Fleet, poi quelle della tua azienda. Aggiungi una pagina attività per permettere loro di rispondere con un solo tocco: vedi [Pagine delle attività](task-pages.md).

Disponibile solo per le attività di lavoro. Seleziona cosa includere: qualche riga sull’attività, la sua bozza, i link e i file. I contenuti personali e quelli visibili solo a te restano esclusi. **Prepara email** aggiunge l’email all’attività: leggila, poi inviala dalla tua casella di posta. Nessun tracciamento.

Un’attività da Intercom o Slack non ha una propria casella di posta, quindi l’email viene inviata dalla tua casella di lavoro.

L’attività tiene traccia della promessa finché la persona non risponde che l’ha completata o finché non la segni come completata. L’email termina con "Prendila in carico nella tua Machine": se si registra tramite quel link, può unirsi alla tua Fleet e l’attività passa alla sua Machine. Puoi disattivare quella frase in **Impostazioni**, nella sezione Fleet.
