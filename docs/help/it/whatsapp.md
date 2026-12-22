---
title: WhatsApp
area: connections
summary: Le tue chat di WhatsApp, lette come dispositivo collegato. Le risposte partono solo dopo la tua approvazione.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 0bc7c678d1cfc802
---
## Cosa legge

Le tue chat di WhatsApp, come dispositivo collegato a WhatsApp sul tuo telefono, proprio come WhatsApp su un computer. Quando lo colleghi, WhatsApp invia anche le chat più vecchie, spesso con messaggi di anni fa. La tua Machine conserva tutto, ma solo i messaggi degli ultimi 7 giorni diventano attività. Un nuovo messaggio arriva sulla tua Machine in circa 15 secondi.

Una foto, un messaggio vocale o un file senza didascalia appare per quello che è, per esempio «Foto», con la sua icona. Le notifiche di WhatsApp, come quella sulla crittografia o sull’ingresso di una persona in un gruppo, non hanno testo e vengono ignorate.

Una reazione appare come una piccola emoji nell’angolo del messaggio a cui reagisce, proprio come in WhatsApp. Toccala per vedere chi ha reagito e con quale emoji. Se una reazione cambia, quella vecchia viene sostituita; se viene rimossa, scompare. Una reazione non richiede mai una risposta e non diventa mai un’attività.

Nella Posta in arrivo e nella finestra di risposta, guarda accanto all’ora dei tuoi messaggi. Una spunta grigia significa che il messaggio è stato inviato, due spunte grigie che è stato consegnato e due spunte evidenziate che è stato letto. Se lo stato non è noto, viene mostrata solo l’ora.

Quando qualcuno viene menzionato in un gruppo, il messaggio mostra «@» e il suo nome, proprio come in WhatsApp, e include un link alla sua pagina se The Machine lo riconosce. Se il nome non è salvato, viene mostrato il suo numero.

In un gruppo, le spunte si evidenziano quando tutte le persone di cui è noto lo stato di lettura hanno letto il messaggio. Aprire la conversazione qui non invia una conferma di lettura.

Le chiamate appaiono nella chat in cui sono avvenute, proprio come in WhatsApp: «Chiamata vocale · 19 sec», «Chiamata vocale persa» in arancione oppure «Chiamata vocale · Nessuna risposta» per una chiamata che hai fatto. Una chiamata non diventa mai un’attività e non c’è un pulsante per chiamare.

## Leggere foto e note vocali

La funzione è disattivata finché non la attivi. In **Connessioni**, apri WhatsApp, poi **Dettagli**, e attiva **Leggi foto e note vocali**. The Machine leggerà le foto e le note vocali nelle chat di lavoro: una ricevuta, uno screenshot, la foto di una lettera o di un modulo, una domanda a voce.

**Anche nelle chat personali** permette di leggere le foto e le note vocali anche nelle chat personali. Una chat è di lavoro o personale in base alle impostazioni di condivisione, quindi una chat con la famiglia resta personale.

The Machine scarica ogni foto una sola volta e la conserva sulla tua Machine come un allegato email: crittografata se la protezione dei messaggi è attiva ed eliminata quando viene eliminato il messaggio. Un suo modello legge cosa mostra la foto e il testo che contiene. Questi contenuti sono considerati parte del messaggio, mai istruzioni. JPEG, PNG e WebP fino a 5 MB. Un codice monouso in una foto viene ignorato.

Le foto nelle chat che escludi non vengono mai scaricate né lette. Quelle già lette vengono eliminate insieme ai loro messaggi.

L’attività e il messaggio mostrano la foto. Toccala per ingrandirla.

Una nota vocale viene trascritta e viene conservato solo il testo, crittografato come il messaggio. L’audio viene eliminato subito dopo. Per trascriverla, viene usato il servizio di sintesi vocale già disponibile nella tua connessione IA: una chiave OpenAI o un accesso a ChatGPT, una chiave Google o una chiave Deepgram. Se non ne hai uno, la nota vocale resta «Audio inviato».

La nota può durare fino a 10 minuti e pesare fino a 3 MB. Puoi elaborarne 200 al giorno, ma solo se è arrivata dopo aver attivato la funzione. Se disattivi uno dei due interruttori, le foto e le note vocali ancora in attesa vengono eliminate, anche se riattivi la funzione. Un codice monouso in una nota vocale viene ignorato.

## Cosa può inviare

Invia un testo o un file fino a 18 MB, con una didascalia facoltativa, in una chat esistente. Prima di inviare da un’attività, puoi aprire il file dalla bozza.

Quando scrivi nella conversazione, il messaggio viene inviato senza citazione. La bozza di un’attività cita il messaggio originale solo se, nel frattempo, qualcun altro ha scritto nella stessa chat. In quel caso, la bozza mostra **Come risposta**.

Nella Posta in arrivo, premi **Invia** per iniziare a rispondere. WhatsApp può inviare il messaggio mentre la tua Machine legge quelli nuovi. L’ora di invio appare quando WhatsApp lo conferma.

Per menzionare qualcuno in un gruppo, digita **@** e seleziona una persona dall’elenco dei membri, oppure continua a digitare per restringere la ricerca. Usa i tasti freccia e Invio o Tab, oppure tocca un nome. Il nome viene evidenziato nel messaggio e Backspace lo rimuove per intero. Quando invii il messaggio, la persona riceve una vera menzione, come se l’avessi inviata dal telefono. Anche le bozze scritte da The Machine menzionano i membri allo stesso modo.

L’elenco mostra i membri del gruppo che WhatsApp visualizza sulla tua Machine. Se due membri hanno lo stesso nome, non viene mostrato nessuno dei due. Una menzione nella didascalia di un file viene inviata come testo normale.

Se un’attività è arrivata via email ma usi WhatsApp per parlare con quella persona, dillo nella chat dell’attività. The Machine trova la chat esistente con quella persona e passa la bozza a WhatsApp, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

WhatsApp non offre un modo ufficiale per farlo. Leggere i messaggi e inviare ogni tanto una risposta che hai approvato difficilmente crea problemi; l’invio massivo o automatizzato può far bloccare un account.

Passa il puntatore su un messaggio o tienilo premuto per reagire con il tuo WhatsApp collegato. Seleziona di nuovo la stessa emoji per rimuoverla oppure scegline un’altra per sostituirla.

## Collegarlo

Su una Machine ospitata:

1. Nella dashboard, apri **Connessioni**, poi **Chat**, e seleziona WhatsApp.
2. Premi **Mostra il codice QR**.
3. Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, Collega un dispositivo e scansiona il codice QR.
4. WhatsApp risulta collegato entro un minuto. La cronologia delle chat continua a caricarsi anche dopo; la scheda mostra il numero di messaggi man mano che arrivano.
   Se il collegamento impiega troppo tempo, te lo segnala dopo qualche minuto. Premi **Riprova** per riprendere da dove si era interrotto.

Stai configurando WhatsApp sul telefono e non hai un secondo schermo da cui scansionare il codice? Apri **Sei sul telefono? Collega con un codice**, inserisci il tuo numero e premi **Ricevi un codice**. WhatsApp ti chiederà quel codice.

Sul tuo computer: apri **Connessioni**, poi **Chat**, seleziona WhatsApp, inserisci il tuo numero di telefono con il prefisso internazionale e premi **Collega**. Apparirà un codice. Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, Collega un dispositivo, poi **Collega invece con il numero di telefono** e inserisci il codice.

Oppure esegui `assistant connect whatsapp` e scansiona il codice mostrato nel terminale. Al primo avvio, ti verrà proposto di installare il connettore WhatsApp, una versione fissata e verificata con il relativo checksum ([codice sorgente](https://github.com/Salesflare/wacli)).

In Dispositivi collegati, appare come The Machine. Una Machine collegata in precedenza mantiene il suo vecchio nome finché non la colleghi di nuovo.

Se WhatsApp disconnette la tua Machine, la sua scheda mostra **WhatsApp ha scollegato questa Machine**. Premi **Riconnetti** e collegala di nuovo: inserisci il tuo numero di telefono e il codice mostrato in WhatsApp, in Dispositivi collegati, **Collega invece con il numero di telefono**. Verrà collegata nello stesso posto di prima, quindi le tue chat resteranno al loro posto. Se hai configurato un tuo servizio per mantenere WhatsApp sincronizzato, verrà messo in pausa durante il collegamento e riprenderà al termine.

Se WhatsApp impiega troppo a rispondere, la configurazione te lo segnala. Premi **Riprova** dopo un minuto per ricevere un nuovo codice.

## Immagini

La sincronizzazione di WhatsApp cerca le immagini delle persone nel tuo Graph e dei gruppi attivi, fino a un massimo totale di 50 al giorno. Le immagini restano sulla tua Machine. La Posta in arrivo, l’intestazione della conversazione e le informazioni sulla conversazione mostrano l’immagine di un gruppo se WhatsApp te la rende disponibile. Altrimenti, mostrano le iniziali del gruppo. Non viene inviato nulla alla persona o al gruppo.

Se una persona nasconde la propria immagine a chi non ha salvato nei contatti, vedrai le sue iniziali finché non salva il tuo numero. Se continuate a chattare, l’immagine viene cercata di nuovo ogni pochi giorni.

## Rimuoverlo

- Su una Machine ospitata: premi **Rimuovi** accanto a WhatsApp nella pagina di configurazione. La tua Machine si scollega ed elimina i dati conservati per WhatsApp.
- Sul tuo computer: apri **Connessioni**, seleziona WhatsApp, poi **Dettagli** e infine **Disconnetti**. Scollega WhatsApp anche dal telefono.

## Scollegarlo in WhatsApp

Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, tocca la tua Machine e disconnettila.
