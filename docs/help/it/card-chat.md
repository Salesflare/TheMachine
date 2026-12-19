---
title: Chat dell’attività
area: cards
summary: Fai domande su un’attività o modifica la bozza nella chat associata.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: b11640313619593c
---
## Aprila

Tocca **Chat** sull’attività oppure selezionala nell’elenco della barra laterale. Tocca o fai clic sul titolo per modificarlo.

Se per ogni elemento dell’attività puoi scegliere, per esempio **Tieni** o **Disdici** per ogni abbonamento, le stesse opzioni compaiono anche nella chat.

## Email nella chat

Ogni email mostra solo le novità. I messaggi precedenti citati sono raccolti sotto **Messaggi precedenti**. **Leggi il thread** apre le email per intero.

## Cosa ha fatto

Mentre lavora, sopra la casella dei messaggi compare **Ci sto lavorando…** e nella chat vedi i puntini di digitazione. Quando usa il browser, compare anche una piccola immagine della pagina.

Le azioni svolte in ogni esecuzione compaiono su un’unica riga discreta, con un conteggio, per esempio «Controllati 12 elementi». Apri la riga per vedere ogni tipo di passaggio una volta sola, con il relativo numero di occorrenze: «Usato il browser su example.com · 7». Viene indicato il nome del sito, mai l’indirizzo, un comando o un file.

Con Claude Code, durante il lavoro i passaggi non compaiono nella chat. Al loro posto, sopra i puntini di digitazione compare l’ultimo passaggio, per esempio «Lettura della posta», e sopra la casella dei messaggi non appare nulla.

Quando si ferma per farti una domanda, anche questa compare su una riga discreta, per esempio «Ha chiesto: inviarla oggi o lunedì?». Sotto, il tuo messaggio mostra solo la risposta.

I posticipi consecutivi provenienti da Todoist, TickTick, Microsoft To Do o Google Tasks sono raccolti su un’unica riga nella chat. Aprila per vedere l’ora e la fonte di ciascuno.

## Cosa chiedere

Prima che tu scriva, la chat può suggerire fino a tre messaggi basati su questa attività, per esempio «Proponi martedì alle 10:00». Tocca un suggerimento per inserirlo nella casella dei messaggi, dove puoi inviarlo o modificarlo. Se non ci sono suggerimenti pertinenti, non ne viene mostrato nessuno.

- Per chiedere informazioni sul thread, sulle persone o sul contesto: «Cosa mi hanno chiesto l’ultima volta?»
- Per modificare la bozza: «Rendila più breve» o «Cita la nuova data».

Una domanda riceve una risposta e non modifica la bozza. Per inviare, usa i pulsanti dell’attività: la chat non invia mai una bozza nella stessa risposta in cui l’ha scritta. Se chiedi una modifica che non raggiunge altre persone, come una pulizia in un documento, viene applicata subito, senza chiederti un’ulteriore conferma. Per tutto ciò che va oltre la tua richiesta, aspetta la tua approvazione. Se un’attività ha più di un passaggio, resta aperta finché non sono stati completati tutti.

Se la tua Machine ha già inviato una risposta alla stessa email dallo stesso account alle stesse persone, incluse quelle in Cc e Bcc, compare **Risposta già inviata** con l’ora. Apri il link per controllare l’attività precedente. Puoi comunque inviare un’altra risposta. La sola corrispondenza dell’oggetto non attiva mai l’avviso.

Scegli **Annulla** accanto a **In attesa di invio** per fermare un messaggio approvato. Il messaggio resta nell’attività come bozza. Scegli **Modifica** per riaprirlo. Quando compare **Invio…**, è troppo tardi per annullare da qui.

Quando rispondi a un thread di Outlook e lo posticipi, nell’attività compaiono **Invio…** e **Verifico che sia partito…** mentre Outlook conferma l’invio della risposta. Durante il controllo non puoi modificarla. Se Outlook non riesce a confermare l’invio, il thread non viene posticipato. Controlla Outlook prima di inviare di nuovo.

Su un computer, Invio o Ctrl+Invio (Cmd+Invio su Mac) invia il messaggio, mentre Maiusc+Invio va a capo. Sul telefono, usa il pulsante di invio.

## Se qualcosa non va

Dillo nella chat, per esempio «Non è il CEO» o «Ha lasciato l’azienda». La Machine corregge il dato alla fonte: un ruolo, un’azienda, un titolo, la fase di un progetto, il progetto dell’attività o una regola che ha appreso. La chat mostra cosa è cambiato, per esempio «Corretto: il ruolo di Sam è Head of Sales, in base alla firma email», con **Annulla**. Annullando, ripristini il valore precedente, a meno che non sia cambiato nel frattempo.

Le altre bozze basate sul valore errato vengono riscritte una alla volta. Nella chat compare **Nuova bozza in preparazione dopo una correzione**. Le bozze che hai modificato o approvato, e quelle in fase di invio, non cambiano. La risposta indica quante sono per ciascun tipo.

In una pagina di GBrain, cambia solo la sezione della Machine. Quello che hai scritto resta invariato. Se non riesce a capire da dove proviene un’informazione, la usa per imparare dalla tua nota.

## Modello e ragionamento

Sotto la casella dei messaggi, la chat mostra il modello e il livello di ragionamento, per esempio «GPT-6.2 Sol» e «Ragionamento basso». Tocca uno dei due per sceglierne un altro solo per questa chat. Le nuove chat usano le impostazioni che hai scelto in **Impostazioni**, **Modello** (vedi [Modello](model.md)).

**Veloce**, in fondo al menu dei modelli, permette alle chat delle attività di rispondere più rapidamente, con un costo circa doppio (oppure consumando il doppio del tuo piano). Si applica ai messaggi che invii e a Fallo, in tutte le chat delle tue attività, ma non al lavoro in background. È disattivato per impostazione predefinita e non è disponibile per i modelli che non lo supportano.

## Interrompere una risposta

Mentre viene scritta una risposta, il pulsante di invio diventa **Ferma**. Toccalo per interromperla subito e conservare il testo scritto fino a quel momento, contrassegnato come **Interrotta**. Scrivi un nuovo messaggio per continuare oppure tocca **Riprova**.

Se il servizio di IA è sovraccarico o smette di rispondere per poco, la chat spiega il motivo e riprende da sola. Puoi comunque premere **Ferma** se non vuoi più che continui.

## Aggiungere file

Tocca la graffetta, incolla uno screenshot o trascina i file nella chat. Ogni file compare sopra la casella dei messaggi. Tocca × per rimuoverlo. Puoi inviare un messaggio composto solo da file.

- Le immagini (PNG, JPEG, GIF, WebP) fino a 5 MB vengono inviate al modello come immagini.
- PDF, file di testo, fogli di calcolo (CSV) e file di Office fino a 10 MB: la Machine li legge e può allegarli a una bozza.
- Puoi allegare fino a 5 file per messaggio.

I file restano sulla tua Machine, cifrati come i tuoi messaggi. I file che aggiungi ma non invii vengono rimossi dopo un giorno. Puoi aggiungere file anche a una nuova attività, da **Nuova attività** (vedi [Creane una tu](cards.md#make-one-yourself)).
