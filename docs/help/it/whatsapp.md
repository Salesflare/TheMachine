---
title: WhatsApp
area: connections
summary: Le tue chat WhatsApp, lette come dispositivo collegato. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: bf29edf282ea292c
---
## Cosa legge

Le tue chat WhatsApp, come dispositivo collegato a WhatsApp sul tuo telefono, proprio come WhatsApp su un computer. Quando lo colleghi, WhatsApp invia anche le chat più vecchie, spesso di anni. La tua Machine conserva tutto, ma solo i messaggi degli ultimi 7 giorni diventano attività. Un nuovo messaggio arriva alla tua Machine in circa 15 secondi.

Una foto, un messaggio vocale o un file senza didascalia viene mostrato per quello che è, per esempio «Foto», con la relativa icona. Gli avvisi di WhatsApp, come quello sulla crittografia o l’ingresso di una persona in un gruppo, non contengono testo e vengono ignorati.

## Leggere foto e note vocali

La funzione è disattivata finché non la attivi. In **Connessioni**, apri WhatsApp, poi **Dettagli**, e attiva **Leggi foto e note vocali**. La Machine leggerà le foto e le note vocali nelle chat di lavoro: una ricevuta, uno screenshot, la foto di una lettera o di un modulo, una domanda pronunciata a voce.

**Anche nelle chat personali** legge anche quelle nelle tue chat personali. Una chat è di lavoro o personale in base alle impostazioni di condivisione, quindi una chat con la famiglia resta personale.

La Machine scarica ogni foto una sola volta e la conserva sulla tua Machine come un allegato email: è crittografata quando la protezione dei messaggi è attiva e viene eliminata insieme al messaggio. Il modello della Machine legge cosa mostra la foto e il testo che contiene. Questo viene considerato parte del messaggio, mai un’istruzione. JPEG, PNG e WebP fino a 5 MB. I codici monouso nelle foto vengono ignorati.

Le foto nelle chat che escludi non vengono mai scaricate né lette. Quelle già lette vengono eliminate insieme ai relativi messaggi.

L’attività e il messaggio mostrano la foto. Toccala per ingrandirla.

Una nota vocale viene trascritta e viene conservato solo il testo, crittografato come il messaggio. L’audio viene eliminato subito dopo. La trascrizione usa il servizio di conversione da voce a testo già disponibile nella tua connessione IA: una chiave OpenAI o un accesso a ChatGPT, una chiave Google o una chiave Deepgram. Se non ne hai uno, la nota vocale resta «Audio inviato».

Fino a 10 minuti e 3 MB, 200 al giorno. Vengono elaborate solo le note vocali che arrivano dopo l’attivazione. Se disattivi uno dei due interruttori, le foto e le note vocali ancora in attesa vengono eliminate, anche se poi lo riattivi. I codici monouso contenuti nelle note vocali vengono ignorati.

## Cosa può inviare

Un testo o un file con didascalia facoltativa, in una chat già esistente, solo dopo che lo approvi nell’attività. Prima dell’invio, l’attività mostra il file e puoi aprirlo. I file possono pesare fino a 18 MB. Se una risposta a un messaggio WhatsApp da cui è nata un’attività viene inviata dopo altri messaggi o in un gruppo, il messaggio originale viene citato. La bozza indica **Come risposta**.

Se un’attività è arrivata via email, ma parli con quella persona su WhatsApp, segnalalo nella chat dell’attività. La Machine trova la chat esistente con quella persona e cambia la bozza in WhatsApp, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

WhatsApp non offre un modo ufficiale per farlo. Leggere i messaggi e inviare ogni tanto una risposta che hai approvato difficilmente crea problemi. Gli invii di massa o automatizzati possono far bloccare un account.

## Collegare WhatsApp

Su una Machine ospitata:

1. Nella dashboard, apri **Connessioni**, poi **Chat**, e seleziona WhatsApp.
2. Premi **Mostra il codice QR**.
3. Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, Collega un dispositivo e scansiona il codice QR.
4. WhatsApp risulterà collegato entro un minuto. La cronologia delle chat continuerà a essere importata e la scheda mostrerà quanti messaggi sono stati importati.
   Se il collegamento richiede troppo tempo, vedrai un avviso dopo qualche minuto. Premi **Riprova** per riprendere da dove si era interrotto.

Stai configurando tutto sul telefono e non hai un secondo schermo da cui scansionare il codice? Apri **Sei sul telefono? Collega con un codice**, inserisci il tuo numero e premi **Ricevi un codice**. WhatsApp ti chiederà di inserire quel codice.

Sul tuo computer: apri **Connessioni**, poi **Chat**, seleziona WhatsApp, inserisci il tuo numero di telefono con il prefisso internazionale e premi **Collega**. Verrà mostrato un codice. Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, Collega un dispositivo, poi **Collega con il numero di telefono** e inserisci il codice.

Oppure esegui `assistant connect whatsapp` e scansiona il codice mostrato nel terminale. La prima volta ti verrà proposto di installare il connettore WhatsApp, una versione bloccata e verificata tramite checksum ([codice sorgente](https://github.com/Salesflare/wacli)).

In Dispositivi collegati, apparirà come The Machine. Se hai collegato una Machine in precedenza, continuerà a comparire con il vecchio nome finché non la colleghi di nuovo.

Se WhatsApp disconnette la tua Machine, la scheda mostrerà **WhatsApp ha scollegato questa Machine**. Premi **Riconnetti** e collegala di nuovo: inserisci il tuo numero di telefono e poi il codice mostrato in WhatsApp, nella sezione Dispositivi collegati, **Collega con il numero di telefono**. Verrà collegata nello stesso posto di prima, quindi le chat resteranno al loro posto. Se hai configurato un tuo servizio per mantenere WhatsApp sincronizzato, la sincronizzazione si interrompe durante il collegamento e riprende al termine.

Se WhatsApp impiega troppo tempo a rispondere, vedrai un avviso durante la configurazione. Dopo un minuto, premi **Riprova** per ricevere un nuovo codice.

## Foto profilo

La Machine chiede a WhatsApp le foto profilo delle persone nel tuo Graph che non ne hanno una, fino a 50 al giorno, tramite la sincronizzazione che mantiene WhatsApp aggiornato. Non viene inviato loro nulla. Se qualcuno nasconde la propria foto, continuerà a non essere visibile.

## Rimuovere WhatsApp

- Su una Machine ospitata: premi **Rimuovi** accanto a WhatsApp nella pagina di configurazione. La tua Machine si scollega ed elimina i dati conservati per WhatsApp.
- Sul tuo computer: apri WhatsApp in **Connessioni**, poi **Dettagli** e premi **Disconnetti**. Scollega WhatsApp anche dal telefono.

## Scollegare WhatsApp

Sul telefono, apri WhatsApp, vai su Impostazioni, Dispositivi collegati, tocca la tua Machine ed esci.
