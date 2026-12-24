---
title: Chat dell’attività
area: cards
summary: Fai domande su un’attività o modifica la sua bozza in una chat dedicata.
covers: card-chat
code: dashboard.html, assistant.py, machine/chat_files.py, machine/learning/corrections.py
order: 4
translated: af7818c7086bc219
---
## Apri la chat

Premi **Chat** sull’attività oppure selezionala dall’elenco nella barra laterale. Tocca o fai clic sul titolo per modificarlo.

Se un’attività offre una scelta per ogni elemento, come **Tieni** o **Disdici** per ogni abbonamento, mostra le stesse opzioni anche nella chat.

## Email nella chat

Ogni email mostra solo le informazioni nuove. I messaggi precedenti citati sono raccolti sotto **Messaggi precedenti**. **Leggi il thread** apre le email per intero.

## Cosa ha fatto

Mentre lavora, nella chat compaiono dei puntini e **Ferma** prende il posto di Invia. Se la risposta tarda, accanto ai puntini vedi da quanto tempo è in corso e perché è in attesa quando l’IA è occupata. Quando usa il browser, compare anche una piccola immagine della pagina.

Le azioni di ogni esecuzione compaiono in un’unica riga discreta con un conteggio progressivo, ad esempio «Controllati 12 elementi». Aprila per vedere ogni tipo di passaggio una volta sola, con il relativo numero di occorrenze: «Usato il browser su example.com · 7». Viene indicato il sito, mai l’indirizzo, un comando o un file.

Con Claude Code, i passaggi non compaiono nella chat mentre lavora. Accanto ai puntini compare invece l’ultimo passaggio, ad esempio «Lettura delle email».

Quando si ferma per chiederti qualcosa, anche la domanda compare in una riga discreta, ad esempio «Chiesto: inviarla oggi o lunedì?». Sotto, il tuo messaggio mostra solo la risposta.

Le attività posticipate in sequenza da Todoist, TickTick, Microsoft To Do o Google Tasks condividono una riga nella chat. Aprila per vedere l’ora e la fonte di ciascuna.

## Cosa chiedere

Prima che tu scriva, la chat può proporti fino a tre messaggi rapidi basati sull’attività, come «Proponi martedì alle 10:00». Toccane uno per inserirlo nel campo del messaggio, poi invialo o modificalo. Se non ci sono proposte adatte, non ne vedrai.

- Sul thread, sulle persone o sul contesto: «Cosa avevano chiesto l’ultima volta?»
- Per modificare la bozza: «Accorciala» o «Indica la nuova data».

Una domanda riceve una risposta e non modifica la bozza. L’invio resta tra i pulsanti dell’attività: la chat non invia mai una bozza nella stessa risposta in cui l’ha scritta. Se chiedi una modifica che non coinvolge altre persone, come una revisione di un documento, viene applicata subito, senza chiederti un’ulteriore conferma. Per tutto ciò che va oltre la tua richiesta, l’assistente aspetta il tuo OK. Se un’attività ha più passaggi, resta aperta finché non sono tutti completati.

Se la tua Machine ha già risposto alla stessa email dallo stesso account e alle stesse persone, incluse le persone in Cc e Ccn, **Già risposto** indica quando è successo. Apri il link per controllare l’attività precedente. Puoi comunque inviare un follow-up. La nota non compare mai solo perché l’oggetto corrisponde.

Scegli **Annulla** accanto a **In attesa di invio** per fermare un messaggio approvato. Resta nell’attività come bozza. Scegli **Modifica** per riaprirlo. Quando il messaggio mostra **Invio…**, non puoi più annullarlo da qui.

Quando rispondi a un thread di Outlook e lo posticipi, l’attività mostra **Invio…** e **Verifico che sia partito…** mentre Outlook conferma la risposta. Non puoi modificare la risposta durante il controllo. Se Outlook non riesce a confermare l’invio, il thread non viene posticipato. Controlla Outlook prima di inviare di nuovo.

Su un computer, Invio o Ctrl+Invio (Cmd+Invio su Mac) invia il messaggio, mentre Maiusc+Invio crea una nuova riga. Sul telefono, usa il pulsante di invio.

## Quando qualcosa non va

Segnalalo nella chat, ad esempio «Non è l’amministratore delegato» o «Non lavora più per l’azienda». La Machine corregge l’informazione alla fonte: un ruolo, un’azienda, un titolo, la fase di un progetto, il progetto dell’attività o una regola appresa. La chat mostra cos’è cambiato, ad esempio «Corretto: il ruolo di Sam è Responsabile vendite, in base alla firma email», con **Annulla**. Annulla ripristina il valore precedente, a meno che non sia cambiato nel frattempo.

Le altre bozze basate sul valore errato vengono riscritte, una alla volta. Nella chat compare **Riscrittura della bozza dopo una correzione**. Le bozze che hai modificato o approvato, e quelle in fase di invio, non cambiano. La risposta indica quante sono per ciascun tipo.

In una pagina GBrain, cambia solo la sezione della Machine. Quello che hai scritto tu resta invariato. Se non riesce a capire da dove arriva un’informazione, la apprende dalla tua nota.

## Modello e ragionamento

Sotto il campo del messaggio, la chat mostra il modello e il livello di ragionamento, ad esempio «GPT-6.2 Sol» e «Ragionamento ridotto». Tocca uno dei due per sceglierne un altro, solo per questa chat. Le nuove chat usano le impostazioni che hai scelto in **Impostazioni**, **Modello** (vedi [Modello](model.md)).

**Veloce**, in fondo al menu dei modelli, fa rispondere più rapidamente le chat delle attività, con un costo circa doppio (o il doppio del tuo piano). Si applica ai messaggi che invii e a Fallo, in tutte le chat delle tue attività, mai al lavoro in background. È disattivato per impostazione predefinita e non è disponibile per i modelli che non lo supportano.

## Interrompi una risposta

Mentre viene scritta una risposta, il pulsante di invio diventa **Ferma**. Fermando la risposta, la generazione si interrompe subito e viene mantenuto ciò che è stato scritto fino a quel momento, contrassegnato come **Interrotta**. Scrivi un nuovo messaggio per continuare oppure tocca **Riprova**.

Se il servizio IA è sovraccarico o smette di rispondere per poco, la chat spiega il motivo e riprende da sola. Puoi comunque premere **Ferma** se non vuoi più che continui.

## Aggiungi file

Tocca la graffetta, incolla uno screenshot o trascina i file nella chat. Ogni file compare sopra il campo del messaggio; tocca × per rimuoverlo. Puoi inviare un messaggio composto solo da file.

- Le immagini (PNG, JPEG, GIF, WebP) fino a 5 MB vengono inviate al modello come immagini.
- PDF, file di testo, fogli di calcolo (CSV) e file di Office fino a 10 MB: la Machine li legge e può allegarli a una bozza.
- Fino a 5 file per messaggio.

I file restano sulla tua Machine, criptati come i tuoi messaggi. I file che aggiungi ma non invii vengono rimossi dopo un giorno. Anche una nuova attività può includere file, da **Nuova attività** (vedi [Creane una tu](cards.md#make-one-yourself)).
