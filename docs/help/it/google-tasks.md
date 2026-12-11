---
title: Google Tasks
area: connections
summary: Porta le attività aperte di Google Tasks in The Machine e visualizzale anche lì. Se completi un’attività in uno dei due, risulta completata anche nell’altro.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: a959c08df30d0958
---
## Sposta le tue attività

Collega Google Tasks per importare le attività aperte dalle tue liste. Verranno importati anche i titoli e le scadenze. Ogni attività viene assegnata a Lavoro o Personale in base all’argomento, proprio come un’attività che aggiungi tu. Se inserisci un’attività in **Lavoro - The Machine** o **Personale - The Machine**, verrà assegnata a quella sezione e la sua scheda mostrerà **Lavoro e personale**. Le attività completate di recente restano disponibili come contesto, ma non diventano attività da svolgere.

Se sposti un’attività tra queste due liste, si sposta anche la relativa attività da svolgere. Google Tasks non viene mai condiviso con una Fleet di lavoro.

Le liste lunghe potrebbero richiedere più passaggi. Al termine dell’importazione, **Movimenti** mostra quante attività sono state importate. In seguito vengono importate le nuove attività e quelle in scadenza oggi o scadute di recente, quando diventano rilevanti. Un’attività creata da un messaggio di Gmail rimanda a quel messaggio. Se la conversazione ha già un’attività aperta dallo stesso indirizzo Gmail, il compito viene aggiunto a quell’attività.

## Cosa resta sincronizzato

- Se completi un compito in Google Tasks, qui si chiude la relativa attività. Con **Annulla** la riapri.
- Se riapri un compito in Google Tasks, qui si può riaprire anche l’attività. Qui vengono aggiornati anche il titolo o la scadenza dei compiti aperti.
- Se sposti un compito a un giorno successivo, la relativa attività viene posticipata fino a quel giorno. Se lo sposti a oggi o a un giorno precedente, l’attività posticipata torna attiva. Un’attività con Invia più tardi mantiene il suo orario.
- Se elimini un tuo compito in Google Tasks, il collegamento viene interrotto e l’attività resta qui.

## Le tue attività in Google Tasks

Anche le tue attività aperte compaiono in Google Tasks, comprese quelle posticipate e in attesa, con la scadenza e un link all’attività nelle note del compito: quelle personali in una lista chiamata **Personale - The Machine**, quelle di lavoro in **Lavoro - The Machine**. Puoi rinominare queste liste. Se l’area di un’attività non è ancora chiara, viene assegnata a Lavoro e spostata quando l’area è nota.

Le copie mantengono lo stesso ordine delle attività in The Machine: prima quelle che richiedono il tuo intervento, poi quelle in attesa e infine quelle posticipate, ciascuna con la data in cui torna attiva. Se ne trascini una altrove, resta lì finché non cambia l’ordine in The Machine.

Quando posticipi un’attività, la sua copia resta aperta e viene spostata al giorno in cui torna attiva. Quando è in attesa di altre persone, la copia viene spostata alla data in cui è il momento di ricontattarle. La scadenza originale resta sull’attività in The Machine. Nelle note della copia trovi una riga **Apri in The Machine**, insieme a tutto quello che hai aggiunto.

Una copia in attesa di una notifica programmata resta aperta e viene spostata a quella data, finché l’attività non viene chiusa o il periodo di attesa non termina. In caso contrario, un’attività che sembra completata viene contrassegnata come completata in Google Tasks e riaperta se torna attiva. Se cambi il titolo qui, la modifica viene applicata anche alla copia, a meno che nel frattempo tu non abbia modificato il titolo in Google Tasks: in tal caso prevale il tuo.

I messaggi dell’attività restano qui. Se sposti una copia in un’altra lista, il collegamento resta attivo, purché le note lo mantengano.

- Se qui contrassegni un’attività come Fatto o Non serve, il compito viene completato in Google Tasks, anche se l’hai creato tu e lo chiudi personalmente. Con **Annulla** lo riapri in Google Tasks. Non viene eliminato nulla da Google Tasks.
- Se elimini una copia in Google Tasks, la relativa attività viene chiusa qui come Non serve, con **Annulla**.
- Se completi un compito in Google Tasks, qui si chiude la relativa attività, come succede con le tue attività.

Se hai collegato più app per le attività, come Google Tasks e Todoist o due account Google Tasks, ciascuna riceve tutte le attività. Se completi un’attività in un’app, qui si chiude e si chiudono anche le copie nelle altre app.

Per interrompere questa sincronizzazione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continueranno a essere importate. Se riattivi l’opzione, da quel momento verranno inviate a Google Tasks solo le attività che decidi tu.

## Collegalo

In **Connessioni**, premi **+ Aggiungi**, scegli Google Tasks, poi **Accedi con Google** e autorizza l’accesso alle tue attività. Google te lo chiede direttamente, solo quando aggiungi Google Tasks. Il primo accesso a Google non include mai questa autorizzazione. Se non la concedi, non cambia nient’altro: Gmail e Calendar restano collegati come prima. Se gestisci The Machine in autonomia, prima collegala al tuo account.

## Rimuovilo

In **Connessioni**, apri Google Tasks, poi **Dettagli** e **Disconnetti**. Verrà rimosso solo l’accesso alle tue attività: Gmail e Calendar resteranno collegati. Le attività già importate resteranno qui e le tue liste di Google Tasks non cambieranno.
