---
title: Chat di un’attività
area: cards
summary: Fai domande su un’attività o modifica la sua bozza nella chat associata.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 2aee521cba03c5e8
---
## Aprila

Premi **Chat** sull’attività o selezionala nell’elenco nella barra laterale. Tocca o fai clic sul titolo per modificarlo.

Se un’attività offre una scelta per ogni elemento, come **Tieni** o **Disdici** per ogni abbonamento, le stesse opzioni compaiono anche nella chat.

## Email nella chat

Ogni email mostra solo le informazioni nuove. I messaggi precedenti citati sono raccolti sotto **Messaggi precedenti**. **Leggi il thread** apre le email per intero.

## Cosa ha fatto

Mentre lavora, nella chat compaiono dei puntini di digitazione e **Ferma** prende il posto di **Invia**. Se la risposta tarda, accanto ai puntini compare da quanto tempo sta lavorando e il motivo dell’attesa quando l’IA è occupata. Quando usa il browser, compare anche una piccola immagine della pagina.

Le azioni di ogni esecuzione compaiono in un’unica riga discreta con un conteggio progressivo, per esempio «Controllati 12 elementi». Aprila per vedere ogni tipo di passaggio una sola volta, con il relativo numero di occorrenze: «Browser usato su example.com · 7». Indica il nome del sito, mai l’indirizzo, un comando o un file.

Con Claude Code, i passaggi non compaiono nella chat mentre lavora. Accanto ai puntini di digitazione viene mostrato invece il passaggio più recente, per esempio «Lettura delle email».

Quando si ferma per chiederti qualcosa, anche la domanda compare in una riga discreta, per esempio «Ha chiesto: inviarlo oggi o lunedì?». Sotto, il tuo messaggio mostra solo la risposta.

Se posticipi più volte di seguito un’attività da Todoist, TickTick, Microsoft To Do o Google Tasks, nella chat le posticipazioni compaiono in un’unica riga. Aprila per vedere l’ora e la fonte di ciascuna.

## Cosa chiedere

Prima che scriva, la chat può proporti fino a tre suggerimenti basati sull’attività, come «Proponi invece martedì alle 10:00». Selezionane uno per inserirlo nel campo del messaggio e inviarlo o modificarlo. Se non c’è nulla di adatto, non vengono mostrati suggerimenti.

- Per chiedere informazioni sul thread, sulle persone o sul contesto: «Cosa hanno chiesto l’ultima volta?»
- Per modificare la bozza: «Rendila più breve» o «Menziona la nuova data».

Una domanda riceve una risposta e non modifica la bozza. Per inviare, usa i pulsanti dell’attività: la chat non invia mai una bozza nella stessa risposta in cui l’ha scritta. Se chiedi una modifica che non raggiunge altre persone, come ripulire un documento, viene applicata subito, senza un’ulteriore conferma. Tutto ciò che va oltre la tua richiesta resta in attesa del tuo OK. Un’attività con più passaggi resta aperta finché non sono tutti completati.

Se la tua Machine ha già inviato una risposta alla stessa email dallo stesso account alle stesse persone, incluse le persone in Cc e Bcc, compare **Risposta già inviata** con l’ora. Apri il link per controllare l’attività precedente. Puoi comunque inviare un altro messaggio. La sola corrispondenza dell’oggetto non attiva mai l’avviso.

Seleziona **Annulla** accanto a **In attesa di invio** per interrompere un messaggio approvato. Resta nell’attività come bozza. Seleziona **Modifica** per riaprirlo. Quando compare **Invio…**, è troppo tardi per annullarlo da qui.

Quando rispondi a un thread di Outlook e lo posticipi, nell’attività compaiono **Invio…** e **Verifico che sia partito…** mentre Outlook conferma la risposta. Non puoi modificare la risposta durante la verifica. Se Outlook non riesce a confermarla, il thread non viene posticipato. Controlla Outlook prima di inviare di nuovo.

Su un computer, premi Invio o Ctrl+Invio (Cmd+Invio su Mac) per inviare e Maiusc+Invio per andare a capo. Sul telefono, usa il pulsante di invio.

## Se qualcosa non va

Scrivilo nella chat, per esempio «Non è il CEO» oppure «Ha lasciato l’azienda». La Machine corregge l’informazione all’origine: un ruolo, un’azienda, un titolo, la fase di un progetto, il progetto dell’attività o una regola che ha imparato. La chat mostra cosa è cambiato, per esempio «Corretto: il ruolo di Sam è Responsabile vendite, come indicato nella firma email», con **Annulla**. Annulla ripristina il valore precedente, a meno che non sia cambiato nel frattempo.

Le altre bozze basate sul valore errato vengono riscritte, una alla volta. Nella relativa chat compare **Nuova bozza dopo una correzione**. Le bozze che hai modificato o approvato, e quelle in fase di invio, restano invariate. La risposta indica quante ce ne sono per ciascun tipo.

In una pagina GBrain, cambia solo la sezione della Machine. Quello che hai scritto lì resta invariato. Se non riesce a capire da dove proviene un’informazione, la impara invece dalla tua nota.

## Modello e ragionamento

Sotto il campo del messaggio, la chat mostra il modello e il livello di ragionamento, per esempio «GPT-6.2 Sol» e «Ragionamento basso». Tocca uno dei due per sceglierne un altro, solo per questa chat. Le nuove chat usano le impostazioni scelte in **Impostazioni**, **Modello** (vedi [Modello](model.md)).

**Veloce**, in fondo al menu dei modelli, fa rispondere più rapidamente le chat delle attività, a un costo circa doppio (oppure usando il doppio del tuo piano). Si applica ai messaggi che invii e a **Fallo**, in tutte le chat delle attività, ma non al lavoro in background. È disattivato per impostazione predefinita e non è disponibile per i modelli che non lo supportano.

## Interrompere una risposta

Mentre viene scritta una risposta, il pulsante di invio diventa **Ferma**. Interrompi la risposta subito e conserva quanto scritto fino a quel momento, contrassegnato come **Interrotta**. Scrivi un nuovo messaggio per continuare oppure tocca **Riprova**.

Se il servizio di IA è sovraccarico o smette di rispondere per qualche istante, la chat ti spiega il motivo e riprende da sola. Puoi comunque premere **Ferma** se non vuoi più che continui.

## Aggiungere file

Tocca la graffetta, incolla uno screenshot o trascina i file nella chat. Ogni file compare sopra il campo del messaggio. Tocca × per rimuoverlo. Un messaggio può contenere solo file.

- Le immagini (PNG, JPEG, GIF, WebP) fino a 5 MB vengono inviate al modello come immagini.
- I PDF, i file di testo, i fogli di calcolo (CSV) e i file Office fino a 10 MB vengono letti dalla Machine e possono essere allegati a una bozza.
- Fino a 5 file per messaggio.

I file restano sulla tua Machine, cifrati come i tuoi messaggi. I file che aggiungi ma non invii vengono rimossi dopo un giorno. Puoi allegare file anche a una nuova attività da **Nuova attività** (vedi [Creare un’attività](cards.md#make-one-yourself)).
