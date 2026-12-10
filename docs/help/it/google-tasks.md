---
title: Google Tasks
area: connections
summary: Porta le attività aperte di Google Tasks in The Machine e visualizzale anche lì. Un’attività completata da una parte risulta completata anche dall’altra.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 1f99fc56da4a1429
---
## Sposta le tue attività

Collega Google Tasks per importare le attività aperte dai tuoi elenchi. Verranno importati anche i titoli e le date di scadenza. Ogni attività viene assegnata a Lavoro o Personale in base all’argomento, proprio come le attività che aggiungi. Le attività che inserisci in **Lavoro - The Machine** o **Personale - The Machine** vengono assegnate alla categoria corrispondente e la loro scheda mostra **Lavoro e personale**. Le attività completate di recente vengono conservate come contesto, ma non diventano attività qui.

Se sposti un’attività tra questi due elenchi, si sposta anche la relativa attività qui. Google Tasks non viene mai condiviso con una Fleet di lavoro.

Gli elenchi più lunghi potrebbero richiedere più passaggi. Al termine dell’importazione, **Movimenti** mostra quante attività sono state importate. In seguito, vengono importate le nuove attività e quelle in scadenza oggi o scadute da poco, quando diventano rilevanti. Se hai creato un’attività da un messaggio Gmail, questa rimanda al messaggio. Se la conversazione contiene già un’attività aperta dallo stesso indirizzo Gmail, la nuova attività viene aggiunta a quella esistente.

## Cosa viene sincronizzato

- Se completi un’attività in Google Tasks, qui viene chiusa anche la relativa attività. **Annulla** la ripristina.
- Se riapri un’attività in Google Tasks, qui può riaprirsi anche la relativa attività. Anche le modifiche al titolo o alla data di scadenza di un’attività aperta vengono riportate qui.
- Se sposti un’attività a un giorno successivo, la relativa attività viene posticipata fino a quel giorno. Se la sposti a oggi o a un giorno precedente, l’attività posticipata viene ripristinata. Un’attività con **Invia più tardi** mantiene il suo orario.
- Se elimini una delle tue attività in Google Tasks, il collegamento si interrompe, ma l’attività resta qui.

## Le tue attività in Google Tasks

Anche le tue attività aperte compaiono in Google Tasks, incluse quelle posticipate e quelle in attesa, con la data di scadenza e un link all’attività nelle note. Quelle personali compaiono in un elenco chiamato **Personale - The Machine**, quelle di lavoro in **Lavoro - The Machine**. Puoi rinominare questi elenchi. Un’attività di cui non è ancora chiara l’area viene assegnata a Lavoro e spostata quando l’area viene definita.

Le copie seguono lo stesso ordine delle tue attività in The Machine: prima quelle che richiedono il tuo intervento, poi quelle in attesa e infine quelle posticipate, ciascuna con la data in cui torna attiva. Se ne trascini una in un altro punto, resta lì finché non cambia l’ordine in The Machine.

Quando posticipi un’attività, la sua copia resta aperta e viene spostata al giorno in cui torna attiva. Se è in attesa di altre persone, la copia viene spostata al momento in cui è il caso di ricontrollare. La scadenza originale resta sull’attività in The Machine. Nelle note della copia trovi una riga **Apri in The Machine**, oltre a tutto quello che hai aggiunto.

Un’attività che risulta completata viene contrassegnata come completata in Google Tasks e riaperta se torna attiva. Se cambi il titolo qui, viene aggiornato anche nella copia, a meno che nel frattempo tu non abbia modificato il titolo in Google Tasks: in quel caso prevale il titolo di Google Tasks.

I messaggi dell’attività restano qui. Se sposti una copia in un altro elenco, il collegamento resta attivo, purché le note continuino a contenerlo.

- Se qui scegli **Fatto** o **Non serve**, l’attività viene completata in Google Tasks. Questo vale anche per le tue attività, quando le chiudi tu. **Annulla** la riapre in Google Tasks. In Google Tasks non viene eliminato nulla.
- Se elimini una copia in Google Tasks, qui la relativa attività viene chiusa come **Non serve**. Puoi usare **Annulla** per ripristinarla.
- Se completi un’attività in Google Tasks, qui viene chiusa anche la relativa attività, proprio come per le tue attività.

Se colleghi più app per le attività, come Google Tasks e Todoist o due account Google Tasks, ognuna riceve tutte le tue attività. Quando ne completi una in un’app, l’attività viene chiusa qui e anche nelle altre app.

Per interrompere questa sincronizzazione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continueranno a essere importate. Se riattivi l’opzione, da quel momento verranno inviate a Google Tasks solo le attività che deciderai di inviare.

## Collegalo

In **Connessioni**, premi **+ Aggiungi**, scegli Google Tasks, poi **Accedi con Google** e consenti l’accesso alle tue attività. Google chiede questa autorizzazione direttamente solo quando aggiungi Google Tasks. Il tuo primo accesso a Google non la include mai. Se non acconsenti, non cambia nient’altro: Gmail e Calendar restano collegati come prima. Se gestisci The Machine in autonomia, collegala prima al tuo account.

## Rimuovilo

In **Connessioni**, apri Google Tasks, poi **Dettagli** e **Disconnetti**. Verrà revocato solo l’accesso alle tue attività: Gmail e Calendar resteranno collegati. Le attività già importate resteranno qui e i tuoi elenchi di Google Tasks non cambieranno.
