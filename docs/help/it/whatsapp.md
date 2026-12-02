---
title: WhatsApp
area: connections
summary: Le tue chat WhatsApp, lette come dispositivo collegato. Le risposte partono solo dopo la tua approvazione.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: ea1b918ba5a97a62
---
## Cosa legge

Le tue chat WhatsApp, come dispositivo collegato a WhatsApp sul tuo telefono, proprio come WhatsApp sul computer. Quando lo colleghi, WhatsApp invia anche le chat più vecchie, spesso di anni. La tua Machine conserva tutto, ma solo i messaggi degli ultimi 7 giorni diventano attività.

Una foto, un messaggio vocale o un file senza didascalia viene mostrato per quello che è, ad esempio «Foto», con la sua icona. Gli avvisi di WhatsApp, come quello sulla crittografia o sull’ingresso di una persona in un gruppo, non contengono testo e vengono esclusi.

## Leggi foto e note vocali

La funzione è disattivata finché non la attivi. In **Connessioni**, apri WhatsApp, poi **Dettagli**, quindi attiva **Leggi foto e note vocali**. The Machine leggerà le foto e le note vocali nelle chat di lavoro: una ricevuta, uno screenshot, la foto di una lettera o di un modulo, una domanda pronunciata a voce.

**Anche nelle chat personali** legge anche quelle delle tue chat personali. Una chat è considerata di lavoro o personale in base alle impostazioni di condivisione, quindi una chat con la famiglia resta personale.

The Machine scarica ogni foto una sola volta e la conserva sulla tua Machine come un allegato email: viene crittografata quando la protezione dei messaggi è attiva ed eliminata insieme al messaggio. Il modello della Machine legge cosa mostra la foto e il testo che contiene. Tutto questo viene considerato parte del messaggio, mai un’istruzione. Sono supportati JPEG, PNG e WebP fino a 5 MB. I codici monouso nelle foto vengono esclusi.

Le foto delle chat che escludi non vengono mai scaricate né lette. Quelle già lette vengono eliminate insieme ai messaggi.

L’attività e il messaggio mostrano la foto. Toccala per vederla ingrandita.

Una nota vocale viene trascritta e viene conservato solo il testo, crittografato come il messaggio. L’audio viene eliminato subito dopo. La trascrizione usa il servizio di conversione da voce a testo già disponibile tramite la tua connessione IA: una chiave OpenAI o l’accesso a ChatGPT, una chiave Google o una chiave Deepgram. Se non ne hai uno, la nota vocale resta «Audio inviato».

La durata massima è di 10 minuti e la dimensione massima è di 3 MB. Il limite è di 200 al giorno e vengono elaborate solo le note vocali ricevute dopo l’attivazione. Se disattivi uno dei due interruttori, le foto e le note vocali ancora in attesa vengono eliminate, anche se poi lo riattivi. I codici monouso contenuti in una nota vocale vengono esclusi.

## Cosa può inviare

Un testo o un file con una didascalia facoltativa, in una chat già esistente, solo dopo che approvi l’invio dall’attività. Prima dell’invio, l’attività mostra il file e puoi aprirlo. I file possono pesare fino a 18 MB. Se la risposta è al messaggio WhatsApp da cui proviene un’attività e nel frattempo è stato scritto altro, oppure si tratta di un gruppo, il messaggio viene citato. La bozza mostra **Come risposta**.

Se un’attività arriva via email ma preferisci parlare con quella persona su WhatsApp, dillo nella chat dell’attività. The Machine trova la chat esistente con quella persona e imposta WhatsApp per la bozza, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

WhatsApp non offre un modo ufficiale per farlo. Leggere i messaggi e inviare ogni tanto una risposta che hai approvato difficilmente causerà problemi. L’invio massivo o automatizzato può invece portare al blocco dell’account.

## Collegalo

Su una Machine ospitata:

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli WhatsApp.
2. Premi **Mostra il codice QR**.
3. Sul telefono, in WhatsApp, apri Impostazioni, Dispositivi collegati, Collega un dispositivo e scansiona il codice QR.
4. WhatsApp risulta collegato entro un minuto. In seguito, la cronologia delle chat continua ad arrivare e la scheda ne mostra il conteggio durante la sincronizzazione.
   Se il collegamento richiede troppo tempo, ti verrà segnalato dopo qualche minuto. Premi **Riprova** per riprendere da dove si era interrotto.

Stai configurando tutto sul telefono e non hai un secondo schermo da cui scansionare il codice? Apri **Sei sul telefono? Collega con un codice**, inserisci il tuo numero e premi **Ricevi un codice**. WhatsApp ti chiederà di inserire quel codice.

Sul tuo computer: apri **Connessioni**, poi **Chat**, scegli WhatsApp, inserisci il tuo numero di telefono con il prefisso internazionale e premi **Collega**. Verrà mostrato un codice. Sul telefono, in WhatsApp, apri Impostazioni, Dispositivi collegati, Collega un dispositivo, poi **Collega invece con il numero di telefono** e inserisci il codice.

In alternativa, esegui `assistant connect whatsapp` e scansiona il codice mostrato nel terminale. La prima volta ti verrà proposto di installare il connettore WhatsApp, una versione fissata e verificata tramite checksum ([codice sorgente](https://github.com/Salesflare/wacli)).

Nella sezione Dispositivi collegati, compare come The Machine. Una Machine collegata in precedenza mantiene il vecchio nome finché non la colleghi di nuovo.

Se WhatsApp disconnette la tua Machine, la sua scheda mostra **WhatsApp ha scollegato questa Machine**. Premi **Riconnetti** e collegala di nuovo: inserisci il tuo numero di telefono e il codice mostrato in WhatsApp, in Dispositivi collegati, **Collega invece con il numero di telefono**. Si collega nello stesso posto di prima, quindi le tue chat restano. Se hai configurato un tuo servizio per mantenere WhatsApp sincronizzato, la sincronizzazione si interrompe mentre colleghi la Machine e riprende al termine.

Se WhatsApp tarda a rispondere, la procedura di configurazione te lo segnala. Premi **Riprova** dopo un minuto per ricevere un nuovo codice.

## Immagini

The Machine chiede a WhatsApp le immagini del profilo delle persone nel tuo Graph che non ne hanno una, fino a un massimo di 50 al giorno, tramite la sincronizzazione che mantiene WhatsApp aggiornato. Non invia loro nulla. Chi nasconde la propria immagine non ne avrà una visibile.

## Rimuovilo

- Su una Machine ospitata: premi **Rimuovi** accanto a WhatsApp nella pagina di configurazione. La tua Machine si scollega ed elimina i dati conservati per WhatsApp.
- Sul tuo computer: apri **Connessioni**, poi WhatsApp, **Dettagli** e infine **Disconnetti**. Scollega WhatsApp anche dal telefono.

## Scollegalo da WhatsApp

Sul telefono, in WhatsApp, apri Impostazioni, Dispositivi collegati, tocca la tua Machine e disconnettiti.
