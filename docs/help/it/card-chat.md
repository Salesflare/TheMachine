---
title: Chat dell’attività
area: cards
summary: Fai domande su un’attività o modifica la sua bozza in una chat dedicata.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 2999742c9ce20389
---
## Apri la chat

Premi **Chat** sull’attività o selezionala nell’elenco della barra laterale. Tocca o fai clic sul titolo per modificarlo.

Un’attività con una scelta per ogni elemento, come **Tieni** o **Disdici** per ogni abbonamento, mostra anche queste opzioni nella chat.

## Email nella chat

Ogni email mostra solo le novità. I messaggi precedenti citati sono raccolti sotto **Messaggi precedenti**. **Leggi il thread** apre le email per intero.

## Cosa ha fatto

Mentre lavora, sopra la casella del messaggio appare **Ci sto lavorando…** e nella chat vedi i puntini di digitazione. Quando usa il browser, viene mostrata anche una piccola immagine della pagina.

Le operazioni di ogni esecuzione sono riassunte in un’unica riga discreta con un conteggio, per esempio «Controllati 12 elementi». Aprila per vedere ogni tipo di passaggio una volta sola, con il relativo conteggio: «Usato il browser su example.com · 7». Indica il nome del sito, mai l’indirizzo, un comando o un file.

Con Claude Code, i passaggi non compaiono nella chat mentre lavora. L’ultimo passaggio appare sopra i puntini di digitazione, per esempio «Lettura delle email», e sopra la casella del messaggio non compare nulla.

Quando si ferma per chiederti qualcosa, anche la domanda appare in una riga discreta, per esempio «Ha chiesto: inviarlo oggi o lunedì?». Sotto, il tuo messaggio mostra solo la tua risposta.

I posticipi consecutivi da Todoist, Microsoft To Do o Google Tasks condividono una riga nella chat. Aprila per vedere l’orario e la fonte di ciascuno.

## Cosa chiedere

Prima che tu scriva, la chat può suggerirti fino a tre opzioni basate sull’attività, per esempio «Proponi martedì alle 10:00». Toccane una per inserirla nella casella del messaggio, poi inviala o modificala. Se non ci sono suggerimenti pertinenti, non ne vedrai.

- Per chiedere informazioni sul thread, sulle persone o sul contesto: «Cosa hanno chiesto l’ultima volta?»
- Per modificare la bozza: «Accorciala» o «Menziona la nuova data».

A una domanda ricevi una risposta e la bozza resta invariata. L’invio è gestito dai pulsanti dell’attività: la chat non invia mai una bozza nella stessa risposta in cui l’ha scritta. Se chiedi una modifica che non raggiunge nessun altro, come sistemare un documento, viene applicata subito, senza chiederti di confermarla. Per qualsiasi operazione che vada oltre la tua richiesta, aspetta la tua approvazione. Un’attività con più di un passaggio resta aperta finché non sono completati tutti.

Seleziona **Annulla** accanto a **In attesa di invio** per interrompere un messaggio approvato. Resta nell’attività come bozza. Seleziona **Modifica** per riaprirlo. Quando il messaggio mostra **Invio…**, è troppo tardi per annullarlo da qui.

Quando rispondi a un thread di Outlook e lo posticipi, l’attività mostra **Invio…** e **Verifico che sia partito…** mentre Outlook conferma la risposta. Non puoi modificarla durante il controllo. Se Outlook non riesce a confermare l’invio, il thread non viene posticipato. Controlla Outlook prima di inviare di nuovo.

Su un computer, premi Invio o Ctrl+Invio (Cmd+Invio su Mac) per inviare, e Maiusc+Invio per andare a capo. Sul telefono, usa il pulsante di invio.

## Se qualcosa non va

Segnalalo nella chat, per esempio «Non è l’amministratore delegato» o «Ha lasciato l’azienda». The Machine corregge l’informazione alla fonte: un ruolo, un’azienda, un titolo, la fase di un progetto, il progetto dell’attività o una regola appresa. La chat mostra cosa è cambiato, per esempio «Corretto: il ruolo di Sam è responsabile vendite, in base alla firma email», con **Annulla**. Annullando, ripristini il valore precedente, a meno che non sia cambiato nel frattempo.

Le altre bozze basate sul valore errato vengono riscritte, una alla volta. Nella chat compare **Riscrittura della bozza dopo una correzione**. Le bozze che hai modificato o approvato e quelle in fase di invio restano invariate. La risposta indica quante bozze ci sono per ogni tipo.

In una pagina GBrain, cambia solo la sezione di The Machine. Quello che hai scritto resta invariato. Se non riesce a capire da dove proviene un’informazione, la apprende dalla tua nota.

## Modello e ragionamento

Sotto la casella del messaggio, la chat mostra il modello e il livello di ragionamento, per esempio «GPT-6.2 Sol» e «Ragionamento basso». Tocca uno dei due per sceglierne un altro, solo per questa chat. Le nuove chat usano le impostazioni che hai scelto in **Impostazioni**, **Modello** (vedi [Modello](model.md)).

**Veloce**, in fondo al menu dei modelli, fa rispondere più rapidamente le chat delle attività, a circa il doppio del costo (o usando il doppio del tuo piano). Si applica ai messaggi che invii e a Fallo, in tutte le chat delle tue attività, mai al lavoro in background. È disattivato per impostazione predefinita e non è disponibile per i modelli che non lo supportano.

## Interrompi una risposta

Mentre viene scritta una risposta, il pulsante di invio diventa **Ferma**. Ferma la risposta subito e conserva quanto scritto fino a quel momento, con l’etichetta **Interrotta**. Scrivi un nuovo messaggio per continuare oppure tocca **Riprova**.

## Aggiungi file

Tocca la graffetta, incolla uno screenshot o trascina i file nella chat. Ogni file appare sopra la casella del messaggio. Tocca × per rimuoverlo. Un messaggio può contenere solo file.

- Le immagini (PNG, JPEG, GIF, WebP) fino a 5 MB vengono inviate al modello come immagini.
- PDF, file di testo, fogli di calcolo (CSV) e file di Office fino a 10 MB: The Machine li legge e può allegarli a una bozza.
- Fino a 5 file per messaggio.

I file restano sulla tua Machine, crittografati come i tuoi messaggi. I file che aggiungi ma non invii vengono rimossi dopo un giorno. Puoi allegare file anche a una nuova attività da **Nuova attività** (vedi [Crea un’attività](cards.md#make-one-yourself)).
