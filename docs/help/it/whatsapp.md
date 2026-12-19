---
title: WhatsApp
area: connections
summary: Le tue chat di WhatsApp, lette come dispositivo collegato. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: a9979fb740bab47f
---
## Cosa legge

Le tue chat di WhatsApp, come dispositivo collegato a WhatsApp sul tuo telefono, proprio come WhatsApp sul computer. Quando lo colleghi, WhatsApp invia anche le chat meno recenti, spesso di anni. La tua Machine conserva tutto, ma solo i messaggi degli ultimi 7 giorni diventano attività. Un nuovo messaggio arriva alla tua Machine in circa 15 secondi.

Una foto, un messaggio vocale o un file senza didascalia viene mostrato per quello che è, per esempio «Foto», con la relativa icona. Gli avvisi di WhatsApp, come quello sulla crittografia o l’ingresso di qualcuno in un gruppo, non contengono testo e vengono ignorati.

Una reazione appare come una piccola emoji nell’angolo del messaggio a cui reagisce, proprio come in WhatsApp. Toccala per vedere chi ha reagito e con quale emoji. Se una reazione cambia, quella precedente viene sostituita. Se viene rimossa, scompare. Una reazione non richiede mai una risposta e non diventa mai un’attività.

Nella Posta in arrivo e nella finestra di risposta, guarda accanto all’ora dei tuoi messaggi. Un segno di spunta grigio significa che il messaggio è stato inviato, due segni di spunta grigi che è stato consegnato e due segni di spunta evidenziati che è stato letto. Se lo stato non è disponibile, viene mostrata solo l’ora.

Quando qualcuno viene menzionato in un gruppo, il messaggio mostra «@» e il suo nome, proprio come in WhatsApp, e rimanda alla sua pagina se The Machine sa chi è. Se non c’è un nome salvato, viene mostrato il numero.

In un gruppo, i segni di spunta si evidenziano quando tutti quelli di cui è noto lo stato di lettura hanno letto il messaggio. Aprire la conversazione qui non invia una conferma di lettura.

Le chiamate compaiono nella chat in cui sono avvenute, proprio come in WhatsApp: «Chiamata vocale · 19 sec», «Chiamata vocale persa» in arancione oppure «Chiamata vocale · Nessuna risposta» per una chiamata che hai fatto. Una chiamata non diventa mai un’attività e non c’è un pulsante per chiamare.

## Leggere foto e note vocali

Questa funzione è disattivata finché non la attivi. In **Connessioni**, apri WhatsApp, poi **Dettagli**, e attiva **Leggi foto e note vocali**. The Machine leggerà le foto e le note vocali nelle chat di lavoro: una ricevuta, uno screenshot, la foto di una lettera o di un modulo, una domanda pronunciata.

**Anche nelle chat personali** legge anche quelle nelle tue chat personali. Una chat è di lavoro o personale in base a come viene considerata dalla condivisione, quindi una chat con la famiglia resta personale.

The Machine scarica ogni foto una sola volta e la conserva sulla tua Machine come un allegato email: con crittografia quando la protezione dei messaggi è attiva, ed eliminata quando viene eliminato il messaggio. Il suo modello legge ciò che mostra la foto e il testo al suo interno. Questo viene considerato parte del messaggio, mai come istruzioni. JPEG, PNG e WebP fino a 5 MB. Un codice monouso presente in una foto viene ignorato.

Le foto nelle chat che escludi non vengono mai scaricate né lette. Quelle già lette vengono eliminate insieme ai relativi messaggi.

L’attività e il messaggio mostrano la foto. Toccala per vederla ingrandita.

Una nota vocale viene trascritta e viene conservato solo il testo, con la stessa crittografia del messaggio. L’audio viene eliminato subito dopo. Viene usata la funzione di trascrizione vocale che hai già con la tua connessione IA: una chiave OpenAI o l’accesso a ChatGPT, una chiave Google o una chiave Deepgram. Se non ne hai una, la nota vocale resta «Audio inviato».

Fino a 10 minuti e 3 MB, 200 al giorno. Vengono elaborate solo le note vocali ricevute dopo l’attivazione. Se disattivi uno dei due interruttori, le foto e le note vocali ancora in attesa vengono eliminate, anche se riattivi la funzione. Un codice monouso presente in una nota viene ignorato.

## Cosa può inviare

Invia un testo o un file fino a 18 MB, con una didascalia facoltativa, in una chat esistente. Prima di inviare da un’attività, puoi aprire il file dalla bozza.

Quando scrivi nella conversazione, il messaggio viene inviato senza citazione. Una bozza di attività cita il messaggio originale solo se qualcuno ha scritto nella stessa chat da allora. In quel caso, la bozza mostra **Come risposta**.

Nella Posta in arrivo, premi **Invia** per avviare la risposta. WhatsApp può inviare il messaggio mentre la tua Machine legge i nuovi messaggi. L’ora della risposta appare quando WhatsApp ne conferma l’invio.

Per menzionare qualcuno in un gruppo, digita **@** e sceglilo dall’elenco dei membri del gruppo, oppure continua a digitare per restringere l’elenco. Usa i tasti freccia e Invio o Tab, oppure tocca un nome. Il nome viene evidenziato nel messaggio e Backspace lo rimuove per intero. Quando invii il messaggio, la persona riceve una vera menzione, come se l’avessi fatta dal telefono. Anche una bozza scritta da The Machine menziona i membri nello stesso modo.

L’elenco mostra i membri del gruppo che WhatsApp rende visibili sulla tua Machine. Se due membri hanno lo stesso nome, non viene mostrato nessuno dei due. Una menzione nella didascalia di un file viene inviata come testo normale.

Se un’attività è arrivata via email ma parli con quella persona su WhatsApp, dillo nella chat dell’attività. The Machine trova la chat esistente con quella persona e passa la bozza a WhatsApp, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

WhatsApp non offre un modo ufficiale per farlo. Leggere i messaggi e inviare ogni tanto una risposta che hai approvato difficilmente causerà problemi; l’invio massivo o automatico può portare al blocco dell’account.

Passa il cursore su un messaggio o tienilo premuto per reagire dal tuo WhatsApp collegato. Scegli di nuovo la stessa emoji per rimuoverla oppure scegline un’altra per sostituirla.

## Collegare WhatsApp

Su una Machine ospitata:

1. Nella dashboard, apri **Connessioni**, poi **Chat**, e scegli WhatsApp.
2. Premi **Mostra il codice QR**.
3. Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, Collega un dispositivo e scansiona il codice QR.
4. WhatsApp risulta collegato entro un minuto. La cronologia delle chat continua ad arrivare anche dopo, e la scheda ne mostra il conteggio durante la sincronizzazione.
   Se il collegamento richiede troppo tempo, dopo qualche minuto viene indicato. Premi **Riprova** per riprendere da dove si era interrotto.

Stai configurando tutto dal telefono e non hai un secondo schermo da cui scansionare il codice? Apri **Sei sul telefono? Collega con un codice**, inserisci il tuo numero e premi **Ricevi un codice**. WhatsApp ti chiederà quel codice.

Sul tuo computer: apri **Connessioni**, poi **Chat**, scegli WhatsApp, inserisci il tuo numero di telefono con il prefisso internazionale e premi **Collega**. Verrà mostrato un codice. Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, Collega un dispositivo, poi **Collega con il numero di telefono**, e inserisci il codice.

Oppure esegui `assistant connect whatsapp` e scansiona il codice mostrato nel terminale. La prima volta, ti verrà proposto di installare il connettore WhatsApp, una build fissata e verificata con il relativo checksum ([codice sorgente](https://github.com/Salesflare/wacli)).

In Dispositivi collegati, appare come The Machine. Una Machine collegata in precedenza mantiene lì il vecchio nome finché non la colleghi di nuovo.

Se WhatsApp disconnette la tua Machine, la sua scheda mostra **WhatsApp ha scollegato questa Machine**. Premi **Riconnetti** e collegala di nuovo: inserisci il tuo numero di telefono e il codice mostrato in WhatsApp, in Dispositivi collegati, **Collega con il numero di telefono**. Si collega allo stesso account di prima, quindi le tue chat restano disponibili. Se hai configurato un tuo servizio per mantenere WhatsApp sincronizzato, la sincronizzazione si interrompe mentre lo colleghi e riparte al termine.

Se WhatsApp tarda a rispondere, la procedura di configurazione te lo segnala. Premi **Riprova** dopo un minuto per ricevere un nuovo codice.

## Immagini

La sincronizzazione di WhatsApp cerca le immagini delle persone nel tuo Graph e dei gruppi attivi, fino a un totale di 50 al giorno. Le immagini restano sulla tua Machine. La Posta in arrivo, l’intestazione della conversazione e le informazioni sulla conversazione mostrano l’immagine di un gruppo, se WhatsApp te la rende disponibile. Altrimenti, mostrano le iniziali del gruppo. Non viene inviato nulla alla persona o al gruppo.

Chi nasconde la propria immagine a chi non ha salvato tra i contatti viene mostrato con le iniziali finché non salva il tuo numero. Finché continuate a chattare, la sua immagine viene cercata di nuovo ogni pochi giorni.

## Rimuovere WhatsApp

- Su una Machine ospitata: premi **Rimuovi** accanto a WhatsApp nella pagina di configurazione. La tua Machine si scollega ed elimina i dati conservati per WhatsApp.
- Sul tuo computer: apri **Connessioni**, scegli WhatsApp, poi **Dettagli** e infine **Disconnetti**. Poi scollega WhatsApp anche dal telefono.

## Scollegare WhatsApp

Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, tocca la tua Machine e disconnettila.
