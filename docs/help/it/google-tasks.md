---
title: Google Tasks
area: connections
summary: Importa le attività aperte di Google Tasks in The Machine e visualizzale anche qui. Se completi un’attività da una parte, risulta completata anche dall’altra.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 56311b234b9af683
---
## Sposta le tue attività

Collega Google Tasks per importare le attività aperte delle tue liste. Verranno importati anche i titoli e le date di scadenza. Ogni attività viene assegnata a Lavoro o Personale in base al suo contenuto, proprio come un’attività che aggiungi tu. Le attività che inserisci in **Lavoro - The Machine** o **Personale - The Machine** vengono assegnate alla rispettiva area e la loro scheda mostra **Lavoro e personale**. Le attività completate di recente vengono conservate come contesto, ma non diventano attività.

Se sposti un’attività da una di queste due liste all’altra, si sposta anche la relativa attività. Google Tasks non viene mai condiviso con una Fleet di lavoro.

Le liste più lunghe potrebbero richiedere più passaggi. Al termine dell’importazione, **Movimenti** mostra quante attività sono state importate. In seguito vengono importate le nuove attività e quelle in scadenza oggi o scadute di recente, quando serve. Se hai creato un’attività da un messaggio di Gmail, questa rimanda al messaggio. Se la conversazione contiene già un’attività aperta dallo stesso indirizzo Gmail, l’attività viene aggiunta a quella esistente.

## Cosa resta sincronizzato

- Se completi un’attività in Google Tasks, qui si chiude la relativa attività. Con **Annulla** puoi riaprirla.
- Se riapri un’attività in Google Tasks, qui potrebbe riaprirsi anche la relativa attività. Anche le modifiche al titolo o alla data di scadenza di un’attività aperta vengono riportate qui.
- Se sposti un’attività a un giorno successivo, la relativa attività viene posticipata fino a quel giorno. Se la sposti a oggi o a un giorno precedente, un’attività posticipata viene riaperta. Un’attività con un Invia più tardi mantiene il suo orario.
- Se elimini una delle tue attività in Google Tasks, il collegamento viene interrotto e l’attività resta qui.

## Le tue attività in Google Tasks

Anche le tue attività aperte compaiono in Google Tasks, comprese quelle posticipate e in attesa, con la data di scadenza e un link all’attività nelle note: quelle personali in una lista chiamata **Personale - The Machine** e quelle di lavoro in **Lavoro - The Machine**. Puoi rinominare queste liste. Un’attività di cui non è ancora chiara l’area viene assegnata a Lavoro e spostata quando l’area è nota.

Quando posticipi un’attività, la sua copia resta aperta e viene spostata al giorno in cui riapparirà. Quando è in attesa di altre persone, nelle note della copia compare la dicitura "In attesa di altre persone" e la copia viene spostata al momento del prossimo aggiornamento. La data di scadenza dell’attività resta nelle note alla voce "Scadenza". Nella sezione **Per te** compare solo ciò che ha aggiunto la tua Machine.

Un’attività che sembra completata viene contrassegnata come completata in Google Tasks e si riapre se ricompare. Se qui cambi il titolo, la modifica viene applicata anche alla copia, a meno che tu non abbia già modificato il titolo in Google Tasks: in quel caso, prevale la tua modifica.

I messaggi dell’attività restano qui. Se sposti una copia in un’altra lista, il collegamento resta attivo, purché le note continuino a contenerlo.

- Se qui scegli Fatto o Non serve, l’attività viene completata in Google Tasks, comprese quelle che hai creato tu e che chiudi manualmente. Con **Annulla** puoi riaprirla anche lì. Non viene eliminato nulla da Google Tasks.
- Se elimini una copia in Google Tasks, l’attività si chiude qui come Non serve, con la possibilità di usare **Annulla**.
- Se completi un’attività in Google Tasks, qui si chiude anche la relativa attività, come succede con quelle che hai creato tu.

Se colleghi più app per le attività, come Google Tasks e Todoist oppure due account Google Tasks, ciascuna riceve tutte le attività. Se ne completi una in un’app, qui si chiude l’attività e si chiudono anche le sue copie nelle altre app.

Per interrompere la sincronizzazione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continueranno a essere importate. Se riattivi l’opzione, da quel momento verranno inviate a Google Tasks solo le attività che decidi di inviare.

## Collegalo

In **Connessioni**, premi **+ Aggiungi**, scegli Google Tasks, poi **Accedi con Google** e consenti l’accesso alle tue attività. Google te lo chiederà direttamente, solo quando aggiungi Google Tasks. Il primo accesso a Google non include questa richiesta. Se rifiuti, non cambia nient’altro: Gmail e Calendar restano collegati come prima. Se gestisci The Machine in autonomia, prima collegala al tuo account.

## Rimuovilo

In **Connessioni**, apri Google Tasks, poi **Dettagli** e **Disconnetti**. Verrà revocato solo l’accesso alle tue attività: Gmail e Calendar resteranno collegati. Le attività già importate resteranno qui e le tue liste di Google Tasks non cambieranno.
