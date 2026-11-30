---
title: WhatsApp
area: connections
summary: Le tue chat di WhatsApp, lette come dispositivo collegato. Le risposte partono solo dopo la tua approvazione.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: fe885fc79f89424e
---
## Cosa legge

Le tue chat di WhatsApp, come dispositivo collegato a WhatsApp sul telefono, proprio come WhatsApp su un computer. Quando lo colleghi, WhatsApp invia anche le chat più vecchie, spesso di anni. La tua Machine conserva tutto, ma solo i messaggi degli ultimi 7 giorni diventano attività.

Una foto, un messaggio vocale o un file senza didascalia appare per quello che è, ad esempio «Foto», con la sua icona. Le notifiche di WhatsApp, come quella sulla crittografia o sull’ingresso di una persona in un gruppo, non contengono testo e vengono ignorate.

## Leggere foto e messaggi vocali

La funzione è disattivata finché non la attivi. In **Connessioni**, apri WhatsApp, poi **Dettagli** e attiva **Leggi foto e note vocali**: così The Machine legge le foto e i messaggi vocali nelle chat di lavoro, come una ricevuta, uno screenshot, la foto di una lettera o di un modulo, oppure una domanda pronunciata.

**Anche nelle chat personali** legge anche quelli nelle chat personali. Una chat è di lavoro o personale in base a come viene condivisa, quindi una chat con la famiglia resta personale.

The Machine scarica ogni foto una volta e la conserva sulla tua Machine come un allegato email: viene crittografata quando la protezione dei messaggi è attiva ed eliminata quando viene eliminato il messaggio. Il modello integrato legge cosa mostra la foto e il testo che contiene. Questo viene considerato parte del messaggio, mai un’istruzione. Sono supportati JPEG, PNG e WebP fino a 5 MB. Un codice monouso presente in una foto viene ignorato.

L’attività e il messaggio mostrano la foto. Toccala per ingrandirla.

I messaggi vocali vengono trascritti e viene conservato solo il testo, crittografato come il messaggio. L’audio viene eliminato subito dopo. La trascrizione usa il servizio di conversione da voce a testo già disponibile tramite la tua connessione IA: una chiave OpenAI o l’accesso a ChatGPT, una chiave Google o una chiave Deepgram. Se non ne hai uno, il messaggio vocale resta «Audio inviato».

Sono supportati messaggi fino a 10 minuti e 3 MB, fino a 200 al giorno, e solo quelli ricevuti dopo aver attivato la funzione. Se disattivi uno dei due interruttori, le foto e i messaggi vocali ancora in attesa vengono eliminati, anche se riattivi la funzione. Un codice monouso presente in uno di questi viene ignorato.

## Cosa può inviare

Un testo oppure un file con didascalia facoltativa, in una chat esistente, solo dopo che lo approvi nell’attività. Prima dell’invio, l’attività mostra il file e puoi aprirlo. I file possono pesare fino a 18 MB. Se rispondi al messaggio WhatsApp da cui è nata un’attività e dopo quel messaggio sono stati inviati altri messaggi, oppure se si tratta di un gruppo, la risposta cita quel messaggio. La bozza mostra **Come risposta**.

Se un’attività è arrivata via email, ma parli con quella persona su WhatsApp, dillo nella chat dell’attività. The Machine trova la chat esistente con quella persona e passa la bozza a WhatsApp, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

WhatsApp non offre un modo ufficiale per farlo. È molto improbabile che leggere i messaggi e inviare ogni tanto una risposta che hai approvato causi problemi; l’invio massivo o automatico può portare al blocco dell’account.

## Collegare WhatsApp

Su una Machine ospitata:

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli WhatsApp.
2. Premi **Mostra il codice QR**.
3. Sul telefono, apri WhatsApp, poi Impostazioni, Dispositivi collegati, Collega un dispositivo e scansiona il codice QR.
4. WhatsApp risulta collegato entro un minuto. Dopo, la cronologia delle chat continua ad arrivare e la scheda conta i messaggi man mano che arrivano.
   Se il collegamento richiede troppo tempo, riceverai una notifica dopo qualche minuto. Premi **Riprova** per riprendere da dove si era interrotto.

Stai configurando WhatsApp sul telefono e non hai un altro schermo da cui scansionare il codice? Apri **Sei sul telefono? Collega con un codice**, inserisci il tuo numero e premi **Ricevi un codice**. WhatsApp ti chiederà quel codice.

Sul tuo computer: apri **Connessioni**, poi **Chat**, scegli WhatsApp, inserisci il tuo numero di telefono con il prefisso internazionale e premi **Collega**. Apparirà un codice. Sul telefono, apri WhatsApp, poi Impostazioni, Dispositivi collegati, Collega un dispositivo, quindi **Collega con il numero di telefono** e inserisci il codice.

In alternativa, esegui `assistant connect whatsapp` e scansiona il codice mostrato nel terminale. La prima volta, ti verrà proposto di installare il connettore WhatsApp, una versione fissata e verificata con il checksum ([codice sorgente](https://github.com/Salesflare/wacli)).

In Dispositivi collegati, apparirà come The Machine. Una Machine collegata in precedenza manterrà il vecchio nome finché non la colleghi di nuovo.

Se WhatsApp disconnette la tua Machine, la scheda mostra **WhatsApp ha scollegato questa Machine**. Premi **Riconnetti** e collegala di nuovo: inserisci il tuo numero di telefono e poi il codice mostrato in WhatsApp, in Dispositivi collegati, **Collega con il numero di telefono**. La Machine verrà collegata nello stesso posto di prima, quindi le tue chat resteranno. Se hai configurato un tuo servizio per mantenere WhatsApp sincronizzato, si metterà in pausa durante il collegamento e ripartirà al termine.

Se WhatsApp impiega troppo a rispondere, la configurazione te lo segnala. Dopo un minuto, premi **Riprova** per ricevere un nuovo codice.

## Immagini

The Machine chiede a WhatsApp le foto del profilo delle persone nel tuo Graph che non ne hanno una, fino a 50 al giorno, tramite la sincronizzazione che mantiene WhatsApp aggiornato. Non invia loro nulla. Le persone che nascondono la propria foto non ne avranno una.

## Rimuovere WhatsApp

- Su una Machine ospitata: premi **Rimuovi** accanto a WhatsApp nella pagina di configurazione. La tua Machine si scollega ed elimina i dati di WhatsApp che aveva conservato.
- Sul tuo computer: apri **Connessioni**, poi WhatsApp e **Dettagli**, quindi premi **Disconnetti**. Poi scollega WhatsApp anche dal telefono.

## Scollegare WhatsApp

Sul telefono, apri WhatsApp, poi Impostazioni e Dispositivi collegati. Tocca la tua Machine e disconnettiti.
