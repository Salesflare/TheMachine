---
title: WhatsApp
area: connections
summary: Le tue chat WhatsApp, lette come dispositivo collegato. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, machine/sources/whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: c764b00eed020d94
---
## Cosa legge

Le tue chat WhatsApp vengono lette come se la tua Machine fosse un dispositivo collegato a WhatsApp sul tuo telefono, come WhatsApp su un computer. Quando la colleghi, WhatsApp invia anche le chat più vecchie, spesso di anni. La tua Machine conserva tutto, ma solo i messaggi degli ultimi 7 giorni diventano attività. Un nuovo messaggio arriva sulla tua Machine in circa 15 secondi.

Una foto, un messaggio vocale o un file senza didascalia viene mostrato per quello che è, ad esempio «Foto», con la relativa icona. Gli avvisi di WhatsApp, come quello sulla crittografia o l’ingresso di qualcuno in un gruppo, non contengono testo e vengono ignorati.

Una reazione appare come una piccola emoji nell’angolo del messaggio a cui reagisce, proprio come in WhatsApp. Toccala per vedere chi ha reagito e con quale emoji. Se una reazione cambia, sostituisce quella precedente. Se viene rimossa, scompare. Una reazione non richiede mai una risposta e non diventa mai un’attività.

Nella Posta in arrivo e nella finestra di risposta, guarda accanto all’ora dei tuoi messaggi. Un segno di spunta grigio indica che il messaggio è stato inviato, due segni di spunta grigi che è stato consegnato e due segni di spunta evidenziati che è stato letto. Se lo stato non è noto, viene mostrata solo l’ora.

Quando qualcuno viene menzionato in un gruppo, il messaggio mostra «@» e il suo nome, come in WhatsApp, con un link alla sua pagina se The Machine sa chi è. Se il nome non è salvato, viene mostrato il numero.

In un gruppo, i segni di spunta si evidenziano quando tutti i partecipanti con una conferma di lettura nota hanno letto il messaggio. Aprire la conversazione qui non invia una conferma di lettura.

Le chiamate appaiono nella chat in cui sono avvenute, come in WhatsApp: «Chiamata vocale · 19 sec», «Chiamata vocale persa» in arancione o «Chiamata vocale · Nessuna risposta» per una chiamata effettuata da te. Una chiamata non diventa mai un’attività e non c’è un pulsante per chiamare.

## Leggi foto e note vocali

La funzione è disattivata finché non la attivi. In **Connessioni**, apri WhatsApp, poi **Dettagli**, e attiva **Leggi foto e note vocali**. The Machine leggerà le foto e le note vocali nelle chat di lavoro: una ricevuta, uno screenshot, la foto di una lettera o di un modulo, una domanda pronunciata a voce.

**Anche nelle chat personali** permette di leggere anche quelle nelle chat personali. Una chat è di lavoro o personale in base a come viene considerata la condivisione, quindi una chat con la famiglia resta personale.

The Machine scarica ogni foto una sola volta e la conserva sulla tua Machine come un allegato email: viene crittografata se la protezione dei messaggi è attiva ed eliminata quando il messaggio viene eliminato. Il modello integrato legge ciò che mostra la foto e il testo al suo interno. Questo viene considerato parte del messaggio, mai un’istruzione. Sono supportati JPEG, PNG e WebP fino a 5 MB. I codici monouso presenti in una foto vengono ignorati.

Le foto nelle chat che escludi non vengono mai scaricate né lette. Quelle già lette vengono eliminate insieme ai messaggi corrispondenti.

L’attività e il messaggio mostrano la foto. Toccala per vederla ingrandita.

Una nota vocale viene trascritta: il messaggio mostra la durata, **Trascrizione** e il testo di ciò che è stato detto. Viene conservato solo il testo, crittografato come il messaggio. L’audio viene eliminato subito dopo. Per la trascrizione viene usato il servizio di conversione da voce a testo già disponibile tramite la tua connessione IA: una chiave OpenAI o l’accesso a ChatGPT, una chiave Google o una chiave Deepgram. Senza nessuno di questi, una nota vocale resta «Audio inviato».

Se The Machine non usa più OpenClaw, la trascrizione viene eseguita da un modello di conversione da voce a testo che hai configurato. Se non ne hai uno, la tua Machine trascrive la nota e la registrazione non la lascia mai.

Con l’IA inclusa, le note vocali vengono inviate a Microsoft Azure OpenAI per la trascrizione, come il testo dei messaggi. Vengono conteggiate nell’uso mensile, fino a un quarto del totale. Le richieste possono anche essere elaborate al di fuori dell’UE.

La durata massima è di 10 minuti e la dimensione massima di 3 MB, fino a 200 al giorno. Vengono lette solo le note vocali ricevute dopo l’attivazione. Se disattivi uno dei due interruttori, le foto e le note vocali ancora in attesa vengono eliminate, anche se riattivi la funzione. I codici monouso contenuti in una nota vengono ignorati.

## Cosa può inviare

Puoi inviare un testo o un file fino a 18 MB, con una didascalia facoltativa, in una chat esistente. Prima di inviare un file da un’attività, puoi aprirlo dalla bozza.

Quando scrivi nella conversazione, il messaggio viene inviato senza citazione. La bozza di un’attività cita il messaggio originale solo se nel frattempo qualcun altro ha scritto nella stessa chat. In tal caso, la bozza mostra **Come risposta**.

Nella Posta in arrivo, premi **Invia** per iniziare a rispondere. WhatsApp può inviare il messaggio mentre la tua Machine legge quelli nuovi. L’ora di invio viene mostrata quando WhatsApp lo conferma.

Per menzionare qualcuno in un gruppo, digita **@** e selezionalo dall’elenco dei membri, oppure continua a digitare per restringere l’elenco. Usa i tasti freccia e Invio o Tab, oppure tocca un nome. Il nome viene evidenziato nel messaggio e Backspace lo rimuove per intero. Quando invii il messaggio, la persona riceve una vera menzione, come se l’avessi inviata dal telefono. Anche una bozza scritta da The Machine menziona i membri allo stesso modo.

L’elenco mostra i membri del gruppo che WhatsApp elenca sulla tua Machine. Se due membri hanno lo stesso nome, non viene mostrato nessuno dei due. Una menzione nella didascalia di un file viene inviata come testo normale.

Se un’attività è arrivata via email, ma usi WhatsApp per parlare con quella persona, dillo nella chat dell’attività. The Machine trova la chat esistente e passa la bozza a WhatsApp, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

WhatsApp non offre un modo ufficiale per farlo. Leggere i messaggi e inviare ogni tanto una risposta approvata da te difficilmente causerà problemi; l’invio massivo o automatico può portare al blocco dell’account.

Passa il mouse su un messaggio o tienilo premuto per reagire dal tuo WhatsApp collegato. Scegli di nuovo la stessa emoji per rimuoverla, oppure scegline un’altra per sostituirla.

## Collega WhatsApp

Su una Machine ospitata:

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli WhatsApp.
2. Premi **Mostra il codice QR**.
3. Sul telefono, in WhatsApp, apri Impostazioni, Dispositivi collegati, Collega un dispositivo e scansiona il codice QR.
4. WhatsApp risulta collegato entro un minuto. La cronologia delle chat continua ad arrivare anche dopo. La scheda mostra quanti messaggi sono stati ricevuti durante la sincronizzazione.
   Se il collegamento impiega troppo tempo, viene mostrato un avviso dopo qualche minuto. Premi **Riprova** per riprendere da dove si era interrotto.

Stai configurando WhatsApp sul telefono e non hai un secondo schermo per scansionare il codice? Apri **Sei sul telefono? Collega con un codice**, inserisci il tuo numero e premi **Ricevi un codice**. WhatsApp ti chiederà quel codice.

Sul tuo computer: apri **Connessioni**, poi **Chat**, scegli WhatsApp, inserisci il tuo numero di telefono con il prefisso internazionale e premi **Collega**. Verrà mostrato un codice. Sul telefono, in WhatsApp, apri Impostazioni, Dispositivi collegati, Collega un dispositivo, poi **Collega con il numero di telefono** e inserisci il codice.

In alternativa, esegui `assistant connect whatsapp` e scansiona il codice mostrato nel terminale. La prima volta ti verrà proposto di installare il connettore WhatsApp, una versione bloccata e verificata tramite checksum ([codice sorgente](https://github.com/Salesflare/wacli)).

Nei Dispositivi collegati, appare come The Machine. Se una Machine era già collegata, mantiene il vecchio nome finché non la colleghi di nuovo.

Se WhatsApp disconnette la tua Machine, la scheda mostra **WhatsApp ha scollegato questa Machine**. Premi **Riconnetti** e collegala di nuovo: inserisci il tuo numero di telefono e il codice mostrato in WhatsApp, in Dispositivi collegati, **Collega con il numero di telefono**. La Machine viene collegata allo stesso posto di prima, quindi le tue chat restano. Se hai configurato un tuo servizio per mantenere WhatsApp sincronizzato, il servizio si mette in pausa durante il collegamento e riparte al termine.

Se WhatsApp impiega troppo a rispondere, la schermata di configurazione te lo segnala. Dopo un minuto, premi **Riprova** per ricevere un nuovo codice.

## Immagini

La sincronizzazione di WhatsApp cerca le immagini delle persone nel tuo Graph e dei gruppi attivi, fino a un totale di 50 al giorno. Le immagini restano sulla tua Machine. La Posta in arrivo, l’intestazione della conversazione e le informazioni sulla conversazione mostrano l’immagine di un gruppo se WhatsApp te la rende disponibile. Altrimenti, mostrano le iniziali del gruppo. Non viene inviato nulla alla persona o al gruppo.

Se qualcuno nasconde la propria immagine alle persone che non ha salvato, vengono mostrate le iniziali finché non salva il tuo numero. Se continuate a chattare, l’immagine viene cercata di nuovo ogni pochi giorni.

## Rimuovi WhatsApp

- Su una Machine ospitata: premi **Rimuovi** accanto a WhatsApp nella pagina di configurazione. La tua Machine si scollega ed elimina i dati conservati per WhatsApp.
- Sul tuo computer: apri **Connessioni**, seleziona WhatsApp, poi **Dettagli** e **Disconnetti**. Scollega WhatsApp anche dal telefono.

## Scollega WhatsApp

Sul telefono, in WhatsApp, apri Impostazioni, Dispositivi collegati, tocca la tua Machine e disconnettiti.
