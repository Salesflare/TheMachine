---
title: Chat dell’attività
area: cards
summary: Fai domande su un’attività o modifica la sua bozza nella chat dedicata.
covers: card-chat
code: dashboard.html, assistant.py, machine/chat_files.py, machine/learning/corrections.py
order: 4
translated: 2f93b2d5ac14559e
---
## Apri la chat

Premi **Chat** sull’attività oppure selezionala nell’elenco nella barra laterale. Tocca o fai clic sul titolo per modificarlo.

Un’attività con una scelta per ogni elemento, come **Tieni** o **Disdici** per ogni abbonamento, mostra le stesse scelte anche nella chat.

## Email nella chat

Ogni email mostra solo le novità. I messaggi precedenti citati sono raccolti sotto **Messaggi precedenti**. **Leggi il thread** apre le email per intero.

## Cosa ha fatto

Mentre la tua Machine lavora, nella chat compaiono i puntini e **Ferma** accanto al pulsante di invio, o al suo posto finché non inizi a scrivere. Se la risposta tarda, accanto ai puntini compare da quanto tempo aspetta e, quando l’IA è occupata, il motivo dell’attesa. Quando usa il browser, compare anche una piccola immagine della pagina.

Le operazioni di ogni esecuzione sono riassunte in un’unica riga discreta con un conteggio, come «Controllati 12 elementi». Aprila per vedere ogni tipo di passaggio una sola volta, con il numero di occorrenze: «Usato il browser su example.com · 7». Viene indicato il sito, mai l’indirizzo, un comando o un file.

Con Claude Code, i passaggi non compaiono nella chat mentre lavora. Accanto ai puntini viene mostrato invece l’ultimo passaggio, per esempio «Sta leggendo l’email».

Quando si ferma per farti una domanda, anche la domanda compare in una riga discreta, per esempio «Ha chiesto: inviarlo oggi o lunedì?». Sotto, il tuo messaggio mostra solo la risposta.

I posticipi consecutivi da Todoist, TickTick, Microsoft To Do o Google Tasks sono raccolti in un’unica riga nella chat. Aprila per vedere l’ora e la fonte di ciascuno.

## Cosa chiedere

Prima che tu scriva, la chat può proporti fino a tre messaggi basati sull’attività, per esempio «Proponi martedì alle 10:00». Toccane uno per inserirlo nel campo del messaggio, poi invialo o modificalo. Se non c’è nulla di adatto, non viene proposto niente.

- Per chiedere informazioni sul thread, sulle persone o sul contesto: «Cosa hanno chiesto l’ultima volta?»
- Per modificare la bozza: «Accorciala» oppure «Aggiungi la nuova data».

Una domanda riceve una risposta e non modifica la bozza. La risposta è nella lingua in cui scrivi, anche se la dashboard è in un’altra lingua. Se scrivi solo poche parole, può essere nella lingua della dashboard.

Posticipare l’attività, rinominarla o trasformarla in una routine non modifica la bozza. La bozza resta finché non la invii, dici che non la vuoi o l’attività è completata. Se ci sono due bozze pronte, modificandone una l’altra resta invariata, a meno che tu non chieda di saltarla.

Per inviare, usa i pulsanti dell’attività: la chat non invia mai una bozza nella stessa risposta in cui l’ha scritta. Le modifiche che chiedi e che non raggiungono altre persone, come riordinare un documento, vengono applicate subito, senza dover confermare. Tutto ciò che va oltre la tua richiesta aspetta il tuo OK. Un’attività con più passaggi resta aperta finché non sono tutti completati.

Se la tua Machine ha già risposto alla stessa email dallo stesso account e agli stessi destinatari, compresi Cc e Bcc, compare **Hai già risposto** con l’ora. Apri il link per controllare l’attività precedente. Puoi comunque inviare un altro messaggio. La sola corrispondenza dell’oggetto non mostra mai questa nota.

Seleziona **Annulla** accanto a **In attesa di invio** per fermare un messaggio approvato. Resta nell’attività come bozza. Seleziona **Modifica** per riaprirlo. Quando il messaggio mostra **Invio…**, non puoi più annullarlo da qui.

Quando rispondi a un thread di Outlook e lo posticipi, l’attività mostra **Invio…** e **Verifico che sia partito…** mentre Outlook conferma la risposta. Non puoi modificare la risposta durante la verifica. Se Outlook non riesce a confermarla, il thread non viene posticipato. Controlla Outlook prima di inviare di nuovo.

Su un computer, premi Invio o Ctrl+Invio (Cmd+Invio su Mac) per inviare e Maiusc+Invio per andare a capo. Sul telefono, usa il pulsante di invio.

## Se qualcosa non va

Scrivilo nella chat, per esempio «Non è l’amministratore delegato» oppure «Ha lasciato l’azienda». La Machine corregge l’informazione alla fonte: un ruolo, un’azienda, un titolo, la fase di un progetto, il progetto dell’attività o una regola appresa. La chat mostra cosa è cambiato, per esempio «Corretto: il ruolo di Sam è responsabile delle vendite, come indicato nella firma email», insieme a **Annulla**. Annullando viene ripristinato il valore precedente, a meno che nel frattempo non sia cambiato.

Le altre bozze basate sul valore errato vengono riscritte, una alla volta. Nella loro chat compare **Nuova bozza dopo una correzione**. Le bozze che hai modificato o approvato e quelle in fase di invio restano invariate. La risposta indica quante ce ne sono per ciascun tipo.

In una pagina GBrain, cambiano solo le sezioni scritte dalla Machine. Quello che hai scritto tu resta invariato. Se non riesce a capire da dove proviene un’informazione, impara dalla tua nota.

## Modello e ragionamento

Sotto il campo del messaggio, la chat mostra il modello e il livello di ragionamento, per esempio «GPT-6.2 Sol» e «Ragionamento ridotto». Tocca uno dei due per sceglierne un altro solo per questa chat. Le nuove chat usano le impostazioni che hai scelto in **Impostazioni**, **Modello** (vedi [Modello](model.md)).

**Veloce**, in fondo al menu dei modelli, fa rispondere più rapidamente le chat delle attività, a un costo circa doppio (o consumando il doppio del tuo piano). Si applica ai messaggi che invii e a Fallo, in tutte le chat delle tue attività, mai al lavoro in background. È disattivato per impostazione predefinita e non è disponibile per i modelli che non lo supportano.

## Interrompi una risposta

Mentre viene scritta una risposta, **Ferma** compare accanto al pulsante di invio, o al suo posto finché non inizi a scrivere. Premi **Ferma** per interromperla subito e conservare il testo scritto finora, contrassegnato come **Interrotta**. Un messaggio che non era ancora stato letto resta lì e viene preso in considerazione insieme al successivo. Scrivi un nuovo messaggio per continuare oppure tocca **Riprova**.

Se il servizio di IA è sovraccarico o smette di rispondere per un po’, la chat spiega il motivo e riprende da sola. Puoi comunque premere **Ferma** se non vuoi più che continui.

## Aggiungi qualcosa mentre lavora

Ti è venuto in mente qualcosa mentre la tua Machine lavora all’attività? Scrivilo nella chat e invialo, per esempio «Solo persone che possono iniziare prima di marzo». Con GPT-6.1 Terra e GPT-6.2 Sol non ricomincia da capo: legge il tuo messaggio prima del passaggio successivo e continua tenendo conto di quello che ha già trovato.

Nel frattempo, il tuo messaggio resta in fondo alla chat con **Non ancora letto** sotto. Puoi inviarne più di uno: li legge in ordine. Se stava proprio finendo, continua da sola tenendo conto del tuo messaggio.

Con qualsiasi altra IA, come Claude o GPT-6 Luna, o mentre OpenClaw svolge il lavoro, il tuo messaggio interrompe il lavoro, che riparte subito tenendo conto del messaggio e di quello che aveva già trovato.

Un messaggio non equivale mai a un sì all’invio. Se una bozza cambia in seguito al messaggio, aspetta di nuovo il tuo OK. Se qualcosa è già stato inviato, la chat te lo dice.

## Aggiungi file

Su un computer, fai clic sulla graffetta, incolla uno screenshot o trascina i file nella chat. Su un telefono o tablet, tocca **+** accanto al campo del messaggio:

- **Fotocamera** apre la fotocamera nell’app. Scatta una o più foto, poi tocca il segno di spunta. Se non è possibile aprirla nell’app, si apre la fotocamera del telefono.
- **Foto** apre le tue foto.
- **File** apre i file.

Ogni file compare sopra il campo del messaggio. Tocca × per rimuoverlo. Non viene inviato nulla finché non invii il messaggio. Puoi inviare un messaggio con solo file.

- Le immagini (PNG, JPEG, GIF, WebP) fino a 5 MB vengono inviate al modello come immagini.
- PDF, file di testo, fogli di calcolo (CSV) e file di Office fino a 10 MB: la Machine li legge e può allegarli a una bozza.
- Fino a 5 file per messaggio.

I file restano sulla tua Machine, cifrati come i tuoi messaggi. I file che aggiungi ma non invii vengono rimossi dopo un giorno. Puoi allegare file anche a una nuova attività da **Nuova attività** (vedi [Creane una tu](cards.md#make-one-yourself)).
