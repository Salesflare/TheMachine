---
title: Chat delle attività
area: cards
summary: Fai domande su un’attività o modifica la bozza nella chat dedicata.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, machine/learning/corrections.py
order: 4
translated: c108c2e81deb587d
---
## Apri la chat

Premi **Chat** nell’attività oppure selezionala nell’elenco della barra laterale. Tocca o fai clic sul titolo per modificarlo.

Se per ogni elemento di un’attività puoi scegliere, per esempio, **Tieni** o **Disdici** per ogni abbonamento, troverai le stesse opzioni anche nella chat.

## Email nella chat

Ogni email mostra solo le novità. I messaggi precedenti citati sono raccolti sotto **Messaggi precedenti**. **Leggi il thread** apre le email per intero.

## Cosa ha fatto

Mentre lavora, nella chat compaiono dei puntini che indicano che sta scrivendo e **Ferma** sostituisce il pulsante di invio. Se la risposta tarda, accanto ai puntini compare da quanto tempo sta lavorando e, quando l’IA è occupata, il motivo dell’attesa. Quando usa il browser, compare anche una piccola immagine della pagina.

Le azioni di ogni esecuzione compaiono in un’unica riga discreta, con un conteggio progressivo, per esempio «Controllati 12 elementi». Apri la riga per vedere ogni tipo di passaggio e il relativo conteggio, per esempio «Browser usato su example.com · 7». Viene indicato il nome del sito, mai l’indirizzo, un comando o un file.

Con Claude Code, i passaggi non compaiono nella chat mentre lavora. Accanto ai puntini di digitazione compare invece il passaggio più recente, per esempio «Lettura della posta».

Quando si ferma per farti una domanda, anche la domanda compare in una riga discreta, per esempio «Ha chiesto: inviarlo oggi o lunedì?». Sotto, il tuo messaggio mostra solo la tua risposta.

I posticipi consecutivi da Todoist, TickTick, Microsoft To Do o Google Tasks sono raccolti in un’unica riga nella chat. Aprila per vedere l’orario e la fonte di ciascuno.

## Cosa chiedere

Prima che tu scriva, la chat può suggerirti fino a tre messaggi basati sull’attività, per esempio «Proponi martedì alle 10:00». Tocca un suggerimento per inserirlo nella casella del messaggio e inviarlo o modificarlo. Se non ci sono suggerimenti adatti, non ne viene mostrato nessuno.

- Per chiedere informazioni sul thread, sulle persone o sul contesto: «Cosa hanno chiesto l’ultima volta?»
- Per modificare la bozza: «Accorciala» oppure «Indica la nuova data».

Una domanda riceve una risposta e non modifica la bozza. Per inviare, usa i pulsanti dell’attività: la chat non invia mai una bozza nella stessa risposta in cui l’ha scritta. Le modifiche che chiedi e che non raggiungono altre persone, come sistemare un documento, vengono applicate subito, senza chiederti un’ulteriore conferma. Per tutto ciò che va oltre la tua richiesta, aspetta il tuo OK. Un’attività con più passaggi resta aperta finché non sono stati completati tutti.

Se la tua Machine ha già risposto alla stessa email dallo stesso account e alle stesse persone, incluse le persone in Cc e Bcc, compare **Ha già risposto** con la data e l’ora. Apri il link per controllare l’attività precedente. Puoi comunque inviare un altro messaggio. Un oggetto uguale, da solo, non fa comparire l’avviso.

Scegli **Annulla** accanto a **In attesa di invio** per fermare un messaggio approvato. Resta nell’attività come bozza. Scegli **Modifica** per riaprirlo. Quando il messaggio mostra **Invio…**, è troppo tardi per annullarlo da qui.

Quando rispondi a un thread di Outlook e lo posticipi, nell’attività compaiono **Invio…** e **Verifico che sia partito…** mentre Outlook conferma la risposta. Durante la verifica non puoi modificarla. Se Outlook non riesce a confermare l’invio, il thread non viene posticipato. Controlla Outlook prima di inviare di nuovo.

Sul computer, premi Invio o Ctrl+Invio (Cmd+Invio su Mac) per inviare e Maiusc+Invio per andare a capo. Sul telefono, usa il pulsante di invio.

## Quando qualcosa non va

Segnalalo nella chat, per esempio: «Non è il CEO» oppure «Ha lasciato l’azienda». La Machine corregge il dato all’origine: un ruolo, un’azienda, un titolo, la fase di un progetto, il progetto dell’attività o una regola appresa. La chat mostra cosa è cambiato, per esempio «Corretto: il ruolo di Sam è Head of Sales, in base alla firma email», con **Annulla**. Annullando, ripristini il valore precedente, a meno che non sia cambiato nel frattempo.

Le altre bozze basate sul dato errato vengono riscritte, una alla volta. Nella loro chat compare **Nuova bozza dopo una correzione**. Le bozze che hai modificato o approvato e quelle in fase di invio restano invariate. La risposta indica quante bozze ci sono per ciascun tipo.

In una pagina GBrain, cambiano solo le sezioni create dalla Machine. Quello che hai scritto tu resta invariato. Se non riesce a capire da dove proviene un’informazione, la apprende dalla tua nota.

## Modello e ragionamento

Sotto la casella del messaggio, la chat mostra il modello e il livello di ragionamento, per esempio «GPT-6.2 Sol» e «Ragionamento basso». Tocca uno dei due per sceglierne un altro, solo per questa chat. Le nuove chat usano le impostazioni scelte in **Impostazioni**, **Modello** (vedi [Modello](model.md)).

**Veloce**, in fondo al menu dei modelli, fa rispondere più in fretta le chat delle attività, a un costo circa doppio (oppure consumando il doppio del tuo piano). Si applica ai messaggi che invii e a Fallo, in tutte le chat delle attività, ma non alle attività in background. È disattivata per impostazione predefinita e non è disponibile per i modelli che non la supportano.

## Ferma una risposta

Mentre viene scritta una risposta, il pulsante di invio diventa **Ferma**. Premilo per interromperla subito e conservare quello che è stato scritto fino a quel momento, contrassegnato come **Interrotta**. Scrivi un nuovo messaggio per continuare oppure tocca **Riprova**.

Se il servizio di IA è sovraccarico o smette di rispondere per un po’, la chat ti spiega il motivo e riprende da sola. Puoi comunque premere **Ferma** se non vuoi più che continui.

## Aggiungi file

Tocca la graffetta, incolla uno screenshot o trascina i file nella chat. Ogni file compare sopra la casella del messaggio; tocca × per rimuoverlo. Puoi inviare un messaggio composto solo da file.

- Le immagini (PNG, JPEG, GIF, WebP) fino a 5 MB vengono inviate al modello come immagini.
- PDF, file di testo, fogli di calcolo (CSV) e file Office fino a 10 MB: la Machine li legge e può allegarli a una bozza.
- Fino a 5 file per messaggio.

I file restano sulla tua Machine, criptati come i tuoi messaggi. I file che aggiungi ma non invii vengono eliminati dopo un giorno. Puoi aggiungere file anche a una nuova attività, da **Nuova attività** (vedi [Creala tu](cards.md#make-one-yourself)).
