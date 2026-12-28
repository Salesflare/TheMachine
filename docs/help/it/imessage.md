---
title: iMessage
area: connections
summary: Le chat iMessage e SMS di Messaggi sul tuo Mac. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:imessage
code: machine/sources/imessage.py, machine/app/imessage.py, machine/sending/imessage_send.py, desktop/src/imessage.rs
keywords: iMessage, Messages, SMS, Mac, Full Disk Access, Apple
translated: 052aa10ada899f8e
---
## Cosa legge

Le chat e i gruppi in Messaggi sul tuo Mac, sia iMessage che SMS. Messaggi li conserva sul Mac, quindi la tua Machine li legge lì, in sola lettura. Inizia dalla settimana prima della connessione, poi legge i nuovi messaggi man mano che arrivano.

Ogni conversazione è identificata dal nome: il nome del gruppo o quello dei suoi membri, il nome di una persona preso dai tuoi Contatti, oppure il suo numero o indirizzo. I gruppi e le chat private sono indicati come tali.

Nella [Posta in arrivo](inbox.md), i segni di spunta accanto all’ora mostrano quando un messaggio che hai inviato è stato consegnato e letto.

Le foto, i messaggi vocali e i file sono indicati per tipo («Ha inviato una foto»), senza mostrarne il contenuto. Nessun file lascia il tuo Mac. Le reazioni Tapback compaiono sul messaggio a cui si riferiscono. I codici monouso non vengono mai importati. Nessun messaggio viene contrassegnato come letto.

## Cosa può inviare

Invia un messaggio di testo in una conversazione esistente tramite Messaggi sul tuo Mac. Ogni messaggio resta in attesa della tua approvazione, con la stessa finestra di annullamento delle altre chat. Non avvia mai una nuova conversazione e non può inviare reazioni Tapback.

La prima volta, macOS chiede se The Machine può controllare Messaggi. Seleziona **OK**.

iMessage è Personale finché non lo imposti su Lavoro nella relativa scheda. Una chat di lavoro viene comunque classificata come Lavoro quando la tua Machine ne ha determinato l’argomento.

## Connetti

In **Connessioni**, apri **Chat**, poi seleziona **iMessage (Mac)**.

### L’app desktop

Per una Machine ospitata o in esecuzione su Linux o Windows.

1. Installa [l’app desktop di The Machine](desktop-app.md) sul tuo Mac e accedi alla tua Machine.
2. Apri **Impostazioni** e attiva **iMessage**.
3. Concedile l’accesso completo al disco, seguendo le istruzioni.

L’app legge i nuovi messaggi ogni 30 secondi mentre il Mac è acceso. L’app desktop del Mac App Store non può leggere Messaggi. Usa quella scaricabile dal sito web.

### Una Machine su questo Mac

Se la tua Machine è in esecuzione sul tuo Mac, in **iMessage (Mac)** viene mostrato **Questo Mac**. Concedi al programma con cui viene eseguita la tua Machine l’**Accesso completo al disco**, poi seleziona **Configura**. In alternativa, esegui `assistant connect imessage` nel Terminale.

## Accesso completo al disco

macOS protegge Messaggi con l’accesso completo al disco. Apri Impostazioni di Sistema, **Privacy e sicurezza**, **Accesso completo al disco** e attiva The Machine (o il programma con cui viene eseguita la tua Machine). Poi torna all’app o seleziona di nuovo **Configura**.

## Sostituisce il tuo connettore

Se hai creato un connettore iMessage personalizzato, questo lo sostituisce. I dati importati dal tuo connettore restano e non viene importato nulla due volte: questo connettore parte dal messaggio più recente.

## Il tuo Mac non è connesso

Quando il Mac è in stop, spento o l’app è chiusa, la scheda mostra **Il tuo Mac non è connesso**. Non perdi nulla: quando il Mac si riconnette, l’app legge i messaggi arrivati nel frattempo. Le risposte che approvi mentre il Mac non è connesso non vengono inviate. Inviale di nuovo quando il Mac è di nuovo connesso.

## Rimuovi

**Connessioni**, apri iMessage, **Dettagli**, poi **Disconnetti**. Infine, disattiva **iMessage** nelle **Impostazioni** dell’app desktop.
