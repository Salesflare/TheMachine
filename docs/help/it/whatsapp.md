---
title: WhatsApp
area: connections
summary: Le tue chat di WhatsApp, lette come dispositivo collegato. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, machine/sources/whatsapp_images.py, machine/sources/whatsapp_hd.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 8549be5d91b5a0dc
---
## Cosa legge

Le tue chat di WhatsApp, come dispositivo collegato a WhatsApp sul tuo telefono, proprio come WhatsApp su un computer. Quando lo colleghi, WhatsApp invia anche le chat più vecchie, spesso di anni. La tua Machine conserva tutto, ma solo i messaggi degli ultimi 7 giorni diventano attività. Un nuovo messaggio arriva sulla tua Machine entro circa 15 secondi.

Una foto, un messaggio vocale o un file senza didascalia viene mostrato per quello che è, ad esempio come "Foto", con la relativa icona. Le notifiche di WhatsApp, come quella sulla crittografia o sull'ingresso di una persona in un gruppo, non hanno testo e vengono ignorate.

Una foto o un video inviato in HD conta come un solo messaggio, proprio come in WhatsApp, e le foto vengono mostrate nella versione più nitida. Una vecchia foto HD può comunque comparire due volte. Dopo averle visualizzate entrambe, la volta successiva che apri la chat compariranno come una sola.

Una reazione appare come una piccola emoji nell'angolo del messaggio a cui si riferisce, proprio come in WhatsApp. Toccala per vedere chi ha reagito e con quale emoji. Se una reazione cambia, sostituisce quella precedente; se viene rimossa, scompare. Una reazione non richiede mai una risposta e non diventa mai un'attività.

Nella Posta in arrivo e nella finestra di risposta, guarda accanto all'ora dei tuoi messaggi. Un segno di spunta grigio indica che il messaggio è stato inviato, due segni di spunta grigi che è stato consegnato e due segni di spunta evidenziati che è stato letto. Se lo stato non è noto, viene mostrata solo l'ora.

Quando qualcuno viene menzionato in un gruppo, il messaggio mostra "@" e il suo nome, proprio come in WhatsApp, e rimanda alla sua pagina se The Machine sa chi è. Se non hai salvato il suo nome, viene mostrato il suo numero.

In un gruppo, i segni di spunta si evidenziano quando tutte le persone di cui è noto lo stato di lettura hanno letto il messaggio. Aprire la conversazione qui non invia una conferma di lettura.

Le chiamate compaiono nella chat in cui sono avvenute, proprio come in WhatsApp: "Chiamata vocale · 19 sec", "Chiamata vocale persa" in arancione oppure "Chiamata vocale · Nessuna risposta" per una chiamata che hai fatto. Una chiamata non diventa mai un'attività e non è disponibile un pulsante per chiamare.

## Leggere foto e note vocali

La funzione è disattivata finché non la attivi. In **Connessioni**, apri WhatsApp, poi **Dettagli**, e attiva **Leggi foto e note vocali**. The Machine leggerà le foto e le note vocali nelle chat di lavoro: una ricevuta, uno screenshot, la foto di una lettera o di un modulo, una domanda pronunciata a voce.

**Anche nelle chat personali** legge anche quelle presenti nelle tue chat personali. Una chat è di lavoro o personale in base a come viene considerata per la condivisione, quindi una chat con la famiglia resta personale.

The Machine scarica ogni foto una sola volta e la conserva sulla tua Machine come allegato email: crittografata quando la protezione dei messaggi è attiva, ed eliminata quando viene eliminato il messaggio. Il modello di The Machine legge cosa mostra la foto e il testo che contiene. Questo viene considerato parte del messaggio, mai un'istruzione. Sono supportati i formati JPEG, PNG e WebP, fino a 5 MB. I codici monouso presenti nelle foto vengono ignorati.

Le foto nelle chat che escludi non vengono mai scaricate né lette. Quelle già lette vengono eliminate insieme ai relativi messaggi.

La foto viene mostrata nell'attività e nel messaggio. Toccala per vederla ingrandita.

Una nota vocale viene trascritta: nel messaggio ne vengono mostrati la durata, **Trascrizione** e il testo pronunciato. Viene conservato solo il testo, crittografato come il messaggio. L'audio viene eliminato subito dopo. La trascrizione usa il servizio di conversione da voce a testo già disponibile nella tua connessione IA: una chiave OpenAI o un accesso a ChatGPT, una chiave Google o una chiave Deepgram. Se non ne hai nessuno, la nota vocale resta "Audio inviato".

Se The Machine non usa più OpenClaw, la trascrizione viene eseguita da un modello di conversione da voce a testo che hai configurato. Se non ne hai uno, la tua Machine trascrive la nota autonomamente e la registrazione non la lascia mai.

Con Included AI, le tue note vocali vengono inviate a Microsoft Azure OpenAI per la trascrizione, proprio come il testo dei tuoi messaggi. Vengono conteggiate nell'uso mensile, fino a un quarto del totale. Le richieste possono anche essere elaborate al di fuori dell'UE.

Le note vocali possono durare fino a 10 minuti e pesare fino a 3 MB, con un limite di 200 al giorno. Vengono elaborate solo quelle ricevute dopo aver attivato la funzione. Se disattivi uno dei due interruttori, le foto e le note vocali ancora in attesa vengono eliminate, anche se riattivi la funzione. I codici monouso presenti nelle note vocali vengono ignorati.

## Cosa può inviare

Invia in una chat esistente un testo o un singolo file fino a 18 MB, con una didascalia facoltativa. Prima di inviare da un'attività, puoi aprire il file dalla bozza.

Quando scrivi nella conversazione, il messaggio viene inviato senza citazione. La bozza di un'attività cita il messaggio originale solo se qualcun altro ha scritto nella stessa chat dopo di esso. In tal caso, nella bozza compare **Come risposta**.

Nella Posta in arrivo, premi **Invia** per iniziare a rispondere. WhatsApp può inviare il messaggio mentre la tua Machine legge i nuovi messaggi. L'ora della risposta compare quando WhatsApp ne conferma l'invio.

Per menzionare qualcuno in un gruppo, digita **@** e selezionalo dall'elenco dei membri del gruppo, oppure continua a digitare per restringere l'elenco. Usa i tasti freccia e Invio o Tab, oppure tocca un nome. Il nome viene evidenziato nel messaggio e Backspace lo rimuove per intero. Quando invii il messaggio, la persona riceve una vera menzione, proprio come se l'avessi fatta dal telefono. Anche le bozze scritte da The Machine menzionano i membri allo stesso modo.

L'elenco mostra i membri del gruppo che WhatsApp rende disponibili sulla tua Machine. Se due membri hanno lo stesso nome, non viene mostrato nessuno dei due. Una menzione nella didascalia di un file viene inviata come testo normale.

Se un'attività è arrivata via email ma parli con quella persona su WhatsApp, dillo nella chat dell'attività. The Machine trova la chat esistente con quella persona e passa a WhatsApp, così puoi controllare e inviare la bozza. Non avvia mai una nuova chat.

WhatsApp non offre un modo ufficiale per farlo. Leggere i messaggi e inviare occasionalmente una risposta che hai approvato difficilmente causerà problemi; gli invii massivi o automatizzati possono portare al blocco dell'account.

Passa il cursore su un messaggio o tienilo premuto per reagire dal tuo WhatsApp collegato. Scegli di nuovo la stessa emoji per rimuoverla oppure scegline un'altra per sostituirla.

## Collegarlo

Su una Machine ospitata:

1. Nella dashboard, apri **Connessioni**, poi **Chat**, e seleziona WhatsApp.
2. Premi **Mostra il codice QR**.
3. Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, Collega un dispositivo e scansiona il codice QR.
4. WhatsApp risulta collegato entro un minuto. In seguito, la cronologia delle chat continua a essere importata e la scheda ne mostra il numero di messaggi mentre procede.
   Se la connessione impiega troppo tempo, compare un avviso dopo alcuni minuti. Premi **Riprova** per riprendere da dove si era interrotta.

Stai configurando tutto dal telefono e non hai un secondo schermo per scansionare il codice? Apri **Sei sul telefono? Collega con un codice**, inserisci il tuo numero e premi **Ricevi un codice**. WhatsApp ti chiederà di inserire quel codice.

Sul tuo computer: apri **Connessioni**, poi **Chat**, seleziona WhatsApp, inserisci il tuo numero di telefono con il prefisso internazionale e premi **Collega**. Comparirà un codice. Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, Collega un dispositivo, poi **Collega con il numero di telefono** e inserisci il codice.

Oppure esegui `assistant connect whatsapp` e scansiona il codice mostrato nel terminale. Al primo avvio, ti verrà proposto di installare il connettore WhatsApp, una build fissata e verificata tramite checksum ([codice sorgente](https://github.com/Salesflare/wacli)).

Nella sezione Dispositivi collegati, il dispositivo compare come The Machine. Una Machine collegata in precedenza mantiene il vecchio nome finché non la colleghi di nuovo.

Se WhatsApp scollega la tua Machine, sulla scheda compare **WhatsApp ha scollegato questa Machine**. Premi **Riconnetti** e collegala di nuovo: inserisci il tuo numero di telefono e poi il codice mostrato in WhatsApp, nella sezione Dispositivi collegati, alla voce **Collega con il numero di telefono**. Si collegherà nello stesso posto di prima, quindi le tue chat resteranno al loro posto. Se hai configurato un tuo servizio per mantenere WhatsApp sincronizzato, la sincronizzazione si mette in pausa mentre colleghi il dispositivo e riprende al termine.

Se WhatsApp impiega troppo tempo a rispondere, la schermata di configurazione te lo segnala. Dopo un minuto, premi **Riprova** per ricevere un nuovo codice.

## Immagini

La sincronizzazione di WhatsApp cerca le immagini delle persone nel tuo Graph e dei gruppi attivi, fino a un totale di 50 al giorno. Le immagini restano sulla tua Machine. La Posta in arrivo, l'intestazione della conversazione e le informazioni sulla conversazione mostrano l'immagine del gruppo, se WhatsApp te la rende disponibile. Altrimenti, mostrano le iniziali del gruppo. Non viene inviato nulla alla persona o al gruppo.

Se qualcuno nasconde la propria immagine alle persone che non ha salvato, vedrai le sue iniziali finché non salva il tuo numero. Se continuate a chattare, l'immagine viene cercata di nuovo ogni pochi giorni.

## Rimuoverlo

- Su una Machine ospitata: premi **Rimuovi** accanto a WhatsApp nella pagina di configurazione. La tua Machine si scollega ed elimina i dati conservati per WhatsApp.
- Sul tuo computer: apri **Connessioni**, seleziona WhatsApp, poi **Dettagli** e **Disconnetti**. Scollega WhatsApp anche dal telefono.

## Scollegarlo da WhatsApp

Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, tocca la tua Machine e disconnettiti.
