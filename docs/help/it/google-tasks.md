---
title: Google Tasks
area: connections
summary: Importa in The Machine le attività aperte di Google Tasks e visualizza lì anche le tue attività. Se ne completi una da una parte, risulta completata anche dall’altra.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 2a81cd677571f29e
---
## Sposta le tue attività

Collega Google Tasks per importare le attività aperte delle tue liste, con i relativi titoli e date di scadenza. Ogni attività viene assegnata a Lavoro o Personale in base all’argomento, come quelle che aggiungi tu. Se sposti un’attività in **Lavoro - The Machine** o **Personale - The Machine**, viene assegnata a quella sezione e la sua scheda mostra **Lavoro e personale**. Le attività completate di recente vengono conservate come contesto e non diventano attività da gestire.

Se sposti un’attività tra queste due liste, si sposta anche la relativa attività. Google Tasks non viene mai condiviso con una Fleet di lavoro.

Le liste lunghe potrebbero richiedere più passaggi. Al termine dell’importazione, **Movimenti** mostra quante attività sono state importate. In seguito, vengono importate quando servono le nuove attività e quelle in scadenza oggi o scadute da poco. Un’attività creata da un messaggio di Gmail rimanda a quel messaggio. Se la conversazione contiene già un’attività aperta dallo stesso indirizzo Gmail, l’attività viene aggiunta a quella esistente.

## Cosa resta sincronizzato

- Se completi un’attività in Google Tasks, qui si chiude la relativa attività. **Annulla** la riapre.
- Se riapri un’attività in Google Tasks, qui si può riaprire anche la relativa attività. Anche le modifiche al titolo o alla data di scadenza di un’attività aperta vengono riportate qui.
- Se sposti un’attività a un giorno successivo, la relativa attività viene posticipata a quel giorno. Se la sposti a oggi o a un giorno precedente, un’attività posticipata torna attiva. Un’attività con un’opzione Invia più tardi mantiene il suo orario.
- Se elimini una delle tue attività in Google Tasks, il collegamento viene interrotto e l’attività resta qui.

## Le tue attività in Google Tasks

Le tue attività aperte vengono visualizzate anche in Google Tasks, incluse quelle posticipate e in attesa, con la data di scadenza e un link alla relativa attività nelle note: quelle personali in una lista chiamata **Personale - The Machine**, quelle di lavoro in **Lavoro - The Machine**. Puoi rinominare queste liste. Un’attività di cui non è ancora chiara la sezione viene assegnata a Lavoro e spostata quando la sezione è nota.

Le copie seguono lo stesso ordine delle tue attività in The Machine: prima quelle che richiedono il tuo intervento, poi quelle in attesa e infine quelle posticipate, ciascuna con la data in cui torna attiva. Se ne trascini una in un’altra posizione, resta lì finché non cambia l’ordine in The Machine.

Quando posticipi un’attività, la sua copia resta aperta e viene spostata al giorno in cui torna attiva. Quando è in attesa di altre persone, la copia viene spostata al momento in cui è ora di ricontattarle. La scadenza originale resta sull’attività in The Machine. Nelle note di una copia c’è una riga **Apri in The Machine**, insieme a eventuali note che hai aggiunto.

Google Tasks conserva solo il giorno. Se sposti manualmente una copia a un giorno successivo, l’attività e le sue altre copie vengono spostate di conseguenza. Una data impostata da The Machine non viene mai considerata un nuovo posticipo.

Una copia in attesa di una notifica programmata resta aperta e mantiene quella data finché l’attività non viene chiusa o l’attesa non termina. Altrimenti, se un’attività sembra completata, viene contrassegnata come completata in Google Tasks e riaperta se torna attiva. Se qui modifichi il titolo, la modifica viene riportata anche sulla copia, a meno che tu non abbia già modificato il titolo in Google Tasks: in quel caso, prevale la tua modifica.

I messaggi dell’attività restano qui. Se sposti una copia in un’altra lista, il collegamento resta, purché le note continuino a contenerlo.

- Se qui contrassegni un’attività come Fatto o Non serve, l’attività viene completata in Google Tasks, anche quando chiudi una tua attività. **Annulla** la riapre lì. In Google Tasks non viene eliminato nulla.
- Se elimini una copia in Google Tasks, la relativa attività viene chiusa qui come Non serve e puoi usare **Annulla**.
- Se completi un’attività in Google Tasks, qui si chiude la relativa attività, come succede con le tue attività.

Se colleghi più app per le attività, come Google Tasks e Todoist oppure due account Google Tasks, ognuna riceve tutte le attività. Se ne completi una in un’app, la relativa attività si chiude qui e si chiudono anche le copie nelle altre app.

Per interrompere questa sincronizzazione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continueranno a essere importate. Se riattivi l’opzione, solo le attività che deciderai di importare da quel momento in poi verranno inviate a Google Tasks.

## Collegalo

In **Connessioni**, premi **+ Aggiungi**, scegli Google Tasks, poi **Accedi con Google** e consenti l’accesso alle tue attività. Google lo chiede direttamente solo quando aggiungi Google Tasks. Il tuo primo accesso a Google non include mai questa autorizzazione. Se rifiuti, non cambia nient’altro: Gmail e Calendar restano collegati come prima. Se gestisci The Machine per conto tuo, collegala prima al tuo account.

## Rimuovilo

In **Connessioni**, apri Google Tasks, poi **Dettagli** e **Disconnetti**. In questo modo rimuovi solo l’accesso alle tue attività: Gmail e Calendar restano collegati. Le attività già importate restano qui e le tue liste di Google Tasks non cambiano.
