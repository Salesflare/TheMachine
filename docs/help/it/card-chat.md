---
title: Chat attività
area: cards
summary: Fai domande su un’attività o modifica la sua bozza nella chat associata.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 6bd2543e277db31e
---
## Apri la chat

Premi **Chat** sull’attività oppure selezionala nell’elenco nella barra laterale. Tocca o fai clic sul titolo per modificarlo.

Se per ogni elemento di un’attività c’è una scelta, come **Tieni** o **Disdici** per ogni abbonamento, trovi quelle opzioni anche nella chat.

## Email nella chat

Ogni email mostra solo le novità. I messaggi precedenti citati sono raccolti sotto **Messaggi precedenti**. **Leggi il thread** apre le email per intero.

## Cosa ha fatto

Mentre lavora, sopra la casella del messaggio compare **Ci sto lavorando…** e nella chat vedi i puntini di digitazione. Quando usa il browser, compare anche una piccola immagine della pagina.

Le attività svolte in ogni esecuzione compaiono in una sola riga discreta, con un conteggio, per esempio «Controllati 12 elementi». Aprila per vedere ogni tipo di passaggio una volta, con il numero di volte in cui è stato eseguito: «Usato il browser su example.com · 7». Indica il nome del sito, mai l’indirizzo, un comando o un file.

Con Claude Code, i passaggi non compaiono nella chat mentre lavora. L’ultimo passaggio compare invece sopra i puntini di digitazione, per esempio «Lettura delle email», e sopra la casella del messaggio non compare nulla.

Se si ferma per chiederti qualcosa, anche la domanda compare in una riga discreta, per esempio «Ha chiesto: inviarlo oggi o lunedì?». Il tuo messaggio sotto mostra solo la tua risposta.

## Cosa chiedere

Prima che tu scriva, la chat può suggerirti fino a tre messaggi basati su questa attività, per esempio «Proponi invece martedì alle 10:00». Toccane uno per inserirlo nella casella del messaggio, poi invialo o modificalo. Se non c’è nulla di specifico da suggerire, non ne compare nessuno.

- Sul thread, sulle persone o sul contesto: «Cosa hanno chiesto l’ultima volta?»
- Per modificare la bozza: «Accorciala» o «Indica la nuova data».

Una domanda riceve una risposta e non modifica la bozza. Per inviare, usa i pulsanti dell’attività: la chat non invia mai una bozza nella stessa risposta in cui l’ha scritta. Le modifiche che chiedi e che non raggiungono nessun altro, come ripulire un documento, vengono applicate subito, senza chiederti un’ulteriore conferma. Tutto ciò che va oltre la tua richiesta resta in attesa del tuo OK. Un’attività con più di un passaggio resta aperta finché non sono stati completati tutti.

Su un computer, premi Invio o Ctrl+Invio (Cmd+Invio su Mac) per inviare, oppure Maiusc+Invio per andare a capo. Sul telefono, usa il pulsante di invio.

## Quando c’è qualcosa che non va

Dillo nella chat, per esempio «Non è l’amministratore delegato» o «Ha lasciato l’azienda». The Machine corregge l’informazione alla fonte: un ruolo, un’azienda, un titolo, la fase di un progetto, il progetto dell’attività o una regola che ha imparato. La chat mostra cosa è cambiato, per esempio «Corretto: il ruolo di Sam è responsabile vendite, come indicato nella firma email», con **Annulla**. Annulla ripristina il valore precedente, a meno che non sia cambiato nel frattempo.

Le altre bozze basate sul valore errato vengono riscritte come bozze, una alla volta. Nella chat compare **Nuova bozza dopo una correzione**. Le bozze che hai modificato o approvato e quelle in fase di invio restano invariate. La risposta indica quante sono per ciascun tipo.

In una pagina GBrain, cambiano solo le sezioni di The Machine. Quello che hai scritto tu resta invariato. Se non riesce a capire da dove proviene un’informazione, la impara dalla tua nota.

## Modello e ragionamento

Sotto la casella del messaggio, la chat mostra il modello e il livello di ragionamento, per esempio «GPT-6.2 Sol» e «Ragionamento basso». Tocca uno dei due per sceglierne un altro, solo per questa chat. Le nuove chat usano le impostazioni che hai scelto in **Impostazioni**, **Modello** (vedi [Modello](model.md)).

**Veloce**, in fondo al menu del modello, fa rispondere più in fretta le chat delle attività, a un costo circa doppio (o consumando il doppio del tuo piano). Si applica ai messaggi che invii e a Fallo, in tutte le chat delle tue attività, mai al lavoro in background. È disattivato per impostazione predefinita e non è disponibile per i modelli che non lo supportano.

## Interrompi una risposta

Mentre viene scritta una risposta, il pulsante di invio diventa **Ferma**. Toccalo per interromperla subito e conservare quanto scritto fino a quel momento, contrassegnato come **Interrotta**. Scrivi un nuovo messaggio per continuare oppure tocca **Riprova**.

## Aggiungi file

Tocca la graffetta, incolla uno screenshot o trascina i file nella chat. Ogni file compare sopra la casella del messaggio. Tocca × per rimuoverlo. Un messaggio può contenere solo file.

- Le immagini (PNG, JPEG, GIF, WebP) fino a 5 MB vengono inviate al modello come immagini.
- PDF, file di testo, fogli di calcolo (CSV) e file di Office fino a 10 MB: The Machine li legge e può allegarli a una bozza.
- Fino a 5 file per messaggio.

I file restano sulla tua Machine, crittografati come i tuoi messaggi. I file che aggiungi ma non invii vengono rimossi dopo un giorno. Puoi aggiungere file anche a una nuova attività da **Nuova attività** (vedi [Creane una tu](cards.md#make-one-yourself)).
