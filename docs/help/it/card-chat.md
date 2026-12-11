---
title: Chat dell’attività
area: cards
summary: Fai domande su un’attività o modifica la sua bozza nella chat dedicata.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 9a467eebc7f4d2ec
---
## Apri la chat

Premi **Chat** nell’attività oppure selezionala nell’elenco della barra laterale. Tocca o fai clic sul titolo per modificarlo.

Le attività con una scelta per ogni elemento, come **Tieni** o **Disdici** per ogni abbonamento, mostrano quelle scelte anche nella chat.

## Email nella chat

Ogni email mostra solo le novità. I messaggi precedenti citati sono raccolti sotto **Messaggi precedenti**. **Leggi il thread** apre le email complete.

## Cosa ha fatto

Mentre l’assistente lavora, sopra il campo del messaggio compare **Ci sto lavorando…** e nella chat vedi i puntini di digitazione. Quando usa il browser, compare anche una piccola immagine della pagina.

Le operazioni di ogni esecuzione vengono mostrate in un’unica riga discreta con un conteggio, come «Controllati 12 elementi». Aprila per vedere ogni tipo di passaggio una sola volta, con il numero di volte in cui è stato eseguito: «Browser usato su example.com · 7». Viene indicato il sito, mai l’indirizzo, un comando o un file.

Con Claude Code, i passaggi non vengono mostrati nella chat mentre lavora. Sopra i puntini di digitazione compare invece il passaggio più recente, per esempio «Lettura delle email», senza nulla sopra il campo del messaggio.

Quando si ferma per chiederti qualcosa, anche la domanda compare in una riga discreta, per esempio «Ha chiesto: inviarlo oggi o lunedì?». Sotto, il tuo messaggio mostra solo la risposta.

## Cosa chiedere

Prima che tu scriva, la chat può suggerirti fino a tre opzioni basate sull’attività, come «Proponi invece martedì alle 10:00». Tocca un’opzione per inserirla nel campo del messaggio, dove puoi inviarla o modificarla. Se non c’è nulla di adatto, non vengono mostrate opzioni.

- Per chiedere informazioni sul thread, sulle persone o sul contesto: «Cosa hanno chiesto l’ultima volta?»
- Per modificare la bozza: «Accorciala» oppure «Menziona la nuova data».

Una domanda riceve una risposta e non modifica la bozza. Per inviare, usa i pulsanti dell’attività: la chat non invia mai una bozza nella stessa risposta in cui l’ha scritta. Le modifiche che chiedi e che non raggiungono altre persone, come ripulire un documento, vengono applicate subito, senza un’ulteriore **Conferma**. Tutto ciò che va oltre la tua richiesta aspetta la tua approvazione. Un’attività con più passaggi resta aperta finché non sono tutti completati.

Seleziona **Annulla** accanto a **In attesa di invio** per fermare un messaggio approvato. Resta nell’attività come bozza. Seleziona **Modifica** per riaprirla. Quando il messaggio mostra **Invio…**, è troppo tardi per annullarlo da qui.

Su un computer, premi Invio o Ctrl+Invio (Cmd+Invio su un Mac) per inviare e Maiusc+Invio per andare a capo. Sul telefono, usa il pulsante di invio.

## Quando qualcosa non va

Segnalalo nella chat, per esempio: «Non è l’amministratore delegato» oppure «Ha lasciato l’azienda». The Machine corregge il dato all’origine: un ruolo, un’azienda, un titolo, la fase di un progetto, il progetto dell’attività o una regola appresa. La chat mostra cosa è cambiato, per esempio «Corretto: il ruolo di Sam è Head of Sales, in base alla firma email», con **Annulla**. Annulla ripristina il valore precedente, a meno che non sia cambiato nel frattempo.

Le altre bozze basate sul dato errato vengono riscritte, una alla volta. Nelle rispettive chat compare **Riscrittura della bozza dopo una correzione**. Le bozze che hai modificato o approvato e quelle in fase di invio restano invariate. La risposta indica quante ce ne sono per ciascun tipo.

In una pagina GBrain, cambia solo la sezione di The Machine. Quello che hai scritto resta invariato. Se non riesce a capire da dove proviene un’informazione, la apprende invece dalla tua nota.

## Modello e ragionamento

Sotto il campo del messaggio, la chat mostra il modello e il livello di ragionamento, per esempio «GPT-6.2 Sol» e «Ragionamento basso». Tocca uno dei due per sceglierne un altro, solo per questa chat. Le nuove chat usano le impostazioni scelte in **Impostazioni**, **Modello** (vedi [Modello](model.md)).

**Veloce**, in fondo al menu dei modelli, fa rispondere più in fretta le chat delle attività, a un costo circa doppio (oppure usando circa il doppio del tuo piano). Si applica ai messaggi che invii e a **Fallo**, in tutte le chat delle attività, ma mai al lavoro in background. È disattivato per impostazione predefinita e non è disponibile per i modelli che non lo supportano.

## Ferma una risposta

Mentre viene scritta una risposta, il pulsante di invio diventa **Ferma**. Premilo per interrompere subito la risposta e conservare quanto scritto fino a quel momento, contrassegnato come **Interrotta**. Scrivi un nuovo messaggio per continuare oppure tocca **Riprova**.

## Aggiungi file

Tocca la graffetta, incolla uno screenshot oppure trascina i file nella chat. Ogni file compare sopra il campo del messaggio; tocca × per rimuoverlo. Un messaggio può contenere solo file.

- Le immagini (PNG, JPEG, GIF, WebP) fino a 5 MB vengono inviate al modello come immagini.
- PDF, file di testo, fogli di calcolo (CSV) e file di Office fino a 10 MB: The Machine li legge e può allegarli a una bozza.
- Fino a 5 file per messaggio.

I file restano sulla tua Machine, crittografati come i tuoi messaggi. I file che aggiungi ma non invii vengono rimossi dopo un giorno. Puoi allegare file anche a una nuova attività da **Nuova attività** (vedi [Crea un’attività](cards.md#make-one-yourself)).
