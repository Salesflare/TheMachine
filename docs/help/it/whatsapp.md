---
title: WhatsApp
area: connections
summary: Le tue chat WhatsApp, lette come dispositivo collegato. Le risposte partono solo dopo la tua approvazione.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, machine/sources/whatsapp_images.py, machine/sources/whatsapp_hd.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 31b7e030be9a38ba
---
## Cosa legge

Le tue chat WhatsApp, come dispositivo collegato a WhatsApp sul tuo telefono, proprio come WhatsApp su un computer. Quando lo colleghi, WhatsApp invia anche le chat più vecchie, spesso di anni. La tua Machine conserva tutto, ma solo i messaggi degli ultimi 7 giorni diventano attività. Un nuovo messaggio arriva alla tua Machine entro circa 15 secondi.

All’inizio è impostata su **Personale**. Se usi il telefono per lavoro, seleziona **Lavoro** e indica la tua azienda. Vedi [Lavoro o personale](connections.md#work-or-personal).

Una foto, un messaggio vocale o un file senza didascalia viene indicato per quello che è, per esempio «Foto», con la relativa icona. Gli avvisi di WhatsApp, come quello sulla crittografia o l’ingresso di una persona in un gruppo, non contengono testo e vengono esclusi.

Una foto o un video inviato in HD conta come un solo messaggio, proprio come in WhatsApp, e la foto viene mostrata nella versione più nitida. Una vecchia foto in HD potrebbe comunque comparire due volte. Dopo che entrambe sono state visualizzate, la volta successiva che apri la chat diventano una sola.

La chat viene identificata dal suo nome. Quando WhatsApp scopre in seguito il nome di un gruppo, lo aggiunge anche ai messaggi più vecchi. Un gruppo senza nome viene indicato come «Gruppo WhatsApp», con alcuni dei suoi membri. Una persona che non hai salvato viene mostrata con il suo numero.

Un voto in un sondaggio viene mostrato come «Votato:», seguito dalla scelta e dalla domanda. Se la tua Machine non riesce a leggere la scelta, il voto non compare nei tuoi elenchi. Un voto non richiede mai una risposta e non diventa mai un’attività.

Una reazione viene mostrata come una piccola emoji nell’angolo del messaggio a cui si riferisce, proprio come in WhatsApp. Tocca la reazione per vedere chi ha reagito e con cosa. Se viene modificata, sostituisce quella precedente; se viene rimossa, scompare. Una reazione non richiede mai una risposta e non diventa mai un’attività.

Nella Posta in arrivo e nella finestra di risposta, guarda accanto all’ora dei tuoi messaggi. Una spunta grigia significa che il messaggio è stato inviato, due spunte grigie che è stato consegnato e due spunte evidenziate che è stato letto. Se lo stato non è noto, viene mostrata solo l’ora.

Quando qualcuno viene menzionato in un gruppo, il messaggio mostra «@» e il suo nome, proprio come in WhatsApp, e rimanda alla sua pagina se The Machine lo riconosce. Se non hai salvato il nome, viene mostrato il numero.

In un gruppo, le spunte si evidenziano quando tutte le persone di cui si conosce la conferma di lettura hanno letto il messaggio. Aprire la conversazione qui non invia una conferma di lettura.

Le chiamate vengono mostrate nella chat in cui sono avvenute, proprio come in WhatsApp: «Chiamata vocale · 19 sec», «Chiamata vocale persa» in arancione oppure «Chiamata vocale · Nessuna risposta» per una chiamata che hai fatto. Una chiamata non diventa mai un’attività e non c’è un pulsante per chiamare.

## Leggere foto e note vocali

La funzione è disattivata finché non la attivi. In **Connessioni**, apri WhatsApp, poi **Dettagli**, e attiva **Leggi foto e note vocali**. La Machine leggerà così le foto e le note vocali nelle chat di lavoro: una ricevuta, uno screenshot, la foto di una lettera o di un modulo, una domanda pronunciata.

**Anche nelle chat personali** permette di leggere anche foto e note vocali nelle tue chat personali. Una chat è considerata di lavoro o personale in base a come viene condivisa, quindi una chat con la famiglia resta personale.

La Machine scarica ogni foto una sola volta e la conserva sulla tua Machine come allegato email: crittografata quando la protezione dei messaggi è attiva ed eliminata quando viene eliminato il messaggio. Il suo modello legge ciò che mostra la foto e il testo al suo interno. Questi contenuti vengono considerati parte del messaggio, mai istruzioni. Sono supportati JPEG, PNG e WebP fino a 5 MB. I codici monouso presenti in una foto vengono esclusi.

Le foto nelle chat che escludi non vengono mai scaricate né lette. Quelle già lette vengono eliminate insieme ai relativi messaggi.

L’attività e il messaggio mostrano la foto. Toccala per vederla ingrandita.

Una nota vocale viene trascritta: il messaggio mostra la sua durata, **Trascrizione** e il testo pronunciato. Viene conservato solo il testo, crittografato come il messaggio. L’audio viene eliminato subito dopo. La trascrizione usa il servizio di riconoscimento vocale che hai già configurato per la tua IA: una chiave OpenAI o l’accesso a ChatGPT, una chiave Google o una chiave Deepgram. Se non ne hai configurato nessuno, la nota vocale resta «Audio inviato».

Se The Machine non usa più OpenClaw, la trascrizione viene eseguita da un modello di riconoscimento vocale che hai configurato. Se non ne hai uno, la tua Machine trascrive l’audio autonomamente e la registrazione non la lascia mai.

Con l’IA inclusa, le tue note vocali vengono inviate a Microsoft Azure OpenAI per la trascrizione, proprio come il testo dei tuoi messaggi. Vengono conteggiate nel consumo mensile, fino a un quarto del totale. Le richieste possono essere elaborate anche al di fuori dell’UE.

La durata massima è di 10 minuti e la dimensione massima di 3 MB; il limite è di 200 al giorno. La funzione riguarda solo le note vocali ricevute dopo che l’hai attivata. Se disattivi uno dei due interruttori, le foto e le note vocali ancora in attesa vengono eliminate, anche se riattivi la funzione. I codici monouso presenti nelle note vocali vengono esclusi.

## Cosa può inviare

Invia un testo o un singolo file fino a 18 MB, con una didascalia facoltativa, in una chat esistente. Prima di inviare un file da un’attività, puoi aprirlo dalla bozza.

Quando scrivi nella conversazione, il messaggio viene inviato senza citazione. La bozza di un’attività cita il messaggio originale solo se, nel frattempo, qualcun altro ha scritto nella stessa chat. In quel caso, la bozza indica **Come risposta**.

Nella Posta in arrivo, premi **Invia** per iniziare a rispondere. WhatsApp può inviare la risposta mentre la tua Machine legge i nuovi messaggi. L’ora della risposta viene mostrata dopo la conferma di WhatsApp.

Per menzionare qualcuno in un gruppo, digita **@** e selezionalo dall’elenco dei membri del gruppo, oppure continua a digitare per restringere l’elenco. Usa i tasti freccia e Invio o Tab, oppure tocca un nome. Il nome viene evidenziato nel messaggio; Backspace lo rimuove completamente. Quando invii il messaggio, la persona riceve una vera menzione, come se l’avessi fatta dal telefono. Anche una bozza scritta da The Machine menziona i membri nello stesso modo.

L’elenco mostra i membri del gruppo che WhatsApp indica sulla tua Machine. Se due membri hanno lo stesso nome, non viene mostrato nessuno dei due. Una menzione nella didascalia di un file viene inviata come testo normale.

Se un’attività è arrivata via email, ma parli con quella persona su WhatsApp, indicalo nella chat dell’attività. The Machine trova la chat esistente con quella persona e passa la bozza a WhatsApp, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

WhatsApp non offre un modo ufficiale per farlo. Leggere i messaggi e inviare ogni tanto una risposta che hai approvato comporta pochissimi rischi. L’invio massivo o automatico può causare il blocco dell’account.

Passa il puntatore su un messaggio oppure tienilo premuto per reagire con il tuo WhatsApp collegato. Seleziona di nuovo la stessa emoji per rimuoverla, oppure scegline un’altra per sostituirla.

## Collegare WhatsApp

Su una Machine ospitata:

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli WhatsApp.
2. Premi **Mostra il codice QR**.
3. Sul telefono, apri WhatsApp, vai in Impostazioni, Dispositivi collegati, Collega un dispositivo e scansiona il codice QR.
4. WhatsApp risulta collegato entro un minuto. La cronologia delle chat continua a essere caricata anche dopo; la scheda mostra il numero di messaggi mentre arrivano.
   Se la connessione richiede troppo tempo, dopo qualche minuto compare un avviso. Premi **Riprova** per riprendere da dove si era interrotta.

Stai configurando WhatsApp sul telefono e non hai un secondo schermo per scansionare il codice? Apri **Sei sul telefono? Collega con un codice**, inserisci il tuo numero e premi **Ricevi un codice**. WhatsApp ti chiederà di inserire il codice.

Sul tuo computer: apri **Connessioni**, poi **Chat**, scegli WhatsApp, inserisci il tuo numero di telefono con il prefisso internazionale e premi **Collega**. Comparirà un codice. Sul telefono, apri WhatsApp, vai in Impostazioni, Dispositivi collegati, Collega un dispositivo, poi **Collega con il numero di telefono** e inserisci il codice.

Oppure esegui `assistant connect whatsapp` e scansiona il codice mostrato nel terminale. La prima volta, ti verrà proposto di installare il connettore WhatsApp, una versione fissa, verificata tramite checksum ([sorgente](https://github.com/Salesflare/wacli)).

Nella sezione Dispositivi collegati, appare come The Machine. Una Machine collegata in precedenza mantiene lì il suo vecchio nome finché non la colleghi di nuovo.

Se WhatsApp disconnette la tua Machine, la scheda mostra **WhatsApp ha scollegato questa Machine**. Premi **Riconnetti** e collegala di nuovo: inserisci il tuo numero di telefono e poi il codice mostrato in WhatsApp, in Dispositivi collegati, **Collega con il numero di telefono**. La Machine si collega nello stesso posto di prima, quindi le tue chat restano. Se hai configurato un tuo servizio per mantenere WhatsApp sincronizzato, si mette in pausa durante il collegamento e riparte al termine.

Se WhatsApp tarda a rispondere, la configurazione ti avvisa. Dopo un minuto, premi **Riprova** per ricevere un nuovo codice.

## Immagini

La sincronizzazione di WhatsApp cerca le immagini delle persone nel tuo Graph e dei gruppi attivi, fino a un totale di 50 al giorno. Le immagini restano sulla tua Machine. La Posta in arrivo, l’intestazione della conversazione e le informazioni sulla conversazione mostrano l’immagine del gruppo, se WhatsApp te la rende disponibile. Altrimenti, mostrano le iniziali del gruppo. Non viene inviato nulla alla persona o al gruppo.

Se qualcuno nasconde la propria immagine alle persone che non ha salvato, vengono mostrate le iniziali finché non salva il tuo numero. Finché continuate a scrivervi, la sua immagine viene cercata di nuovo ogni pochi giorni.

## Rimuovere WhatsApp

- Su una Machine ospitata: premi **Rimuovi** accanto a WhatsApp nella pagina di configurazione. La tua Machine si scollega ed elimina i dati conservati per WhatsApp.
- Sul tuo computer: apri **Connessioni**, WhatsApp, **Dettagli**, poi **Disconnetti**. Le chat conservate dalla tua Machine restano finché non scegli **Disconnetti ed elimina i suoi dati** o [Elimina dati](connections.md#remove-one). Poi scollega la Machine anche dal telefono.

## Scollegare WhatsApp

Sul telefono, apri WhatsApp, vai in Impostazioni, Dispositivi collegati, tocca la tua Machine e disconnettila.
