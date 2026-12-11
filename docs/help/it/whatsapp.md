---
title: WhatsApp
area: connections
summary: Le tue chat WhatsApp, lette come dispositivo collegato. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: f578507aefb6efc7
---
## Cosa legge

Le tue chat WhatsApp, come dispositivo collegato a WhatsApp sul tuo telefono, proprio come WhatsApp su un computer. Quando la colleghi, WhatsApp invia anche le chat più vecchie, spesso di anni. La tua Machine conserva tutto, ma solo i messaggi degli ultimi 7 giorni diventano attività. Un nuovo messaggio arriva alla tua Machine entro circa 15 secondi.

Una foto, un messaggio vocale o un file senza didascalia viene mostrato per quello che è, ad esempio «Foto», con la relativa icona. Gli avvisi di WhatsApp, come quello sulla crittografia o sull'ingresso di una persona in un gruppo, non hanno testo e vengono ignorati.

Una reazione appare come una piccola emoji nell'angolo del messaggio a cui si riferisce, proprio come in WhatsApp. Toccala per vedere chi ha reagito e con quale emoji. Se una reazione cambia, sostituisce quella precedente; se viene rimossa, scompare. Le reazioni non richiedono mai una risposta e non diventano mai attività.

Nella Posta in arrivo e nella finestra di risposta, guarda accanto all'ora dei tuoi messaggi. Una spunta grigia significa che il messaggio è stato inviato, due spunte grigie che è stato consegnato e due spunte evidenziate che è stato letto. Se lo stato non è noto, viene mostrata solo l'ora.

In un gruppo, le spunte si evidenziano quando tutte le persone di cui si conosce la conferma di lettura hanno letto il messaggio. Aprire la conversazione qui non invia una conferma di lettura.

Le chiamate appaiono nella chat in cui sono avvenute, proprio come in WhatsApp: «Chiamata vocale · 19 sec», «Chiamata vocale persa» in arancione oppure «Chiamata vocale · Nessuna risposta» per una chiamata che hai fatto. Una chiamata non diventa mai un'attività e non c'è un pulsante per chiamare.

## Leggere foto e messaggi vocali

La funzione è disattivata finché non la attivi. In **Connessioni**, apri WhatsApp, poi **Dettagli**, e attiva **Leggi foto e note vocali**. The Machine leggerà le foto e i messaggi vocali nelle chat di lavoro: una ricevuta, uno screenshot, la foto di una lettera o di un modulo, una domanda pronunciata.

**Anche nelle chat personali** permette di leggere anche quelli nelle chat personali. Una chat è di lavoro o personale in base a come viene considerata dalla condivisione, quindi una chat con la famiglia resta personale.

The Machine scarica ogni foto una sola volta e la conserva sulla tua Machine come un allegato email: crittografata quando la protezione dei messaggi è attiva, ed eliminata quando il messaggio viene eliminato. Un modello dedicato legge cosa mostra la foto e il testo che contiene. Questi elementi fanno parte del messaggio, non sono mai istruzioni. Sono supportati i formati JPEG, PNG e WebP fino a 5 MB. I codici monouso contenuti nelle foto vengono ignorati.

Le foto nelle chat che escludi non vengono mai scaricate né lette; quelle già lette vengono eliminate insieme ai messaggi.

L'attività e il messaggio mostrano la foto. Toccala per vederla ingrandita.

I messaggi vocali vengono trascritti e viene conservato solo il testo, crittografato come il messaggio. L'audio viene eliminato subito dopo. La trascrizione usa il servizio di riconoscimento vocale già disponibile tramite la tua connessione IA: una chiave OpenAI o un accesso a ChatGPT, una chiave Google o una chiave Deepgram. Se non ne hai uno, il messaggio vocale resta «Audio inviato».

Sono supportati messaggi vocali fino a 10 minuti e 3 MB, con un limite di 200 al giorno. Vengono elaborati solo quelli che arrivano dopo l'attivazione. Se disattivi uno dei due interruttori, le foto e i messaggi vocali ancora in attesa vengono eliminati, anche se riattivi la funzione. I codici monouso contenuti nei messaggi vocali vengono ignorati.

## Cosa può inviare

Un testo o un file con didascalia facoltativa, in una chat già esistente, solo dopo che lo hai approvato nell'attività. Prima dell'invio, l'attività mostra il file e puoi aprirlo. I file possono pesare fino a 18 MB. Se l'attività proviene da un messaggio WhatsApp, la risposta cita quel messaggio quando è stato scritto altro dopo di esso o quando si tratta di un gruppo; la bozza mostra **Come risposta**.

Nella Posta in arrivo, premi **Invia** per iniziare a rispondere. WhatsApp può inviare la risposta mentre la tua Machine legge i nuovi messaggi; l'ora della risposta appare quando WhatsApp ne conferma l'invio.

Se un'attività è arrivata via email, ma parli con quella persona su WhatsApp, dillo nella chat dell'attività. The Machine trova la chat già esistente con quella persona e passa la bozza a WhatsApp, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

WhatsApp non offre un metodo ufficiale per farlo. Leggere i messaggi e inviare ogni tanto una risposta che hai approvato difficilmente causerà problemi; l'invio massivo o automatico può portare al blocco dell'account.

## Collegare WhatsApp

Su una Machine ospitata:

1. Nella dashboard, apri **Connessioni**, poi **Chat**, e scegli WhatsApp.
2. Premi **Mostra il codice QR**.
3. Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, Collega un dispositivo e scansiona il codice QR.
4. WhatsApp risulta collegato entro un minuto. A quel punto, la cronologia delle chat continua a essere importata e la scheda ne mostra il conteggio.
   Se il collegamento richiede troppo tempo, dopo qualche minuto viene mostrato un avviso. Premi **Riprova** per riprendere da dove si era interrotto.

Stai configurando WhatsApp sul telefono e non hai un secondo schermo da cui scansionare il codice? Apri **Sei sul telefono? Collega con un codice**, inserisci il tuo numero e premi **Ricevi un codice**. WhatsApp ti chiederà di inserirlo.

Sul tuo computer: apri **Connessioni**, poi **Chat**, scegli WhatsApp, inserisci il tuo numero di telefono con il prefisso internazionale e premi **Collega**. Verrà mostrato un codice. Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, Collega un dispositivo, poi **Collega con il numero di telefono** e inserisci il codice.

In alternativa, esegui `assistant connect whatsapp` e scansiona il codice mostrato nel terminale. La prima volta ti verrà proposto di installare il connettore WhatsApp, una build fissata e verificata confrontandone il checksum ([fonte](https://github.com/Salesflare/wacli)).

Nella sezione Dispositivi collegati, appare come The Machine. Se una Machine era già collegata, mantiene il vecchio nome finché non la colleghi di nuovo.

Se WhatsApp scollega la tua Machine, nella scheda appare **WhatsApp ha scollegato questa Machine**. Premi **Riconnetti** e collegala di nuovo: inserisci il tuo numero di telefono e poi il codice mostrato in WhatsApp, nella sezione Dispositivi collegati, sotto **Collega con il numero di telefono**. La Machine si ricollega nello stesso posto, quindi le chat restano al loro posto. Se hai configurato un tuo servizio per mantenere WhatsApp sincronizzato, la sincronizzazione si interrompe mentre effettui il collegamento e riprende al termine.

Se WhatsApp impiega troppo tempo a rispondere, durante la configurazione viene mostrato un avviso. Dopo un minuto, premi **Riprova** per ricevere un nuovo codice.

## Immagini

La sincronizzazione di WhatsApp cerca le immagini delle persone nel tuo Graph e dei gruppi attivi, fino a un totale di 50 al giorno. Le immagini restano sulla tua Machine. La Posta in arrivo, l'intestazione della conversazione e le informazioni sulla conversazione mostrano l'immagine del gruppo, se WhatsApp la rende disponibile. Altrimenti, mostrano le iniziali del gruppo. Non viene inviato nulla alla persona o al gruppo.

## Rimuovere WhatsApp

- Su una Machine ospitata: premi **Rimuovi** accanto a WhatsApp nella pagina di configurazione. La tua Machine si scollega ed elimina i dati conservati per WhatsApp.
- Sul tuo computer: apri WhatsApp in **Connessioni**, poi **Dettagli** e **Disconnetti**. Infine, scollega WhatsApp anche dal telefono.

## Scollegare WhatsApp

Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, tocca la tua Machine e disconnettiti.
