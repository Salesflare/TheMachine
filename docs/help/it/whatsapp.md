---
title: WhatsApp
area: connections
summary: Le tue chat di WhatsApp, lette come dispositivo collegato. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 2884836e7a6b62c0
---
## Cosa legge

Le tue chat di WhatsApp, come dispositivo collegato a WhatsApp sul tuo telefono, proprio come WhatsApp su un computer. Quando lo colleghi, WhatsApp invia anche le chat meno recenti, spesso di anni. La tua Machine conserva tutto, ma solo i messaggi degli ultimi 7 giorni diventano attività. Un nuovo messaggio arriva sulla tua Machine in circa 15 secondi.

Una foto, un messaggio vocale o un file senza didascalia viene mostrato per quello che è, per esempio «Foto», con la relativa icona. Gli avvisi di WhatsApp, come quello sulla crittografia o sull’ingresso di qualcuno in un gruppo, non contengono testo e vengono ignorati.

Una reazione appare come una piccola emoji nell’angolo del messaggio a cui reagisce, proprio come in WhatsApp. Toccala per vedere chi ha reagito e con quale emoji. Se una reazione cambia, quella nuova sostituisce la precedente; se viene rimossa, scompare. Una reazione non richiede mai una risposta e non diventa mai un’attività.

Nella Posta in arrivo e nella finestra di risposta, guarda accanto all’ora dei tuoi messaggi. Un segno di spunta grigio significa che il messaggio è stato inviato, due segni di spunta grigi che è stato consegnato e due segni di spunta evidenziati che è stato letto. Se lo stato non è disponibile, viene mostrata solo l’ora.

In un gruppo, i segni si evidenziano quando tutte le persone di cui si conosce la conferma di lettura hanno letto il messaggio. Aprire la conversazione qui non invia una conferma di lettura.

Le chiamate appaiono nella chat in cui sono avvenute, proprio come in WhatsApp: «Chiamata vocale · 19 sec», «Chiamata vocale persa» in arancione oppure «Chiamata vocale · Nessuna risposta» per una chiamata che hai fatto. Una chiamata non diventa mai un’attività e non c’è un pulsante per chiamare.

## Leggi foto e note vocali

Questa opzione è disattivata finché non la attivi. In **Connessioni**, apri WhatsApp, poi **Dettagli** e attiva **Leggi foto e note vocali**. La Machine leggerà le foto e le note vocali nelle chat di lavoro: una ricevuta, uno screenshot, la foto di una lettera o di un modulo, una domanda pronunciata.

**Anche nelle chat personali** consente di leggere anche quelle nelle chat personali. Una chat è di lavoro o personale in base alle impostazioni di condivisione, quindi una chat con la famiglia resta personale.

La Machine scarica ogni foto una sola volta e la conserva sulla tua Machine come un allegato email: è crittografata quando la protezione dei messaggi è attiva e viene eliminata quando il messaggio viene rimosso. Il suo modello legge cosa mostra la foto e il testo al suo interno. Questo viene considerato parte del messaggio, mai come istruzioni. JPEG, PNG e WebP fino a 5 MB. Un codice monouso presente in una foto viene ignorato.

Le foto delle chat che escludi non vengono mai scaricate né lette, e quelle già lette vengono eliminate insieme ai relativi messaggi.

L’attività e il messaggio mostrano la foto. Toccala per vederla ingrandita.

Una nota vocale viene trascritta e viene conservato solo il testo, crittografato come il messaggio. L’audio viene eliminato subito dopo. La trascrizione usa il servizio di riconoscimento vocale già disponibile nella tua connessione IA: una chiave OpenAI o un accesso a ChatGPT, una chiave Google o una chiave Deepgram. Se non ne hai uno, la nota vocale resta «Audio inviato».

Fino a 10 minuti e 3 MB, 200 al giorno. Vengono elaborate solo le note vocali ricevute dopo l’attivazione. Se disattivi uno dei due interruttori, le foto e le note vocali ancora in attesa vengono eliminate, anche se riattivi l’opzione. Un codice monouso presente in una nota vocale viene ignorato.

## Cosa può inviare

Invia un testo o un singolo file fino a 18 MB, con una didascalia facoltativa, in una chat esistente. Prima di inviare da un’attività, puoi aprire il file dalla bozza.

Quando scrivi nella conversazione, il messaggio viene inviato senza citazione. La bozza di un’attività cita il messaggio originale solo se nel frattempo qualcun altro ha scritto nella stessa chat. In tal caso, la bozza mostra **Come risposta**.

Nella Posta in arrivo, premi **Invia** per iniziare a rispondere. WhatsApp può inviare il messaggio mentre la tua Machine legge i nuovi messaggi. L’ora della risposta appare quando WhatsApp ne conferma l’invio.

Se un’attività è arrivata via email ma parli con quella persona su WhatsApp, scrivilo nella chat dell’attività. La Machine trova la chat esistente e passa la bozza a WhatsApp, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

WhatsApp non offre un modo ufficiale per farlo. Leggere i messaggi e inviare ogni tanto una risposta che hai approvato comporta pochissimi rischi; l’invio massivo o automatico può far bloccare un account.

Passa il cursore su un messaggio o tienilo premuto per reagire dal tuo WhatsApp collegato. Scegli di nuovo la stessa emoji per rimuoverla, oppure scegline un’altra per sostituirla.

## Collegalo

Su una Machine ospitata:

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli WhatsApp.
2. Premi **Mostra il codice QR**.
3. Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, Collega un dispositivo e scansiona il codice QR.
4. WhatsApp risulterà collegato entro un minuto. La cronologia delle chat continuerà ad arrivare e la scheda ne mostrerà il conteggio.
   Se il collegamento richiede troppo tempo, te lo segnalerà dopo qualche minuto. Premi **Riprova** per riprendere da dove si era interrotto.

Stai configurando tutto sul telefono e non hai un secondo schermo per scansionare il codice? Apri **Sei sul telefono? Collega con un codice**, inserisci il tuo numero e premi **Ricevi un codice**. WhatsApp ti chiederà quel codice.

Sul tuo computer: apri **Connessioni**, poi **Chat**, scegli WhatsApp, inserisci il tuo numero di telefono con il prefisso internazionale e premi **Collega**. Verrà mostrato un codice. Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, Collega un dispositivo, poi **Collega con il numero di telefono** e inserisci il codice.

Oppure esegui `assistant connect whatsapp` e scansiona il codice mostrato nel terminale. La prima volta ti verrà proposto di installare il connettore WhatsApp, una versione fissata e verificata tramite checksum ([codice sorgente](https://github.com/Salesflare/wacli)).

In Dispositivi collegati, apparirà come The Machine. Una Machine collegata in precedenza manterrà lì il vecchio nome finché non la collegherai di nuovo.

Se WhatsApp disconnette la tua Machine, la scheda mostra **WhatsApp ha scollegato questa Machine**. Premi **Riconnetti** e collegala di nuovo: inserisci il tuo numero di telefono e il codice mostrato in WhatsApp, in Dispositivi collegati, **Collega con il numero di telefono**. Si collegherà come prima, quindi le tue chat resteranno al loro posto. Se hai configurato un tuo servizio per mantenere WhatsApp sincronizzato, si fermerà durante il collegamento e riprenderà al termine.

Se WhatsApp impiega troppo tempo a rispondere, la configurazione te lo segnalerà. Premi **Riprova** dopo un minuto per ricevere un nuovo codice.

## Immagini

La sincronizzazione di WhatsApp cerca le immagini delle persone nel tuo Graph e dei gruppi attivi, fino a un totale di 50 al giorno. Le immagini restano sulla tua Machine. La Posta in arrivo, l’intestazione della conversazione e le informazioni sulla conversazione mostrano l’immagine di un gruppo se WhatsApp te la rende disponibile. Altrimenti, mostrano le iniziali del gruppo. Non viene inviato nulla alla persona o al gruppo.

## Rimuovilo

- Su una Machine ospitata: premi **Rimuovi** accanto a WhatsApp nella pagina di configurazione. La tua Machine si scollega ed elimina i dati conservati per WhatsApp.
- Sul tuo computer: apri **Connessioni**, poi WhatsApp e **Dettagli**, quindi premi **Disconnetti**. Poi scollega WhatsApp anche dal telefono.

## Scollegalo da WhatsApp

Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, tocca la tua Machine e disconnettiti.
