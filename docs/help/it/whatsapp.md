---
title: WhatsApp
area: connections
summary: Le tue chat di WhatsApp, lette come dispositivo collegato. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 246ba1dfd860d644
---
## Cosa legge

Le tue chat di WhatsApp, come dispositivo collegato al WhatsApp del tuo telefono, proprio come WhatsApp su un computer. Quando lo colleghi, WhatsApp invia anche le chat meno recenti, spesso di anni. La tua Machine conserva tutto, ma solo i messaggi degli ultimi 7 giorni diventano attività. Un nuovo messaggio arriva sulla tua Machine entro circa 15 secondi.

Una foto, un messaggio vocale o un file senza didascalia viene indicato con il suo nome, ad esempio «Foto», e la relativa icona. Le notifiche di WhatsApp, come quella sulla crittografia o sull’ingresso di una persona in un gruppo, non contengono testo e vengono escluse.

Una reazione compare come una piccola emoji nell’angolo del messaggio a cui reagisce, proprio come in WhatsApp. Toccala per vedere chi ha reagito e con quale emoji. Se una reazione cambia, sostituisce quella precedente. Se viene rimossa, scompare. Le reazioni non richiedono mai una risposta e non diventano mai attività.

Le chiamate compaiono nella chat in cui sono avvenute, proprio come in WhatsApp: «Chiamata vocale · 19 sec», «Chiamata vocale persa» in arancione o «Chiamata vocale · Nessuna risposta» per quelle che hai fatto. Una chiamata non diventa mai un’attività e non è disponibile alcun pulsante per chiamare.

## Leggi foto e note vocali

La funzione è disattivata finché non la attivi. In **Connessioni**, apri WhatsApp, poi **Dettagli** e attiva **Leggi foto e note vocali**. The Machine leggerà così le foto e le note vocali nelle chat di lavoro: una ricevuta, uno screenshot, la foto di una lettera o di un modulo, una domanda pronunciata a voce.

**Anche nelle chat personali** legge anche quelle delle tue chat personali. Una chat è considerata di lavoro o personale in base a come viene classificata per la condivisione, quindi una chat con la famiglia resta personale.

The Machine scarica ogni foto una sola volta e la conserva sulla tua Machine come un allegato email: crittografata quando la protezione dei messaggi è attiva ed eliminata quando viene eliminato il messaggio. Il modello integrato legge il contenuto della foto e il testo che contiene. Questi elementi vengono considerati parte del messaggio, mai istruzioni. Sono supportati i formati JPEG, PNG e WebP fino a 5 MB. Un codice monouso contenuto in una foto viene ignorato.

Le foto delle chat che escludi non vengono mai scaricate né lette. Quelle già lette vengono eliminate insieme ai relativi messaggi.

L’attività e il messaggio mostrano la foto. Toccala per ingrandirla.

Una nota vocale viene trascritta e viene conservato solo il testo, crittografato come il messaggio. L’audio viene eliminato subito dopo. La trascrizione usa il servizio di conversione da parlato a testo già disponibile nella tua connessione IA: una chiave OpenAI o un accesso a ChatGPT, una chiave Google o una chiave Deepgram. Se non ne hai uno, la nota vocale resta «Audio inviato».

Sono supportate note vocali fino a 10 minuti e 3 MB, con un limite di 200 al giorno. Vengono lette solo quelle ricevute dopo aver attivato la funzione. Se disattivi uno dei due interruttori, le foto e le note vocali ancora in attesa vengono eliminate, anche se poi riattivi la funzione. Un codice monouso contenuto in una nota vocale viene ignorato.

## Cosa può inviare

Un testo o un file con una didascalia facoltativa, in una chat già esistente, e solo dopo la tua approvazione nell’attività. Prima dell’invio, l’attività mostra il file e puoi aprirlo. I file possono avere dimensioni massime di 18 MB. Una risposta al messaggio WhatsApp da cui proviene un’attività include una citazione di quel messaggio se nel frattempo sono stati inviati altri messaggi o se si tratta di un gruppo. La bozza indica **Come risposta**.

Se un’attività arriva via email, ma vuoi parlare con quella persona su WhatsApp, scrivilo nella chat dell’attività. The Machine trova la chat esistente con quella persona e passa la bozza a WhatsApp, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

WhatsApp non offre un modo ufficiale per farlo. È molto improbabile che leggere i messaggi e inviare ogni tanto una risposta da te approvata causi problemi. L’invio massivo o automatizzato può invece portare al blocco dell’account.

## Collegalo

Su una Machine ospitata:

1. Nella dashboard, apri **Connessioni**, poi **Chat** e seleziona WhatsApp.
2. Premi **Mostra il codice QR**.
3. Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, Collega un dispositivo e scansiona il codice QR.
4. WhatsApp risulta collegato entro un minuto. La cronologia delle chat continua a essere importata e la scheda mostra quanti messaggi sono stati trasferiti.
   Se il collegamento richiede troppo tempo, dopo qualche minuto compare un avviso. Premi **Riprova** per riprendere da dove si era interrotto.

Stai configurando WhatsApp sul telefono e non hai un secondo schermo per scansionare il codice? Apri **Sei sul telefono? Collega con un codice**, inserisci il tuo numero e premi **Ricevi un codice**. WhatsApp ti chiederà di inserire quel codice.

Sul tuo computer: apri **Connessioni**, poi **Chat**, seleziona WhatsApp, inserisci il tuo numero di telefono con il prefisso internazionale e premi **Collega**. Comparirà un codice. Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, Collega un dispositivo, poi **Collega con il numero di telefono** e inserisci il codice.

In alternativa, esegui `assistant connect whatsapp` e scansiona il codice mostrato nel terminale. La prima volta ti verrà proposto di installare il connettore WhatsApp, una versione bloccata e verificata tramite checksum ([fonte](https://github.com/Salesflare/wacli)).

In Dispositivi collegati, la Machine compare come The Machine. Una Machine collegata in precedenza mantiene lì il suo vecchio nome finché non la colleghi di nuovo.

Se WhatsApp disconnette la tua Machine, sulla scheda compare **WhatsApp ha scollegato questa Machine**. Premi **Riconnetti** e collegala di nuovo: inserisci il tuo numero di telefono, poi il codice mostrato in WhatsApp, in Dispositivi collegati, **Collega con il numero di telefono**. La Machine viene collegata nello stesso posto di prima, così le tue chat restano al loro posto. Se hai configurato un tuo servizio per mantenere WhatsApp sincronizzato, si mette in pausa mentre colleghi la Machine e riparte al termine.

Se WhatsApp impiega troppo a rispondere, durante la configurazione compare un avviso. Premi **Riprova** un minuto dopo per ricevere un nuovo codice.

## Immagini

The Machine chiede a WhatsApp le foto del profilo delle persone nel tuo Graph che non ne hanno una, fino a un massimo di 50 al giorno, tramite la sincronizzazione che mantiene WhatsApp aggiornato. Non viene inviato loro nulla. Chi nasconde la propria foto non ne avrà una visibile.

## Rimuovilo

- Su una Machine ospitata: premi **Rimuovi** accanto a WhatsApp nella pagina di configurazione. La tua Machine si scollega ed elimina i dati conservati per WhatsApp.
- Sul tuo computer: apri **Connessioni**, seleziona WhatsApp, poi **Dettagli** e infine **Disconnetti**. Scollega WhatsApp anche dal telefono.

## Scollegalo da WhatsApp

Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, tocca la tua Machine e seleziona Esci.
