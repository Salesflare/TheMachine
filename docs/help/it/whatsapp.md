---
title: WhatsApp
area: connections
summary: Le tue chat WhatsApp, lette come dispositivo collegato. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: c08fc559f5da2b4a
---
## Cosa legge

Le tue chat WhatsApp, come dispositivo collegato al WhatsApp del tuo telefono, proprio come WhatsApp sul computer. Quando la colleghi, WhatsApp invia anche le chat più vecchie, a volte risalenti a diversi anni fa. La tua Machine conserva tutto, ma solo i messaggi degli ultimi 7 giorni diventano attività. Un nuovo messaggio arriva alla tua Machine in circa 15 secondi.

Una foto, un messaggio vocale o un file senza didascalia viene mostrato per quello che è, per esempio «Foto», con la relativa icona. Gli avvisi di WhatsApp, come quello sulla crittografia o sulla partecipazione di qualcuno a un gruppo, non hanno testo e vengono ignorati.

Una reazione viene mostrata come una piccola emoji nell’angolo del messaggio a cui reagisce, proprio come in WhatsApp. Toccala per vedere chi ha reagito e con quale emoji. Se una reazione cambia, sostituisce quella precedente; se viene ritirata, scompare. Una reazione non richiede mai una risposta e non diventa mai un’attività.

Nella Posta in arrivo e nella finestra di risposta, guarda accanto all’ora dei tuoi messaggi. Una spunta grigia significa che il messaggio è stato inviato, due spunte grigie che è stato consegnato e due spunte evidenziate che è stato letto. Se lo stato non è noto, viene mostrata solo l’ora.

Quando qualcuno viene menzionato in un gruppo, il messaggio mostra «@» e il suo nome, proprio come in WhatsApp, e rimanda alla sua pagina se The Machine lo conosce. Se non c’è un nome salvato, viene mostrato il numero.

In un gruppo, le spunte si evidenziano quando tutte le persone di cui è nota la conferma di lettura hanno letto il messaggio. Aprire la conversazione qui non invia una conferma di lettura.

Le chiamate vengono mostrate nella chat in cui sono avvenute, proprio come in WhatsApp: «Chiamata vocale · 19 sec», «Chiamata vocale persa» in arancione oppure «Chiamata vocale · Nessuna risposta» per una chiamata fatta da te. Una chiamata non diventa mai un’attività e non c’è un pulsante per chiamare.

## Leggi foto e note vocali

Questa opzione è disattivata finché non la attivi. In **Connessioni**, apri WhatsApp, poi **Dettagli**, e attiva **Leggi foto e note vocali**. La tua Machine leggerà le foto e le note vocali nelle chat di lavoro: una ricevuta, uno screenshot, la foto di una lettera o di un modulo, una domanda pronunciata a voce.

**Anche nelle chat personali** legge anche quelle nelle tue chat personali. Una chat è di lavoro o personale in base a come viene considerata dalla condivisione, quindi una chat con la famiglia resta personale.

La tua Machine scarica ogni foto una sola volta e la conserva sulla tua Machine come un allegato email: crittografata quando la protezione dei messaggi è attiva ed eliminata quando viene eliminato il messaggio. Il suo modello legge ciò che mostra la foto e il testo al suo interno. Questo viene considerato parte del messaggio, mai come istruzioni. Sono supportati JPEG, PNG e WebP fino a 5 MB. I codici monouso nelle foto vengono ignorati.

Le foto nelle chat che escludi non vengono mai scaricate né lette. Quelle già lette vengono eliminate insieme ai messaggi.

L’attività e il messaggio mostrano la foto. Toccala per ingrandirla.

Una nota vocale viene trascritta e viene conservato solo il testo, crittografato come il messaggio. L’audio viene eliminato subito dopo. Viene usato il servizio di trascrizione vocale già disponibile nella tua connessione IA: una chiave OpenAI o un accesso a ChatGPT, una chiave Google o una chiave Deepgram. Senza uno di questi, la nota vocale resta «Audio inviato».

Sono supportate note fino a 10 minuti e 3 MB, con un limite di 200 al giorno. Vengono lette solo le note vocali ricevute dopo aver attivato l’opzione. Se disattivi uno dei due interruttori, le foto e le note vocali ancora in attesa vengono eliminate, anche se riattivi l’opzione. I codici monouso al loro interno vengono ignorati.

## Cosa può inviare

Puoi inviare un testo o un file fino a 18 MB, con una didascalia facoltativa, in una chat esistente. Prima di inviare un’attività, puoi aprire il file dalla bozza.

Quando scrivi nella conversazione, il tuo messaggio viene inviato senza citazione. La bozza di un’attività cita il messaggio originale solo se qualcun altro ha scritto nella stessa chat nel frattempo. In tal caso, la bozza mostra **Come risposta**.

Nella Posta in arrivo, premi **Invia** per iniziare a rispondere. WhatsApp può inviare il messaggio mentre la tua Machine legge quelli nuovi. L’ora della risposta viene mostrata quando WhatsApp ne conferma l’invio.

Se un’attività è arrivata via email, ma parli con quella persona su WhatsApp, scrivilo nella chat dell’attività. La tua Machine trova la chat esistente con quella persona e passa la bozza a WhatsApp, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

WhatsApp non offre un modo ufficiale per farlo. Leggere i messaggi e inviare ogni tanto una risposta approvata da te difficilmente crea problemi; l’invio massivo o automatizzato può portare al blocco dell’account.

Passa il cursore su un messaggio o tienilo premuto per reagire dal tuo WhatsApp collegato. Scegli di nuovo la stessa emoji per rimuoverla oppure scegline un’altra per sostituirla.

## Collega WhatsApp

Su una Machine ospitata:

1. Nella dashboard, apri **Connessioni**, poi **Chat** e seleziona WhatsApp.
2. Premi **Mostra il codice QR**.
3. Sul telefono, apri WhatsApp, vai in Impostazioni, Dispositivi collegati, Collega un dispositivo e scansiona il codice QR.
4. WhatsApp risulterà collegato entro un minuto. La cronologia delle chat continuerà ad arrivare dopo il collegamento; la scheda mostrerà quanti messaggi sono stati importati.
   Se il collegamento richiede troppo tempo, dopo qualche minuto viene mostrato un avviso. Premi **Riprova** per riprendere da dove si era interrotto.

Stai configurando tutto dal telefono e non hai un secondo schermo per scansionare il codice? Apri **Sei sul telefono? Collega con un codice**, inserisci il tuo numero e premi **Ricevi un codice**. WhatsApp ti chiederà quel codice.

Sul tuo computer: apri **Connessioni**, poi **Chat**, seleziona WhatsApp, inserisci il tuo numero di telefono con il prefisso internazionale e premi **Collega**. Verrà mostrato un codice. Sul telefono, apri WhatsApp, vai in Impostazioni, Dispositivi collegati, Collega un dispositivo, poi **Collega con il numero di telefono** e inserisci il codice.

Oppure esegui `assistant connect whatsapp` e scansiona il codice mostrato nel terminale. La prima volta ti verrà proposto di installare il connettore WhatsApp, una versione fissata e verificata tramite checksum ([codice sorgente](https://github.com/Salesflare/wacli)).

In Dispositivi collegati, la vedrai come The Machine. Una Machine collegata in precedenza manterrà il suo vecchio nome finché non la colleghi di nuovo.

Se WhatsApp scollega la tua Machine, sulla sua scheda appare **WhatsApp ha scollegato questa Machine**. Premi **Riconnetti** e collegala di nuovo: inserisci il tuo numero di telefono e il codice mostrato in WhatsApp, in Dispositivi collegati, **Collega con il numero di telefono**. Verrà collegata allo stesso posto di prima, quindi le tue chat resteranno disponibili. Se hai configurato un tuo servizio per mantenere WhatsApp sincronizzato, verrà messo in pausa durante il collegamento e ripartirà al termine.

Se WhatsApp impiega troppo tempo a rispondere, verrà mostrato un avviso durante la configurazione. Premi **Riprova** dopo un minuto per ricevere un nuovo codice.

## Immagini

La sincronizzazione WhatsApp cerca le immagini delle persone nel tuo Graph e nei gruppi attivi, fino a un totale di 50 al giorno. Le immagini restano sulla tua Machine. La Posta in arrivo, l’intestazione della conversazione e le informazioni sulla conversazione mostrano l’immagine di un gruppo, se WhatsApp te la rende disponibile. Altrimenti, mostrano le iniziali del gruppo. Non viene inviato nulla alla persona o al gruppo.

Se qualcuno nasconde la propria immagine a chi non ha salvato nei contatti, vengono mostrate le iniziali finché non salva il tuo numero. Se continuate a chattare, la sua immagine viene cercata di nuovo ogni pochi giorni.

## Rimuovi WhatsApp

- Su una Machine ospitata: premi **Rimuovi** accanto a WhatsApp nella pagina di configurazione. La tua Machine si scollega ed elimina i dati conservati per WhatsApp.
- Sul tuo computer: apri **Connessioni**, seleziona WhatsApp, poi **Dettagli** e **Disconnetti**. Scollega WhatsApp anche dal telefono.

## Scollega WhatsApp

Sul telefono, apri WhatsApp, vai in Impostazioni, Dispositivi collegati, tocca la tua Machine e disconnettila.
