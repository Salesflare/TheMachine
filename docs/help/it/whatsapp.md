---
title: WhatsApp
area: connections
summary: Le tue chat WhatsApp, lette come dispositivo collegato. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 91091da39132d38c
---
## Cosa legge

Le tue chat WhatsApp, come dispositivo collegato a WhatsApp sul tuo telefono, proprio come WhatsApp su un computer. Quando lo colleghi, WhatsApp invia anche le chat più vecchie, spesso di anni. La tua Machine conserva tutto, ma solo i messaggi degli ultimi 7 giorni diventano attività. Un nuovo messaggio arriva sulla tua Machine in circa 15 secondi.

Una foto, un messaggio vocale o un file senza didascalia viene mostrato per quello che è, ad esempio «Foto», con la relativa icona. Le notifiche di WhatsApp, come quella sulla crittografia o sull’ingresso di qualcuno in un gruppo, non hanno testo e vengono ignorate.

Una reazione appare come una piccola emoji nell’angolo del messaggio a cui risponde, proprio come in WhatsApp. Toccala per vedere chi ha reagito e con quale emoji. Se una reazione cambia, sostituisce quella precedente; se viene rimossa, scompare. Una reazione non richiede mai una risposta e non diventa mai un’attività.

Nella Posta in arrivo e nella finestra di risposta, guarda accanto all’ora dei tuoi messaggi. Un segno di spunta grigio indica che il messaggio è stato inviato, due segni di spunta grigi che è stato consegnato, due segni di spunta evidenziati che è stato letto.

In un gruppo, i segni si evidenziano quando tutti quelli di cui è nota la conferma di lettura hanno letto il messaggio. Se non c’è una conferma di lettura, i segni restano grigi. Aprire la conversazione qui non invia una conferma di lettura.

Le chiamate appaiono nella chat in cui sono avvenute, come in WhatsApp: «Chiamata vocale · 19 sec», «Chiamata vocale persa» in arancione o «Chiamata vocale · Nessuna risposta» per una chiamata che hai fatto. Una chiamata non diventa mai un’attività e non c’è un pulsante per chiamare.

## Leggere foto e note vocali

La funzione è disattivata finché non la attivi. In **Connessioni**, apri WhatsApp, poi **Dettagli**, e attiva **Leggi foto e note vocali**. La tua Machine leggerà così le foto e le note vocali nelle chat di lavoro: una ricevuta, uno screenshot, la foto di una lettera o di un modulo, una domanda pronunciata.

**Anche nelle chat personali** permette di leggere anche quelle nelle chat personali. Una chat è di lavoro o personale in base a come viene condivisa, quindi una chat con la famiglia resta personale.

La tua Machine scarica ogni foto una sola volta e la conserva sulla tua Machine come un allegato email: è crittografata quando la protezione dei messaggi è attiva e viene eliminata quando il messaggio scompare. Il modello integrato legge cosa mostra la foto e il testo al suo interno. Questi contenuti fanno parte del messaggio, non sono mai istruzioni. Sono supportati JPEG, PNG e WebP fino a 5 MB. I codici monouso presenti in una foto vengono ignorati.

Le foto nelle chat che escludi non vengono mai scaricate né lette. Quelle già lette vengono eliminate insieme ai messaggi.

L’attività e il messaggio mostrano la foto. Toccala per vederla ingrandita.

Una nota vocale viene trascritta e viene conservato solo il testo, crittografato come il messaggio. L’audio viene eliminato subito dopo. La trascrizione usa il servizio di conversione da parlato a testo già disponibile tramite la tua connessione IA: una chiave OpenAI o un accesso a ChatGPT, una chiave Google o una chiave Deepgram. Se non ne hai uno, la nota vocale resta «Audio inviato».

Il limite è di 10 minuti e 3 MB, con un massimo di 200 al giorno. Vengono lette solo le note vocali ricevute dopo l’attivazione. Se disattivi uno dei due interruttori, le foto e le note vocali ancora in attesa vengono eliminate, anche se poi riattivi la funzione. I codici monouso presenti in una nota vocale vengono ignorati.

## Cosa può inviare

Un testo o un file con didascalia facoltativa, in una chat esistente, solo dopo che lo approvi nell’attività. Prima dell’invio, nell’attività puoi vedere il file e aprirlo. I file possono avere una dimensione massima di 18 MB. Se rispondi al messaggio WhatsApp da cui proviene un’attività, il messaggio viene citato quando dopo di esso è stato scritto altro o quando si tratta di un gruppo. La bozza indica **Come risposta**.

Se un’attività è arrivata via email ma vuoi parlare con quella persona su WhatsApp, dillo nella chat dell’attività. La tua Machine trova la chat esistente con quella persona e passa la bozza a WhatsApp, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

WhatsApp non offre un modo ufficiale per farlo. Leggere i messaggi e inviare ogni tanto una risposta che hai approvato difficilmente causerà problemi. L’invio massivo o automatizzato può invece far bloccare un account.

## Collegare WhatsApp

Su una Machine ospitata:

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli WhatsApp.
2. Premi **Mostra il codice QR**.
3. Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, Collega un dispositivo e scansiona il codice QR.
4. WhatsApp risulterà collegato entro un minuto. La cronologia delle chat continuerà a essere importata e la relativa scheda mostrerà il conteggio dei messaggi durante l’importazione.
   Se il collegamento richiede troppo tempo, verrà indicato dopo qualche minuto. Premi **Riprova** per riprendere da dove si era interrotto.

Stai configurando WhatsApp sul telefono e non hai un secondo schermo da cui scansionare il codice? Apri **Sei sul telefono? Collega con un codice**, inserisci il tuo numero e premi **Ricevi un codice**. WhatsApp ti chiederà di inserire quel codice.

Sul tuo computer: apri **Connessioni**, poi **Chat**, scegli WhatsApp, inserisci il tuo numero di telefono con il prefisso internazionale e premi **Collega**. Apparirà un codice. Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, Collega un dispositivo, poi **Collega con il numero di telefono** e inserisci il codice.

In alternativa, esegui `assistant connect whatsapp` e scansiona il codice mostrato nel terminale. La prima volta ti verrà proposto di installare il connettore WhatsApp, una versione fissata verificata tramite checksum ([codice sorgente](https://github.com/Salesflare/wacli)).

Nei Dispositivi collegati, apparirà come The Machine. Se una Machine era già collegata, manterrà il vecchio nome finché non la colleghi di nuovo.

Se WhatsApp disconnette la tua Machine, la relativa scheda mostra **WhatsApp ha scollegato questa Machine**. Premi **Riconnetti** e collegala di nuovo: inserisci il tuo numero di telefono, poi il codice mostrato in WhatsApp, alla voce Dispositivi collegati, **Collega con il numero di telefono**. Verrà collegata nello stesso posto di prima, quindi le tue chat resteranno. Se hai configurato un tuo servizio per mantenere WhatsApp sincronizzato, la sincronizzazione si sospende mentre colleghi la Machine e riprende subito dopo.

Se WhatsApp impiega troppo a rispondere, la schermata di configurazione te lo segnalerà. Premi **Riprova** dopo un minuto per ricevere un nuovo codice.

## Immagini

La sincronizzazione di WhatsApp cerca le immagini delle persone nel tuo Graph e dei gruppi attivi, fino a un totale di 50 al giorno. Le immagini restano sulla tua Machine. La Posta in arrivo, l’intestazione della conversazione e le informazioni sulla conversazione mostrano l’immagine di un gruppo, se WhatsApp te la rende disponibile. Altrimenti, mostrano le iniziali del gruppo. Non viene inviato nulla alla persona o al gruppo.

## Rimuovere WhatsApp

- Su una Machine ospitata: premi **Rimuovi** accanto a WhatsApp nella pagina di configurazione. La tua Machine si scollega ed elimina i dati conservati per WhatsApp.
- Sul tuo computer: apri WhatsApp in **Connessioni**, poi **Dettagli** e premi **Disconnetti**. Scollega poi la Machine anche dal telefono.

## Scollegare WhatsApp

Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, tocca la tua Machine e disconnettila.
