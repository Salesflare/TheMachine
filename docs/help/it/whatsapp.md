---
title: WhatsApp
area: connections
summary: Le tue chat WhatsApp, lette come dispositivo collegato. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: f2f0ede5e9f022d6
---
## Cosa legge

Le tue chat WhatsApp, come dispositivo collegato a WhatsApp sul tuo telefono, proprio come WhatsApp su un computer. Quando lo colleghi, WhatsApp invia anche le chat più vecchie, spesso di anni. La tua Machine conserva tutto, ma solo i messaggi degli ultimi 7 giorni diventano attività. Un nuovo messaggio arriva sulla tua Machine in circa 15 secondi.

Una foto, un messaggio vocale o un file senza didascalia viene mostrato per quello che è, per esempio «Foto», con la relativa icona. Gli avvisi di WhatsApp, come quello sulla crittografia o sull’ingresso di una persona in un gruppo, non contengono testo e vengono ignorati.

Una reazione appare come una piccola emoji nell’angolo del messaggio a cui reagisce, proprio come in WhatsApp. Tocca l’emoji per vedere chi ha reagito e con quale emoji. Se una reazione cambia, sostituisce quella precedente; se viene rimossa, scompare. Una reazione non richiede mai una risposta e non diventa mai un’attività.

Nella Posta in arrivo e nella finestra di risposta, guarda accanto all’ora dei tuoi messaggi. Una spunta grigia significa che il messaggio è stato inviato, due spunte grigie che è stato consegnato e due spunte evidenziate che è stato letto. Se lo stato non è disponibile, viene mostrata solo l’ora.

Quando in un gruppo viene menzionata una persona, nel messaggio compaiono «@» e il suo nome, come in WhatsApp. Se la Machine la conosce, il nome rimanda alla sua scheda. Se non hai salvato il nome, viene mostrato il numero.

In un gruppo, le spunte si evidenziano quando tutte le persone di cui è disponibile la conferma di lettura hanno letto il messaggio. Aprire la conversazione qui non invia una conferma di lettura.

Le chiamate appaiono nella chat in cui sono avvenute, proprio come in WhatsApp: «Chiamata vocale · 19 sec», «Chiamata vocale persa» in arancione o «Chiamata vocale · Nessuna risposta» per una chiamata che hai fatto. Una chiamata non diventa mai un’attività e non c’è un pulsante per chiamare.

## Leggi foto e note vocali

Questa funzione è disattivata finché non la attivi. In **Connessioni**, apri WhatsApp, poi **Dettagli** e attiva **Leggi foto e note vocali**. La tua Machine leggerà così le foto e le note vocali delle chat di lavoro: uno scontrino, uno screenshot, la foto di una lettera o di un modulo, una domanda pronunciata a voce.

**Anche nelle chat personali** legge anche quelle delle tue chat personali. Una chat viene considerata di lavoro o personale in base alle impostazioni di condivisione, quindi una chat con la famiglia resta personale.

La tua Machine scarica ogni foto una sola volta e la conserva proprio come un allegato email: crittografata quando la protezione dei messaggi è attiva e cancellata insieme al messaggio. Il suo modello legge ciò che mostra la foto e il testo al suo interno. Questo viene considerato parte del messaggio, mai un’istruzione. Sono supportati JPEG, PNG e WebP fino a 5 MB. Un codice monouso presente in una foto viene ignorato.

Le foto delle chat che escludi non vengono mai scaricate né lette. Quelle già lette vengono eliminate insieme ai relativi messaggi.

L’attività e il messaggio mostrano la foto. Tocca la foto per vederla ingrandita.

Una nota vocale viene trascritta: nel messaggio sono mostrati la durata, **Trascrizione** e il testo di ciò che è stato detto. Viene conservato solo il testo, crittografato come il messaggio. L’audio viene eliminato subito dopo. La trascrizione usa il servizio di riconoscimento vocale già disponibile tramite la tua connessione IA: una chiave OpenAI o l’accesso a ChatGPT, una chiave Google o una chiave Deepgram. Senza nessuno di questi servizi, la nota vocale resta «Audio inviato».

Con IA inclusa, le note vocali vengono inviate a Microsoft Azure OpenAI per essere trascritte, proprio come il testo dei messaggi. Vengono conteggiate nell’utilizzo mensile, fino a un quarto del totale. Le richieste possono essere elaborate anche fuori dall’UE.

Sono supportate note vocali fino a 10 minuti e 3 MB, con un limite di 200 al giorno. Vengono elaborate solo quelle che arrivano dopo l’attivazione. Se disattivi uno dei due interruttori, le foto e le note vocali ancora in attesa vengono eliminate, anche se poi riattivi la funzione. Un codice monouso contenuto in una nota vocale viene ignorato.

## Cosa può inviare

Puoi inviare un testo o un file fino a 18 MB, con una didascalia facoltativa, in una chat esistente. Prima di inviare da un’attività, puoi aprire il file dalla bozza.

Quando scrivi nella conversazione, il messaggio viene inviato senza citazione. La bozza di un’attività cita il messaggio originale solo se nel frattempo un’altra persona ha scritto nella stessa chat. In quel caso, la bozza mostra **Come risposta**.

Nella Posta in arrivo, premi **Invia** per iniziare la risposta. WhatsApp può inviare il messaggio mentre la tua Machine legge quelli nuovi. L’ora della risposta viene mostrata quando WhatsApp ne conferma l’invio.

Per menzionare qualcuno in un gruppo, digita **@** e seleziona una persona dall’elenco dei membri, oppure continua a scrivere per restringere i risultati. Usa i tasti freccia e Invio o Tab, oppure tocca un nome. Il nome viene evidenziato nel messaggio; Backspace lo rimuove per intero. Quando invii il messaggio, la persona riceve una vera menzione, proprio come se l’avessi fatta dal telefono. Anche le bozze scritte dalla tua Machine menzionano i membri allo stesso modo.

L’elenco mostra i membri del gruppo che WhatsApp segnala sulla tua Machine. Se due membri hanno lo stesso nome, non viene mostrato nessuno dei due. Una menzione nella didascalia di un file viene inviata come testo normale.

Se un’attività arriva via email ma comunichi con quella persona su WhatsApp, dillo nella chat dell’attività. La tua Machine trova la chat esistente con quella persona e passa la bozza a WhatsApp, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

WhatsApp non offre un modo ufficiale per farlo. Leggere i messaggi e inviare ogni tanto una risposta che hai approvato difficilmente crea problemi. Gli invii massivi o automatici, invece, possono far bloccare un account.

Passa il cursore su un messaggio o tienilo premuto per reagire dal tuo WhatsApp collegato. Seleziona di nuovo la stessa emoji per rimuoverla, oppure scegline un’altra per sostituirla.

## Collega WhatsApp

Su una Machine ospitata:

1. Nella dashboard, apri **Connessioni**, poi **Chat** e seleziona WhatsApp.
2. Premi **Mostra il codice QR**.
3. Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, Collega un dispositivo e scansiona il codice QR.
4. WhatsApp risulterà collegato entro un minuto. La cronologia delle chat continuerà ad arrivare e la scheda conterà i messaggi man mano che vengono sincronizzati.
   Se la connessione richiede troppo tempo, dopo qualche minuto verrà mostrato un avviso. Premi **Riprova** per riprendere da dove si era interrotta.

Stai configurando WhatsApp sul telefono e non hai un secondo schermo da scansionare? Apri **Sei sul telefono? Collega con un codice**, inserisci il tuo numero e premi **Ricevi un codice**. WhatsApp ti chiederà quel codice.

Sul tuo computer: apri **Connessioni**, poi **Chat**, seleziona WhatsApp, inserisci il numero di telefono con il prefisso internazionale e premi **Collega**. Apparirà un codice. Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, Collega un dispositivo, poi **Collega con il numero di telefono** e inserisci il codice.

Oppure esegui `assistant connect whatsapp` e scansiona il codice mostrato nel terminale. La prima volta ti verrà proposto di installare il connettore WhatsApp, una build fissata e verificata con il relativo checksum ([sorgente](https://github.com/Salesflare/wacli)).

In Dispositivi collegati, apparirà come The Machine. Una Machine collegata in precedenza manterrà il vecchio nome finché non la collegherai di nuovo.

Se WhatsApp disconnette la tua Machine, nella scheda appare **WhatsApp ha scollegato questa Machine**. Premi **Riconnetti** e collegala di nuovo: inserisci il tuo numero di telefono, poi il codice mostrato in WhatsApp, in Dispositivi collegati, **Collega con il numero di telefono**. Verrà collegata nello stesso modo di prima, quindi le chat resteranno al loro posto. Se hai configurato un tuo servizio per mantenere WhatsApp sincronizzato, il servizio si sospende durante il collegamento e riparte al termine.

Se WhatsApp tarda a rispondere, la configurazione ti avviserà. Dopo un minuto, premi **Riprova** per ricevere un nuovo codice.

## Immagini

La sincronizzazione di WhatsApp cerca le immagini delle persone nel tuo Graph e dei gruppi attivi, fino a un massimo complessivo di 50 al giorno. Le immagini restano sulla tua Machine. La Posta in arrivo, l’intestazione della conversazione e le informazioni sulla conversazione mostrano l’immagine del gruppo, se WhatsApp te la rende disponibile. Altrimenti mostrano le iniziali del gruppo. Non viene inviato nulla alla persona o al gruppo.

Se una persona nasconde la propria immagine a chi non ha salvato, vengono mostrate le iniziali finché non salva il tuo numero. Se continuate a scrivervi, l’immagine viene cercata di nuovo ogni pochi giorni.

## Rimuovi WhatsApp

- Su una Machine ospitata: premi **Rimuovi** accanto a WhatsApp nella pagina di configurazione. La tua Machine si scollega ed elimina i dati conservati per WhatsApp.
- Sul tuo computer: apri **Connessioni**, seleziona WhatsApp, poi **Dettagli** e **Disconnetti**. Poi scollega WhatsApp anche dal telefono.

## Scollega WhatsApp

Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, tocca la tua Machine e disconnettila.
