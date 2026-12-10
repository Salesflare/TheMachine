---
title: WhatsApp
area: connections
summary: Le tue chat di WhatsApp, lette come dispositivo collegato. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: a0c1871aa01c8062
---
## Cosa legge

Le tue chat di WhatsApp, come dispositivo collegato a WhatsApp sul tuo telefono, proprio come WhatsApp sul computer. Quando lo colleghi, WhatsApp invia anche le chat più vecchie, spesso di anni. La tua Machine conserva tutto, ma solo i messaggi degli ultimi 7 giorni diventano attività. Un nuovo messaggio arriva sulla tua Machine in circa 15 secondi.

Una foto, un messaggio vocale o un file senza didascalia viene mostrato per quello che è, per esempio «Foto», con la sua icona. Gli avvisi di WhatsApp, come quello sulla crittografia o sull’ingresso di una persona in un gruppo, non contengono testo e vengono ignorati.

Una reazione appare come una piccola emoji nell’angolo del messaggio a cui si riferisce, proprio come in WhatsApp. Tocca la reazione per vedere chi l’ha aggiunta e quale emoji ha usato. Se viene modificata, sostituisce quella precedente; se viene rimossa, scompare. Una reazione non richiede mai una risposta e non diventa mai un’attività.

Le chiamate vengono mostrate nella chat in cui sono avvenute, proprio come in WhatsApp: «Chiamata vocale · 19 sec», «Chiamata vocale persa» in arancione o «Chiamata vocale · Nessuna risposta» per una chiamata che hai fatto. Una chiamata non diventa mai un’attività e non c’è un pulsante per chiamare.

## Leggi foto e note vocali

Questa opzione è disattivata finché non la attivi. In **Connessioni**, apri WhatsApp, poi **Dettagli**, e attiva **Leggi foto e note vocali**. The Machine leggerà le foto e le note vocali nelle chat di lavoro: una ricevuta, uno screenshot, la foto di una lettera o di un modulo, una domanda pronunciata.

**Anche nelle chat personali** legge anche quelle nelle tue chat personali. Una chat è considerata di lavoro o personale in base alle impostazioni di condivisione, quindi una chat con la famiglia resta personale.

The Machine scarica ogni foto una sola volta e la conserva sulla tua Machine come un allegato email: crittografata quando la protezione dei messaggi è attiva ed eliminata quando il messaggio viene eliminato. Il modello di The Machine legge cosa mostra la foto e il testo al suo interno. Tutto questo viene considerato parte del messaggio, mai un’istruzione. Sono supportati JPEG, PNG e WebP fino a 5 MB. I codici monouso presenti in una foto vengono ignorati.

Le foto nelle chat che escludi non vengono mai scaricate né lette. Quelle già lette vengono eliminate insieme ai relativi messaggi.

L’attività e il messaggio mostrano la foto. Toccalo per vederla ingrandita.

Una nota vocale viene trascritta e viene conservato solo il testo, crittografato come il messaggio. L’audio viene eliminato subito dopo. La trascrizione usa il servizio di riconoscimento vocale già disponibile nella tua connessione IA: una chiave OpenAI o l’accesso a ChatGPT, una chiave Google o una chiave Deepgram. Se non ne hai uno, la nota vocale resta «Audio inviato».

La durata massima è di 10 minuti e la dimensione massima di 3 MB, con un limite di 200 al giorno. Vengono elaborate solo le note vocali ricevute dopo aver attivato l’opzione. Se disattivi uno dei due interruttori, le foto e le note vocali ancora in attesa vengono eliminate, anche se riattivi l’opzione. I codici monouso contenuti in una foto o in una nota vocale vengono ignorati.

## Cosa può inviare

Un testo o un file con una didascalia facoltativa, in una chat già esistente, solo dopo che lo approvi nell’attività. Prima dell’invio, l’attività mostra il file e puoi aprirlo. La dimensione massima di un file è 18 MB. Se rispondi al messaggio WhatsApp da cui è nata un’attività, il messaggio viene citato quando dopo di esso sono stati inviati altri messaggi o quando si tratta di un gruppo. La bozza mostra **Come risposta**.

Se un’attività è arrivata via email, ma parli con quella persona su WhatsApp, dillo nella chat dell’attività. The Machine trova la chat esistente con quella persona e passa la bozza a WhatsApp, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

WhatsApp non offre un modo ufficiale per farlo. È molto improbabile che leggere i messaggi e inviare ogni tanto una risposta che hai approvato crei problemi. L’invio massivo o automatico può invece causare il blocco dell’account.

## Collega WhatsApp

Su una Machine ospitata:

1. Nella dashboard, apri **Connessioni**, poi **Chat**, e scegli WhatsApp.
2. Premi **Mostra il codice QR**.
3. Sul telefono, in WhatsApp, apri Impostazioni, Dispositivi collegati, Collega un dispositivo e scansiona il codice QR.
4. WhatsApp risulta collegato entro un minuto. La cronologia delle chat continuerà ad arrivare e la scheda mostrerà quanti messaggi restano da sincronizzare.
   Se il collegamento richiede troppo tempo, vedrai un avviso dopo qualche minuto. Premi **Riprova** per riprendere da dove si era interrotto.

Stai configurando WhatsApp sul telefono e non hai un secondo schermo da cui scansionare il codice? Apri **Sei sul telefono? Collega con un codice**, inserisci il tuo numero e premi **Ricevi un codice**. WhatsApp ti chiederà di inserire quel codice.

Sul tuo computer: apri **Connessioni**, poi **Chat**, scegli WhatsApp, inserisci il numero di telefono con il prefisso internazionale e premi **Collega**. Verrà mostrato un codice. Sul telefono, in WhatsApp, apri Impostazioni, Dispositivi collegati, Collega un dispositivo, poi **Collega con il numero di telefono**, e inserisci il codice.

In alternativa, esegui `assistant connect whatsapp` e scansiona il codice mostrato nel terminale. La prima volta ti verrà proposto di installare il connettore WhatsApp, una versione bloccata e verificata tramite checksum ([codice sorgente](https://github.com/Salesflare/wacli)).

In Dispositivi collegati, il nome mostrato è The Machine. Se una Machine era già collegata, manterrà il vecchio nome finché non la colleghi di nuovo.

Se WhatsApp disconnette la tua Machine, la scheda mostra **WhatsApp ha scollegato questa Machine**. Premi **Riconnetti** e collegala di nuovo: inserisci il tuo numero di telefono e poi il codice mostrato in WhatsApp, alla voce Dispositivi collegati, **Collega con il numero di telefono**. La Machine si collegherà come prima, quindi le tue chat resteranno al loro posto. Se hai configurato un tuo servizio per mantenere WhatsApp sincronizzato, si metterà in pausa mentre effettui il collegamento e ripartirà al termine.

Se WhatsApp impiega troppo tempo a rispondere, durante la configurazione vedrai un avviso. Dopo un minuto, premi **Riprova** per ricevere un nuovo codice.

## Immagini

La sincronizzazione di WhatsApp cerca le immagini delle persone nel tuo Graph e dei gruppi attivi, fino a un massimo complessivo di 50 al giorno. Le immagini restano sulla tua Machine. La Posta in arrivo, l’intestazione della conversazione e le informazioni sulla conversazione mostrano l’immagine del gruppo, se WhatsApp te la rende disponibile. Altrimenti mostrano le iniziali del gruppo. Non viene inviato nulla alla persona o al gruppo.

## Rimuovi WhatsApp

- Su una Machine ospitata: premi **Rimuovi** accanto a WhatsApp nella pagina di configurazione. La tua Machine si scollega ed elimina i dati conservati per WhatsApp.
- Sul tuo computer: apri **Connessioni**, seleziona WhatsApp, poi **Dettagli** e infine **Disconnetti**. Scollega WhatsApp anche dal telefono.

## Scollega WhatsApp

Sul telefono, in WhatsApp, apri Impostazioni, Dispositivi collegati, tocca la tua Machine e disconnettila.
