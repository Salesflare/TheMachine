---
title: Chat dell’attività
area: cards
summary: Fai domande su un’attività o modifica la bozza nella chat associata a quell’attività.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: e4ef3ed5d4f91f78
---
## Apri la chat

Premi **Chat** sull’attività oppure selezionala nell’elenco nella barra laterale. Tocca o fai clic sul titolo per modificarlo.

Anche la chat di un’attività che prevede una scelta per ogni elemento, come **Tieni** o **Disdici** per ogni abbonamento, mostra queste opzioni.

## Email nella chat

Ogni email mostra solo le informazioni nuove. I messaggi precedenti citati sono raccolti sotto **Messaggi precedenti**. **Leggi il thread** apre le email per intero.

## Cosa ha fatto

Mentre lavora, sopra la casella del messaggio compare **Ci sto lavorando…** e nella chat vedi i puntini di digitazione. Quando usa il browser, compare anche una piccola immagine della pagina.

Le operazioni di ogni esecuzione vengono riassunte in un’unica riga discreta con un conteggio, per esempio «Controllati 12 elementi». Aprila per vedere ogni tipo di passaggio una volta sola, con il relativo conteggio: «Usato il browser su example.com · 7». La riga indica il sito, mai l’indirizzo, un comando o un file.

Con Claude Code, i passaggi non compaiono nella chat mentre lavora. Sopra i puntini di digitazione viene mostrato invece l’ultimo passaggio, per esempio «Lettura delle email», mentre sopra la casella del messaggio non compare nulla.

Quando si ferma per farti una domanda, anche la domanda compare in una riga discreta, per esempio «Ha chiesto: inviarlo oggi o lunedì?». Sotto, il tuo messaggio mostra solo la tua risposta.

Le posticipazioni consecutive da Todoist, TickTick, Microsoft To Do o Google Tasks vengono raccolte in un’unica riga nella chat. Aprila per vedere l’ora e la fonte di ciascuna.

## Cosa chiedere

Prima che tu scriva, la chat può suggerirti fino a tre opzioni da selezionare, basate sull’attività, per esempio «Proponi martedì alle 10:00». Selezionandone una, la inserisci nella casella del messaggio, dove puoi inviarla o modificarla. Se non ci sono suggerimenti pertinenti, non ne viene mostrato nessuno.

- Per chiedere informazioni sulla conversazione, sulle persone o sul contesto: «Cosa hanno chiesto l’ultima volta?»
- Per modificare la bozza: «Rendila più breve» oppure «Aggiungi la nuova data».

Una domanda riceve una risposta e non modifica la bozza. L’invio si gestisce con i pulsanti dell’attività: la chat non invia mai una bozza nella stessa risposta in cui l’ha scritta. Le modifiche che chiedi e che non coinvolgono altre persone, come sistemare un documento, vengono applicate subito, senza chiederti un’ulteriore conferma. Per tutto ciò che va oltre la tua richiesta, aspetta la tua conferma. Un’attività con più passaggi resta aperta finché non sono stati completati tutti.

Seleziona **Annulla** accanto a **In attesa di invio** per bloccare un messaggio approvato. Il messaggio resta nell’attività come bozza. Seleziona **Modifica** per riaprirlo. Quando compare **Invio…**, è troppo tardi per annullarlo da qui.

Quando rispondi a una conversazione di Outlook e la posticipi, nell’attività compaiono **Invio…** e **Verifico che sia partito…** mentre Outlook conferma la risposta. Non puoi modificarla durante la verifica. Se Outlook non riesce a confermarne l’invio, la conversazione non viene posticipata. Controlla Outlook prima di inviarla di nuovo.

Su un computer, premi Invio o Ctrl+Invio (Cmd+Invio su Mac) per inviare e Maiusc+Invio per andare a capo. Sul telefono, usa il pulsante di invio.

## Se qualcosa non va

Segnala il problema nella chat, per esempio: «Non è il CEO» oppure «Ha lasciato l’azienda». La Machine corregge l’informazione all’origine: un ruolo, un’azienda, un titolo, la fase di un progetto, il progetto dell’attività o una regola appresa. La chat mostra cosa è cambiato, per esempio «Corretto: il ruolo di Sam è Head of Sales, come indicato nella firma email», con **Annulla**. Annullando, ripristini il valore precedente, a meno che nel frattempo non sia cambiato.

Le altre bozze basate sul valore errato vengono riscritte, una alla volta. Nella chat compare **Rigenerazione della bozza dopo una correzione**. Le bozze che hai modificato o approvato e quelle in fase di invio non cambiano. La risposta indica quante bozze ci sono per ciascun tipo.

In una pagina GBrain, cambia solo la sezione di The Machine. Quello che hai scritto resta invariato. Se non riesce a capire da dove proviene un’informazione, la apprende invece dalla tua nota.

## Modello e ragionamento

Sotto la casella del messaggio, la chat mostra il modello e il livello di ragionamento, per esempio «GPT-6.2 Sol» e «Ragionamento basso». Tocca uno dei due per sceglierne un altro, solo per questa chat. Le nuove chat usano le impostazioni che hai scelto in **Impostazioni**, alla voce **Modello** (vedi [Modello](model.md)).

**Veloce**, in fondo al menu del modello, fa rispondere più rapidamente le chat delle attività, a un costo circa doppio (oppure consumando il doppio del tuo piano). Si applica ai messaggi che invii e a **Fallo** in tutte le chat delle attività, mai al lavoro in background. È disattivato per impostazione predefinita e non è disponibile per i modelli che non lo supportano.

## Interrompi una risposta

Mentre viene scritta una risposta, il pulsante di invio diventa **Ferma**. Seleziona Ferma per interromperla subito e conservare il testo scritto fino a quel momento, contrassegnato come **Interrotta**. Scrivi un nuovo messaggio per continuare oppure seleziona **Riprova**.

Se il servizio di IA è sovraccarico o smette di rispondere per qualche istante, la chat ti spiega il motivo e riprende da sola. Puoi comunque premere **Ferma** se non vuoi più che continui.

## Aggiungi file

Tocca la graffetta, incolla uno screenshot o trascina i file nella chat. Ogni file compare sopra la casella del messaggio. Tocca × per rimuoverlo. Puoi inviare un messaggio composto solo da file.

- Le immagini (PNG, JPEG, GIF, WebP) fino a 5 MB vengono inviate al modello come immagini.
- I PDF, i file di testo, i fogli di calcolo (CSV) e i file di Office fino a 10 MB vengono letti da The Machine e possono essere allegati a una bozza.
- Puoi allegare fino a 5 file per messaggio.

I file restano sulla tua Machine, cifrati come i tuoi messaggi. I file che aggiungi ma non invii vengono eliminati dopo un giorno. Puoi allegare file anche a una nuova attività da **Nuova attività** (vedi [Creane una tu](cards.md#make-one-yourself)).
