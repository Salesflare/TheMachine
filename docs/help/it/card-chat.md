---
title: Chat dell’attività
area: cards
summary: Fai domande su un’attività o modifica la sua bozza, in una chat dedicata a quell’attività.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 8114d7232ea6409c
---
## Apri la chat

Tocca **Chat** sull’attività oppure selezionala nell’elenco della barra laterale. Tocca o fai clic sul titolo per modificarlo.

Se un’attività prevede una scelta per ogni elemento, come **Tieni** o **Disdici** per ogni abbonamento, le stesse opzioni compaiono anche nella chat.

## Email nella chat

Ogni email mostra solo le informazioni nuove. I messaggi precedenti citati nell’email sono raccolti sotto **Messaggi precedenti**. **Leggi il thread** apre le email per intero.

## Cosa ha fatto

Mentre lavora, sopra la casella dei messaggi compare **Ci sto lavorando…** e nella chat vedi i puntini di digitazione. Quando usa il browser, compare anche una piccola immagine della pagina.

Le attività svolte in ogni esecuzione sono riassunte in una riga discreta con un conteggio progressivo, per esempio «Controllati 12 elementi». Aprila per vedere ogni tipo di passaggio una volta sola, con il numero di volte: «Usato il browser su example.com · 7». Viene indicato il nome del sito, mai l’indirizzo, un comando o un file.

Con Claude Code, i passaggi non compaiono nella chat mentre lavora. Sopra i puntini di digitazione compare invece l’ultimo passaggio, per esempio «Lettura delle email», e non compare nulla sopra la casella dei messaggi.

Se si ferma per farti una domanda, anche questa compare in una riga discreta, per esempio «Ha chiesto: inviarlo oggi o lunedì?». Il tuo messaggio sotto mostra solo la tua risposta.

I posticipi consecutivi da Todoist, TickTick, Microsoft To Do o Google Tasks sono raccolti in un’unica riga nella chat. Aprila per vedere l’ora e la fonte di ciascuno.

## Cosa chiedere

Prima che scrivi, la chat può suggerirti fino a tre opzioni da toccare, create a partire da questa attività, come «Proponi martedì alle 10:00». Toccane una per inserirla nella casella dei messaggi, dove puoi inviarla o modificarla. Se non c’è nulla di specifico da suggerire, non ne comparirà nessuna.

- Per chiedere informazioni sulla conversazione, sulle persone o sul contesto: «Cosa avevano chiesto l’ultima volta?»
- Per modificare la bozza: «Accorciala» oppure «Indica la nuova data».

Una domanda riceve risposta e non modifica la bozza. Per inviare, usa i pulsanti dell’attività: la chat non invia mai una bozza nella stessa risposta in cui l’ha scritta. Le modifiche che chiedi e che non raggiungono altre persone, come sistemare un documento, vengono applicate subito, senza una conferma in più. Qualsiasi cosa vada oltre la tua richiesta aspetta il tuo via libera. Un’attività con più di un passaggio resta aperta finché non sono tutti completati.

Scegli **Annulla** accanto a **In attesa di invio** per fermare un messaggio approvato. Resta nell’attività come bozza. Scegli **Modifica** per riaprirlo. Quando il messaggio mostra **Invio…**, è troppo tardi per annullarlo da qui.

Quando rispondi a una conversazione di Outlook e la posticipi, l’attività mostra **Invio…** e **Verifico che sia partito…** mentre Outlook conferma la risposta. Durante la verifica non puoi modificare la risposta. Se Outlook non riesce a confermarla, la conversazione non viene posticipata. Controlla Outlook prima di inviare di nuovo.

Su un computer, premi Enter o Ctrl+Enter (Cmd+Enter su Mac) per inviare e Shift+Enter per andare a capo. Sul telefono, usa il pulsante di invio.

## Se qualcosa non va

Scrivilo nella chat, per esempio «Non è il CEO» o «Ha lasciato l’azienda». La Machine corregge l’informazione alla fonte: un ruolo, un’azienda, un titolo, la fase di un progetto, il progetto dell’attività o una regola che ha imparato. La chat mostra cosa è cambiato, per esempio «Corretto: il ruolo di Sam è Head of Sales, in base alla firma email», con **Annulla**. Annulla ripristina il valore precedente, a meno che non sia cambiato nel frattempo.

Le altre bozze basate sul valore errato vengono ricreate, una alla volta. Nella chat compare **Rielaborazione della bozza dopo una correzione**. Le bozze che hai modificato o approvato, e quelle in fase di invio, restano come sono. La risposta indica quante ce ne sono per ciascun tipo.

In una pagina GBrain, cambia solo la sezione della Machine. Quello che hai scritto lì resta invariato. Se non riesce a capire da dove viene un’informazione, la impara dalla tua nota.

## Modello e ragionamento

Sotto la casella dei messaggi, la chat mostra il modello e il livello di ragionamento, per esempio «GPT-6.2 Sol» e «Ragionamento basso». Tocca uno dei due per sceglierne un altro, solo per questa chat. Le nuove chat usano le impostazioni scelte in **Impostazioni**, **Modello** (vedi [Modello](model.md)).

**Veloce**, in fondo al menu dei modelli, fa rispondere più rapidamente le chat delle attività, con un costo circa doppio (o consumando circa il doppio del tuo piano). Vale per i messaggi che invii e per Fallo, in tutte le chat delle tue attività, mai per il lavoro in background. È disattivato per impostazione predefinita e non è disponibile per i modelli che non lo supportano.

## Interrompi una risposta

Mentre viene scritta una risposta, il pulsante di invio diventa **Ferma**. Fermala per interromperla subito e conservare quanto scritto fino a quel momento, contrassegnato come **Interrotta**. Scrivi un nuovo messaggio per continuare oppure tocca **Riprova**.

## Aggiungi file

Tocca la graffetta, incolla uno screenshot o trascina i file nella chat. Ogni file compare sopra la casella dei messaggi e tocca × per rimuoverlo. Un messaggio può contenere solo file.

- Le immagini (PNG, JPEG, GIF, WebP) fino a 5 MB vengono inviate al modello come immagini.
- PDF, file di testo, fogli di calcolo (CSV) e file Office fino a 10 MB: la Machine li legge e può allegarli a una bozza.
- Fino a 5 file per messaggio.

I file restano sulla tua Machine, protetti con la stessa crittografia dei tuoi messaggi. I file che aggiungi ma non invii vengono rimossi dopo un giorno. Puoi aggiungere file anche a una nuova attività, da **Nuova attività** (vedi [Creane una tu](cards.md#make-one-yourself)).
