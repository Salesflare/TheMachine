---
title: WhatsApp
area: connections
summary: Le tue chat WhatsApp, lette come dispositivo collegato. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: fbbc0ddf84e377ba
---
## Cosa legge

Le tue chat WhatsApp, come dispositivo collegato a WhatsApp sul tuo telefono, proprio come WhatsApp su un computer. Quando la colleghi, WhatsApp invia anche le chat più vecchie, spesso di anni. La tua Machine conserva tutto, ma solo i messaggi degli ultimi 7 giorni diventano attività. Un nuovo messaggio arriva alla tua Machine in circa 15 secondi.

Una foto, un messaggio vocale o un file senza didascalia viene mostrato per quello che è, per esempio «Foto», con la relativa icona. Gli avvisi di WhatsApp, come quello sulla crittografia o sull’ingresso di qualcuno in un gruppo, non contengono testo e vengono ignorati.

Una reazione appare come una piccola emoji nell’angolo del messaggio a cui si riferisce, come in WhatsApp. Tocca la reazione per vedere chi ha reagito e con quale emoji. Se viene modificata, sostituisce quella precedente; se viene rimossa, scompare. Una reazione non richiede mai una risposta e non diventa mai un’attività.

## Leggi foto e note vocali

La funzione è disattivata finché non la attivi. In **Connessioni**, apri WhatsApp, poi **Dettagli**, e attiva **Leggi foto e note vocali**. The Machine leggerà così le foto e le note vocali delle chat di lavoro: una ricevuta, uno screenshot, la foto di una lettera o di un modulo, una domanda pronunciata a voce.

**Anche nelle chat personali** permette di leggere anche foto e note vocali delle chat personali. Una chat viene considerata di lavoro o personale in base alle impostazioni di condivisione, quindi una chat con la famiglia resta personale.

The Machine scarica ogni foto una sola volta e la conserva sulla tua Machine come un allegato email: crittografata quando la protezione dei messaggi è attiva ed eliminata insieme al messaggio. Il modello di The Machine legge ciò che mostra la foto e il testo al suo interno. Queste informazioni fanno parte del messaggio, non sono mai istruzioni. Sono supportati JPEG, PNG e WebP fino a 5 MB. I codici monouso nelle foto vengono ignorati.

Le foto delle chat che escludi non vengono mai scaricate né lette. Quelle già lette vengono eliminate insieme ai messaggi.

L’attività e il messaggio mostrano la foto. Tocca la foto per vederla ingrandita.

Una nota vocale viene trascritta e viene conservato solo il testo, crittografato come il messaggio. L’audio viene eliminato subito dopo. La trascrizione usa il servizio di riconoscimento vocale già disponibile nella tua connessione IA: una chiave OpenAI o l’accesso a ChatGPT, una chiave Google o una chiave Deepgram. Senza uno di questi, la nota vocale resta «Audio inviato».

Sono supportate note vocali fino a 10 minuti e 3 MB, per un massimo di 200 al giorno. Vengono lette solo quelle ricevute dopo aver attivato la funzione. Se disattivi uno dei due interruttori, le foto e le note vocali ancora in attesa vengono eliminate, anche se riattivi la funzione. I codici monouso vengono ignorati.

## Cosa può inviare

Puoi inviare un testo o un file con una didascalia facoltativa in una chat già esistente, solo dopo aver approvato l’invio nell’attività. Prima dell’invio, l’attività mostra il file e puoi aprirlo. I file possono pesare fino a 18 MB. Se rispondi al messaggio WhatsApp da cui proviene un’attività, quel messaggio viene citato quando nella chat sono stati inviati altri messaggi dopo di esso o quando si tratta di un gruppo; la bozza mostra **Come risposta**.

Se un’attività è arrivata via email ma vuoi parlare con quella persona su WhatsApp, scrivilo nella chat dell’attività. The Machine trova la chat già esistente con quella persona e cambia la bozza in WhatsApp, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

WhatsApp non offre un metodo ufficiale per farlo. Leggere i messaggi e inviare ogni tanto una risposta che hai approvato difficilmente causa problemi; gli invii massivi o automatizzati possono portare al blocco dell’account.

## Collegala

Su una Machine ospitata:

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli WhatsApp.
2. Premi **Mostra il codice QR**.
3. Sul telefono, in WhatsApp, apri Impostazioni, Dispositivi collegati, Collega un dispositivo e scansiona il codice QR.
4. WhatsApp risulterà collegato entro un minuto. La cronologia delle chat continuerà ad arrivare e la scheda mostrerà quanti messaggi sono stati ricevuti durante la sincronizzazione.
   Se il collegamento richiede troppo tempo, vedrai un avviso dopo qualche minuto. Premi **Riprova** per riprendere da dove si era interrotto.

Stai configurando tutto dal telefono e non hai un secondo schermo per scansionare il codice? Apri **Sei sul telefono? Collega con un codice**, inserisci il tuo numero e premi **Ricevi un codice**. WhatsApp ti chiederà quel codice.

Sul tuo computer: apri **Connessioni**, poi **Chat**, scegli WhatsApp, inserisci il tuo numero con il prefisso internazionale e premi **Collega**. Verrà mostrato un codice. Sul telefono, in WhatsApp, apri Impostazioni, Dispositivi collegati, Collega un dispositivo, poi **Collega con il numero di telefono** e inserisci il codice.

Oppure esegui `assistant connect whatsapp` e scansiona il codice mostrato nel terminale. La prima volta ti verrà proposto di installare il connettore WhatsApp, una versione fissata e verificata tramite il relativo checksum ([codice sorgente](https://github.com/Salesflare/wacli)).

In Dispositivi collegati, la vedrai come The Machine. Se una Machine era già collegata, manterrà il vecchio nome finché non la colleghi di nuovo.

Se WhatsApp disconnette la tua Machine, sulla scheda compare **WhatsApp ha scollegato questa Machine**. Premi **Riconnetti** e collegala di nuovo: inserisci il tuo numero di telefono e il codice mostrato in WhatsApp, in Dispositivi collegati, **Collega con il numero di telefono**. Si collegherà nello stesso posto di prima, quindi le tue chat resteranno. Se hai configurato un servizio personale per mantenere WhatsApp sincronizzato, la sincronizzazione si interromperà durante il collegamento e riprenderà al termine.

Se WhatsApp impiega troppo tempo a rispondere, vedrai un avviso durante la configurazione. Dopo un minuto, premi **Riprova** per ricevere un nuovo codice.

## Immagini

The Machine chiede a WhatsApp le foto del profilo delle persone nel tuo Graph che non ne hanno una, fino a 50 al giorno, tramite la sincronizzazione che mantiene WhatsApp aggiornato. Non viene inviato loro nulla. Chi nasconde la propria foto a te continuerà a non averne una.

## Rimuovila

- Su una Machine ospitata: premi **Rimuovi** accanto a WhatsApp nella pagina di configurazione. La tua Machine si scollega ed elimina i dati conservati per WhatsApp.
- Sul tuo computer: apri **Connessioni**, poi WhatsApp e **Dettagli**, quindi premi **Disconnetti**. Poi scollegala anche dal telefono.

## Scollegala in WhatsApp

Sul telefono, in WhatsApp, apri Impostazioni, Dispositivi collegati, tocca la tua Machine e disconnettiti.
