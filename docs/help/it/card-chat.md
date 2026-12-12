---
title: Chat dell’attività
area: cards
summary: Fai domande su un’attività o modifica la sua bozza nella chat associata.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: da64992ae7aec8b6
---
## Apri la chat

Tocca **Chat** sull’attività oppure selezionala dall’elenco nella barra laterale. Tocca o fai clic sul titolo per modificarlo.

Se un’attività prevede una scelta per ogni elemento, come **Tieni** o **Disdici** per ogni abbonamento, le opzioni sono disponibili anche nella chat.

## Email nella chat

Ogni email mostra solo le novità. I messaggi precedenti citati sono raccolti sotto **Messaggi precedenti**. **Leggi il thread** apre le email per intero.

## Cosa ha fatto

Mentre lavora, sopra la casella dei messaggi compare **Ci sto lavorando…** e nella chat appaiono i puntini di digitazione. Se usa il browser, compare anche una piccola immagine della pagina.

Le azioni di ogni esecuzione sono riepilogate in una riga discreta con un conteggio, ad esempio «Controllati 12 elementi». Aprila per vedere ogni tipo di passaggio una sola volta, con il relativo numero: «Usato il browser su example.com · 7». Viene indicato il sito, mai l’indirizzo, un comando o un file.

Con Claude Code, i passaggi non compaiono nella chat mentre lavora. Sopra i puntini di digitazione viene mostrato solo il passaggio più recente, ad esempio «Lettura delle email», senza nulla sopra la casella dei messaggi.

Se si ferma per farti una domanda, anche questa compare in una riga discreta, ad esempio «Domanda: inviarlo oggi o lunedì?». Sotto, il tuo messaggio mostra solo la risposta.

## Cosa chiedere

Prima che tu scriva, la chat può proporti fino a tre suggerimenti basati sull’attività, ad esempio «Proponi martedì alle 10:00». Tocca un suggerimento per inserirlo nella casella dei messaggi, poi invialo o modificalo. Se non ci sono suggerimenti adatti, non ne viene mostrato nessuno.

- Per chiedere informazioni sul thread, sulle persone o sul contesto: «Cosa mi hanno chiesto l’ultima volta?»
- Per modificare la bozza: «Rendila più breve» oppure «Indica la nuova data».

Una domanda riceve una risposta e non modifica la bozza. Per inviare un messaggio, usa i pulsanti dell’attività: la chat non invia mai una bozza nella stessa risposta in cui l’ha scritta. Le modifiche che chiedi e che non raggiungono altre persone, come sistemare un documento, vengono applicate subito, senza un’ulteriore conferma. Tutto ciò che va oltre la tua richiesta resta in attesa della tua approvazione. Se un’attività ha più di un passaggio, resta aperta finché non sono stati completati tutti.

Scegli **Annulla** accanto a **In attesa di invio** per interrompere l’invio di un messaggio approvato. Il messaggio resta nell’attività come bozza. Scegli **Modifica** per riaprirlo. Quando compare **Invio…**, è troppo tardi per annullarlo da qui.

Quando rispondi a un thread di Outlook e lo posticipi, nell’attività compaiono **Invio…** e **Verifico che sia partito…** mentre Outlook conferma la risposta. Non puoi modificarla durante la verifica. Se Outlook non riesce a confermarla, il thread non viene posticipato. Controlla Outlook prima di inviare di nuovo.

Su un computer, premi Invio o Ctrl+Invio (Cmd+Invio su Mac) per inviare, oppure Maiusc+Invio per andare a capo. Sul telefono, usa il pulsante di invio.

## Quando qualcosa non va

Dillo nella chat, ad esempio «Non è l’amministratore delegato» oppure «Ha lasciato l’azienda». The Machine corregge il dato alla fonte: un ruolo, un’azienda, un titolo, la fase di un progetto, il progetto dell’attività o una regola appresa. La chat mostra cosa è cambiato, ad esempio «Corretto: il ruolo di Sam è Responsabile vendite, in base alla firma nell’email», con **Annulla**. Annulla ripristina il valore precedente, a meno che non sia cambiato nel frattempo.

Le altre bozze basate sul valore errato vengono riscritte, una alla volta. Nella chat compare **Nuova bozza dopo una correzione**. Le bozze che hai modificato o approvato, e quelle in fase di invio, restano invariate. La risposta indica quante ce ne sono per ogni categoria.

In una pagina GBrain cambia solo la sezione creata da The Machine. Ciò che hai scritto resta invariato. Se non riesce a capire da dove proviene un’informazione, la apprende dalla tua nota.

## Modello e ragionamento

Sotto la casella dei messaggi, la chat mostra il modello e il livello di ragionamento, ad esempio «GPT-6.2 Sol» e «Ragionamento basso». Tocca uno dei due per sceglierne un altro, solo per questa chat. Le nuove chat usano le impostazioni che hai scelto in **Impostazioni**, **Modello** (vedi [Modello](model.md)).

**Veloce**, in fondo al menu dei modelli, fa rispondere più rapidamente le chat delle attività, a circa il doppio del costo (o del consumo del tuo piano). Si applica ai messaggi che invii e a Fallo, in tutte le chat delle tue attività, mai al lavoro in background. È disattivata per impostazione predefinita e non è selezionabile per i modelli che non la supportano.

## Interrompi una risposta

Mentre viene scritta una risposta, il pulsante di invio diventa **Ferma**. Interrompi subito la risposta e conserva quanto scritto fino a quel momento, contrassegnato come **Interrotta**. Scrivi un nuovo messaggio per continuare oppure tocca **Riprova**.

## Aggiungi file

Tocca la graffetta, incolla uno screenshot o trascina i file nella chat. Ogni file compare sopra la casella dei messaggi. Tocca × per rimuoverlo. Puoi inviare un messaggio composto solo da file.

- Le immagini (PNG, JPEG, GIF, WebP) fino a 5 MB vengono inviate al modello come immagini.
- I PDF, i file di testo, i fogli di calcolo (CSV) e i file di Office fino a 10 MB vengono letti da The Machine e possono essere allegati a una bozza.
- Puoi allegare fino a 5 file per messaggio.

I file restano sulla tua Machine, crittografati come i tuoi messaggi. I file che aggiungi ma non invii vengono eliminati dopo un giorno. Puoi allegare file anche a una nuova attività, da **Nuova attività** (vedi [Crea un’attività](cards.md#make-one-yourself)).
