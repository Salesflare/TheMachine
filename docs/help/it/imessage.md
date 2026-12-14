---
title: iMessage
area: connections
summary: Le tue chat iMessage e SMS da Messaggi sul Mac. Le risposte partono solo dopo la tua approvazione.
covers: connector:imessage
code: machine/sources/imessage.py, machine/app/imessage.py, imessage_send.py, desktop/src/imessage.rs
keywords: iMessage, Messages, SMS, Mac, Full Disk Access, Apple
translated: 1f4b11e800021c15
---
## Cosa legge

Le tue chat e i tuoi gruppi in Messaggi sul Mac, sia iMessage che SMS. Messaggi li conserva sul Mac, quindi la tua Machine li legge lì, solo in lettura. Inizia dalla settimana prima della connessione, poi legge i nuovi messaggi man mano che arrivano.

Il nome mostrato per ogni conversazione è quello del gruppo, se ne ha uno, oppure quello dei suoi membri; per le persone, usa il nome nei tuoi Contatti, altrimenti il numero o l’indirizzo. I gruppi e le chat private sono indicati come tali.

Nella [Posta in arrivo](inbox.md), i segni di spunta accanto all’ora indicano quando un messaggio che hai inviato è stato consegnato e letto.

Le foto, i messaggi vocali e i file vengono indicati per tipo ("Ha inviato una foto"), senza mostrarne il contenuto. Nessun file lascia il Mac. Le reazioni Tapback compaiono sul messaggio a cui si riferiscono. I codici monouso non vengono mai ricevuti. I messaggi non vengono mai contrassegnati come letti.

## Cosa può inviare

Invia un messaggio di testo in una conversazione esistente tramite Messaggi sul Mac. Ogni messaggio aspetta la tua approvazione e ha lo stesso tempo per essere annullato delle altre chat. Non avvia mai una nuova conversazione e non può inviare reazioni Tapback.

La prima volta, macOS ti chiede se The Machine può controllare Messaggi. Seleziona **OK**.

iMessage è Personale finché non lo imposti su Lavoro nella relativa scheda. Una chat di lavoro è comunque considerata Lavoro una volta che la tua Machine ne ha valutato l’argomento.

## Connettila

In **Connessioni**, seleziona **+ Aggiungi**, poi **iMessage (Mac)**.

### L’app desktop

Per una Machine ospitata o in esecuzione su Linux o Windows.

1. Installa [l’app desktop di The Machine](desktop-app.md) sul Mac e accedi alla tua Machine.
2. Apri le **Impostazioni** e attiva **iMessage**.
3. Concedi l’Accesso completo al disco, seguendo le istruzioni.

L’app legge i nuovi messaggi ogni 30 secondi mentre il Mac è acceso. L’app desktop del Mac App Store non può leggere Messaggi. Usa quella scaricata dal sito web.

### Una Machine su questo Mac

Se la tua Machine è in esecuzione sul Mac, **+ Aggiungi** mostra **Questo Mac**. Concedi l’Accesso completo al disco al programma usato dalla tua Machine, poi seleziona **Configura**. Oppure esegui `assistant connect imessage` in un terminale.

## Accesso completo al disco

macOS protegge Messaggi con l’Accesso completo al disco. Apri Impostazioni di Sistema, **Privacy e sicurezza**, **Accesso completo al disco** e attiva The Machine (o il programma usato dalla tua Machine). Poi torna all’app o seleziona di nuovo **Configura**.

## Sostituisce il tuo connettore

Se hai creato un tuo connettore iMessage, questo lo sostituisce. I dati importati dal tuo connettore restano e non viene importato nulla due volte: questo parte dal messaggio più recente.

## Il tuo Mac non è connesso

Quando il Mac è in standby, spento o l’app è chiusa, la scheda mostra **Il tuo Mac non è connesso**. Non perdi nulla: quando il Mac torna disponibile, l’app legge i messaggi arrivati nel frattempo. Una risposta che approvi mentre il Mac è offline non viene inviata. Inviala di nuovo quando il Mac torna disponibile.

## Rimuovila

**Connessioni**, apri iMessage, **Dettagli**, poi **Disconnetti**. Quindi disattiva **iMessage** nelle **Impostazioni** dell’app desktop.
