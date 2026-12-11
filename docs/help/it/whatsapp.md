---
title: WhatsApp
area: connections
summary: Le tue chat WhatsApp, lette come dispositivo collegato. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 666d8f17b34cd80f
---
## Cosa legge

Le tue chat WhatsApp, come dispositivo collegato a WhatsApp sul tuo telefono, proprio come WhatsApp su un computer. Quando la colleghi, WhatsApp invia anche le chat più vecchie, spesso di anni. La tua Machine conserva tutto, ma solo i messaggi degli ultimi 7 giorni diventano attività. Un nuovo messaggio arriva alla tua Machine in circa 15 secondi.

Una foto, un messaggio vocale o un file senza didascalia viene mostrato per quello che è, ad esempio «Foto», con la relativa icona. Gli avvisi di WhatsApp, come quello sulla crittografia o l’ingresso di una persona in un gruppo, non contengono testo e vengono esclusi.

Una reazione appare come una piccola emoji nell’angolo del messaggio a cui si riferisce, come in WhatsApp. Toccala per vedere chi ha reagito e con quale emoji. Se una reazione cambia, sostituisce quella precedente; se viene rimossa, scompare. Una reazione non richiede mai una risposta e non diventa mai un’attività.

Nella Posta in arrivo e nella finestra di risposta, guarda accanto all’ora dei tuoi messaggi. Una spunta grigia significa che il messaggio è stato inviato, due spunte grigie che è stato consegnato e due spunte colorate che è stato letto. Se lo stato non è disponibile, viene mostrata solo l’ora.

In un gruppo, le spunte diventano colorate quando tutti quelli di cui si conosce lo stato di consegna hanno letto il messaggio. Aprire la conversazione qui non invia una conferma di lettura.

Le chiamate compaiono nella chat in cui sono avvenute, come in WhatsApp: «Chiamata vocale · 19 sec», «Chiamata vocale persa» in arancione o «Chiamata vocale · Nessuna risposta» per una chiamata effettuata da te. Una chiamata non diventa mai un’attività e non è disponibile alcun pulsante per chiamare.

## Leggi foto e note vocali

La funzione è disattivata finché non la attivi. In **Connessioni**, apri WhatsApp, poi **Dettagli**, e attiva **Leggi foto e note vocali**. La Machine leggerà le foto e le note vocali nelle chat di lavoro: una ricevuta, uno screenshot, la foto di una lettera o di un modulo, una domanda pronunciata a voce.

**Anche nelle chat personali** permette di leggere anche quelle nelle chat personali. Una chat è di lavoro o personale in base a come viene considerata la condivisione, quindi una chat con la famiglia resta personale.

La Machine scarica ogni foto una sola volta e la conserva sulla tua Machine come un allegato email: è crittografata quando la protezione dei messaggi è attiva e viene eliminata quando il messaggio viene eliminato. Il modello della Machine legge ciò che mostra la foto e il testo al suo interno. Tutto questo viene considerato parte del messaggio, mai come istruzioni. Sono supportati JPEG, PNG e WebP fino a 5 MB. I codici monouso nelle foto vengono esclusi.

Le foto nelle chat che escludi non vengono mai scaricate né lette; quelle già lette vengono eliminate insieme ai relativi messaggi.

L’attività e il messaggio mostrano la foto. Toccala per vederla ingrandita.

Una nota vocale viene trascritta e viene conservato solo il testo, crittografato come il messaggio. L’audio viene eliminato subito dopo. La trascrizione usa il servizio di conversione da voce a testo già disponibile nella tua connessione IA: una chiave OpenAI o un accesso a ChatGPT, una chiave Google o una chiave Deepgram. Se non ne hai uno, la nota vocale resta «Audio inviato».

Sono supportate note vocali fino a 10 minuti e 3 MB, per un massimo di 200 al giorno. La funzione riguarda solo le note vocali ricevute dopo l’attivazione. Se disattivi uno dei due interruttori, le foto e le note vocali ancora in attesa vengono eliminate, anche se riattivi la funzione. I codici monouso contenuti in questi file vengono esclusi.

## Cosa può inviare

Puoi inviare un testo o un singolo file fino a 18 MB, con una didascalia facoltativa, in una chat esistente. Prima di inviare un file da un’attività, puoi aprirlo dalla bozza.

Quando scrivi nella conversazione, il messaggio viene inviato senza citazione. La bozza di un’attività cita il messaggio originale solo se qualcun altro ha scritto nella stessa chat nel frattempo. In quel caso, la bozza mostra **Come risposta**.

Nella Posta in arrivo, premi **Invia** per iniziare a rispondere. WhatsApp può inviare il messaggio mentre la tua Machine legge i nuovi messaggi; l’ora della risposta viene mostrata quando WhatsApp ne conferma l’invio.

Se un’attività è arrivata via email, ma parli con quella persona su WhatsApp, dillo nella chat dell’attività. La Machine trova la chat esistente e passa la bozza a WhatsApp, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

WhatsApp non offre un modo ufficiale per farlo. Leggere i messaggi e inviare ogni tanto una risposta approvata da te difficilmente crea problemi; l’invio massivo o automatizzato può causare il blocco dell’account.

## Collega WhatsApp

Su una Machine ospitata:

1. Nella dashboard, apri **Connessioni**, poi **Chat**, e seleziona WhatsApp.
2. Premi **Mostra il codice QR**.
3. Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, Collega un dispositivo e scansiona il codice QR.
4. WhatsApp risulta collegato entro un minuto. La cronologia delle chat continua ad arrivare anche dopo e la scheda mostra il conteggio dei messaggi mentre vengono ricevuti.
   Se il collegamento richiede troppo tempo, viene indicato dopo qualche minuto. Premi **Riprova** per riprendere da dove si era interrotto.

Stai configurando WhatsApp sul telefono e non hai un secondo schermo da cui scansionare il codice? Apri **Sei sul telefono? Collega con un codice**, inserisci il tuo numero e premi **Ricevi un codice**. WhatsApp ti chiederà di inserire quel codice.

Sul tuo computer: apri **Connessioni**, poi **Chat**, seleziona WhatsApp, inserisci il tuo numero di telefono con il prefisso internazionale e premi **Collega**. Verrà mostrato un codice. Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, Collega un dispositivo, poi **Collega con numero di telefono invece** e inserisci il codice.

In alternativa, esegui `assistant connect whatsapp` e scansiona il codice mostrato nel terminale. Al primo avvio, ti verrà proposto di installare il connettore WhatsApp, una versione fissata e verificata tramite checksum ([codice sorgente](https://github.com/Salesflare/wacli)).

In Dispositivi collegati, viene mostrata come The Machine. Una Machine collegata in precedenza mantiene il vecchio nome finché non la colleghi di nuovo.

Se WhatsApp disconnette la tua Machine, la scheda mostra **WhatsApp ha scollegato questa Machine**. Premi **Riconnetti** e collegala di nuovo: inserisci il tuo numero di telefono e il codice mostrato in WhatsApp, in Dispositivi collegati, **Collega con numero di telefono invece**. Verrà collegata nello stesso posto di prima, quindi le tue chat resteranno. Se hai configurato un tuo servizio per mantenere WhatsApp sincronizzato, si mette in pausa mentre effettui il collegamento e riparte al termine.

Se WhatsApp impiega troppo tempo a rispondere, verrà indicato durante la configurazione. Premi **Riprova** dopo un minuto per ricevere un nuovo codice.

## Immagini

La sincronizzazione di WhatsApp cerca le immagini dei contatti nel tuo Graph e dei gruppi attivi, fino a un massimo di 50 al giorno. Le immagini restano sulla tua Machine. La Posta in arrivo, l’intestazione della conversazione e le informazioni della conversazione mostrano l’immagine di un gruppo se WhatsApp te la rende disponibile. Altrimenti, mostrano le iniziali del gruppo. Non viene inviato nulla alla persona o al gruppo.

## Rimuovi WhatsApp

- Su una Machine ospitata: premi **Rimuovi** accanto a WhatsApp nella pagina di configurazione. La tua Machine si scollega ed elimina i dati conservati per WhatsApp.
- Sul tuo computer: apri **Connessioni**, seleziona WhatsApp, apri **Dettagli** e premi **Disconnetti**. Poi scollega WhatsApp anche dal telefono.

## Scollega WhatsApp

Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, tocca la tua Machine e disconnettila.
