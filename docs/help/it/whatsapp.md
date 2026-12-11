---
title: WhatsApp
area: connections
summary: Le tue chat di WhatsApp, lette come dispositivo collegato. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 7d84c2c914ba7be6
---
## Cosa legge

Le tue chat di WhatsApp, come dispositivo collegato a WhatsApp sul tuo telefono, proprio come WhatsApp su un computer. Quando lo colleghi, WhatsApp invia anche le chat più vecchie, a volte risalenti a diversi anni fa. La tua Machine conserva tutto, ma solo i messaggi degli ultimi 7 giorni diventano attività. Un nuovo messaggio arriva sulla tua Machine in circa 15 secondi.

Una foto, un messaggio vocale o un file senza didascalia viene mostrato per quello che è, per esempio «Foto», con la relativa icona. Gli avvisi di WhatsApp, come quello sulla crittografia o l’ingresso di una persona in un gruppo, non contengono testo e vengono ignorati.

Una reazione appare come una piccola emoji nell’angolo del messaggio a cui è associata, come su WhatsApp. Toccala per vedere chi ha reagito e con quale emoji. Se una reazione cambia, sostituisce quella precedente; se viene rimossa, scompare. Le reazioni non richiedono mai una risposta e non diventano mai attività.

Nella Posta in arrivo e nella finestra di risposta, guarda accanto all’ora dei tuoi messaggi. Una spunta grigia indica che il messaggio è stato inviato, due spunte grigie che è stato consegnato e due spunte evidenziate che è stato letto. Se lo stato non è noto, viene mostrata solo l’ora.

In un gruppo, le spunte si evidenziano quando tutte le persone con una conferma di lettura disponibile hanno letto il messaggio. Se apri la conversazione qui, non viene inviata una conferma di lettura.

Le chiamate compaiono nella chat in cui sono avvenute, come su WhatsApp: «Chiamata vocale · 19 sec», «Chiamata vocale persa» in arancione oppure «Chiamata vocale · Nessuna risposta» per una chiamata che hai effettuato. Una chiamata non diventa mai un’attività e non c’è un pulsante per chiamare.

## Leggere foto e note vocali

La funzione è disattivata finché non la attivi. In **Connessioni**, apri WhatsApp, poi **Dettagli**, quindi attiva **Leggi foto e note vocali**. La Machine leggerà così le foto e le note vocali nelle tue chat di lavoro: una ricevuta, uno screenshot, la foto di una lettera o di un modulo, una domanda pronunciata a voce.

**Anche nelle chat personali** legge anche quelle delle tue chat personali. Una chat è considerata di lavoro o personale in base alle impostazioni di condivisione, quindi una chat con la famiglia resta personale.

La Machine scarica ogni foto una sola volta e la conserva sulla tua Machine come un allegato email: è crittografata quando la protezione dei messaggi è attiva e viene eliminata insieme al messaggio. Il modello della Machine legge ciò che mostra la foto e il testo al suo interno. Questo viene considerato parte del messaggio, mai un’istruzione. Sono supportati JPEG, PNG e WebP fino a 5 MB. I codici monouso contenuti nelle foto vengono ignorati.

Le foto nelle chat che escludi non vengono mai scaricate né lette. Quelle già lette vengono eliminate insieme ai relativi messaggi.

L’attività e il messaggio mostrano la foto. Toccala per ingrandirla.

Una nota vocale viene trascritta e viene conservato solo il testo, crittografato come il messaggio. L’audio viene eliminato subito dopo. La trascrizione usa il servizio di conversione da voce a testo già disponibile nella tua connessione IA: una chiave OpenAI o un accesso a ChatGPT, una chiave Google o una chiave Deepgram. Se non ne hai uno, la nota vocale resta «Audio inviato».

Sono supportate note vocali fino a 10 minuti e 3 MB, con un massimo di 200 al giorno. Vengono lette solo le note vocali ricevute dopo l’attivazione. Se disattivi uno dei due interruttori, le foto e le note vocali ancora in attesa vengono eliminate, anche se riattivi la funzione. I codici monouso contenuti nelle note vocali vengono ignorati.

## Cosa può inviare

Un testo o un file con una didascalia facoltativa, in una chat già esistente, solo dopo che approvi l’invio dall’attività. Prima dell’invio, l’attività mostra il file e puoi aprirlo. I file possono pesare fino a 18 MB. Se una risposta all’attività cita il messaggio WhatsApp da cui proviene, quando contiene altro testo o si trova in un gruppo, la bozza riporta quel messaggio e mostra **Come risposta**.

Se un’attività arriva via email ma preferisci parlare con quella persona su WhatsApp, scrivilo nella chat dell’attività. La Machine trova la chat che hai già con quella persona e imposta WhatsApp come canale della bozza, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

WhatsApp non offre un modo ufficiale per farlo. Leggere i messaggi e inviare ogni tanto una risposta che hai approvato è molto improbabile che causi problemi; l’invio massivo o automatico può portare al blocco dell’account.

## Collegare WhatsApp

Su una Machine ospitata:

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli WhatsApp.
2. Premi **Mostra il codice QR**.
3. Sul telefono, apri WhatsApp, vai in Impostazioni, Dispositivi collegati, Collega un dispositivo e scansiona il codice QR.
4. Entro un minuto WhatsApp risulterà collegato. La cronologia delle chat continuerà ad arrivare e la relativa scheda conterà i messaggi man mano che vengono sincronizzati.
   Se il collegamento richiede troppo tempo, te lo dirà dopo alcuni minuti. Premi **Riprova** per riprendere da dove si era interrotto.

Stai configurando WhatsApp sul telefono e non hai un secondo schermo da cui scansionare il codice? Apri **Sei sul telefono? Collega con un codice**, inserisci il tuo numero e premi **Ricevi un codice**. WhatsApp ti chiederà di inserire quel codice.

Sul tuo computer: apri **Connessioni**, poi **Chat**, scegli WhatsApp, inserisci il tuo numero di telefono con il prefisso internazionale e premi **Collega**. Verrà mostrato un codice. Sul telefono, apri WhatsApp, vai in Impostazioni, Dispositivi collegati, Collega un dispositivo, poi **Collega invece con il numero di telefono** e inserisci il codice.

In alternativa, esegui `assistant connect whatsapp` e scansiona il codice mostrato nel terminale. La prima volta, ti verrà proposto di installare il connettore WhatsApp, una versione fissata e verificata tramite checksum ([codice sorgente](https://github.com/Salesflare/wacli)).

Nella sezione Dispositivi collegati, apparirà come The Machine. Se una Machine era già collegata, lì manterrà il vecchio nome finché non la colleghi di nuovo.

Se WhatsApp scollega la tua Machine, la relativa scheda mostra **WhatsApp ha scollegato questa Machine**. Premi **Riconnetti** e collegala di nuovo: inserisci il tuo numero di telefono e poi il codice mostrato in WhatsApp, in Dispositivi collegati, **Collega invece con il numero di telefono**. Verrà collegata nello stesso posto di prima, quindi le tue chat resteranno disponibili. Se hai configurato un tuo servizio per mantenere WhatsApp sincronizzato, verrà messo in pausa durante il collegamento e ripartirà al termine.

Se WhatsApp impiega troppo tempo a rispondere, te lo dirà durante la configurazione. Dopo un minuto, premi **Riprova** per ricevere un nuovo codice.

## Immagini

La sincronizzazione di WhatsApp cerca le immagini delle persone nel tuo Graph e dei gruppi attivi, fino a un massimo di 50 al giorno. Le immagini restano sulla tua Machine. La Posta in arrivo, l’intestazione della conversazione e le informazioni sulla conversazione mostrano l’immagine del gruppo, se WhatsApp te la rende disponibile. Altrimenti, mostrano le iniziali del gruppo. Non viene inviato nulla alla persona o al gruppo.

## Rimuovere WhatsApp

- Su una Machine ospitata: premi **Rimuovi** accanto a WhatsApp nella pagina di configurazione. La tua Machine si scollega ed elimina i dati conservati per WhatsApp.
- Sul tuo computer: apri WhatsApp in **Connessioni**, vai in **Dettagli** e premi **Disconnetti**. Poi scollega WhatsApp anche dal telefono.

## Scollegare WhatsApp

Sul telefono, apri WhatsApp, vai in Impostazioni, Dispositivi collegati, tocca la tua Machine e disconnettiti.
