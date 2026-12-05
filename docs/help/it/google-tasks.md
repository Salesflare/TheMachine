---
title: Google Tasks
area: connections
summary: Porta le attività aperte di Google Tasks in The Machine e ritrovale anche lì. Se completi un’attività da una parte, risulta completata anche dall’altra.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: ea478cbb708525ce
---
## Sposta le tue attività

Collega Google Tasks per importare le attività aperte delle tue liste. I titoli e le scadenze vengono importati insieme alle attività. Le attività completate di recente restano disponibili come contesto, ma non vengono aggiunte alle tue attività.

Le liste più grandi potrebbero richiedere più passaggi. Al termine dell’importazione, **Movimenti** mostra quante attività sono state importate. In seguito, vengono importate le nuove attività e quelle in scadenza oggi o scadute da poco, quando diventano rilevanti. Un’attività creata da un messaggio Gmail rimanda a quel messaggio. Se la conversazione contiene già un’attività aperta proveniente dallo stesso indirizzo Gmail, la nuova attività si aggiunge a quella esistente.

## Cosa resta sincronizzato

- Se completi un’attività in Google Tasks, qui viene chiusa. **Annulla** la riapre.
- Se riapri un’attività in Google Tasks, anche qui può essere riaperta. Anche le modifiche al titolo o alla scadenza di un’attività aperta vengono riportate qui.
- Se elimini una tua attività in Google Tasks, il collegamento viene interrotto e l’attività resta qui.

## Le tue attività in Google Tasks

Le attività in **Per te** compaiono anche in Google Tasks, con la scadenza e un link all’attività nelle note: quelle personali in una lista chiamata **Personale - The Machine**, quelle di lavoro in **Lavoro - The Machine**. Puoi rinominare queste liste. Un’attività di cui non è ancora chiara l’area viene aggiunta a Lavoro e spostata quando l’area è nota.

I messaggi dell’attività restano qui. Se sposti una copia in un’altra lista, il collegamento resta attivo, purché le note continuino a contenerlo.

- Se contrassegni un’attività come Fatto o Non serve qui, viene completata anche in Google Tasks, comprese le tue attività quando le chiudi tu. **Annulla** la riapre lì. In Google Tasks non viene eliminato nulla.
- Se elimini una copia in Google Tasks, qui l’attività viene chiusa come Non serve, con **Annulla**.
- Se completi un’attività in Google Tasks, qui viene chiusa, come succede per le tue attività.

Se colleghi più app per le attività, come Google Tasks e Todoist o due account Google Tasks, ciascuna riceve tutte le attività. Se ne completi una in un’app, qui l’attività viene chiusa e lo stesso succede alle sue copie nelle altre app.

Per interrompere questa sincronizzazione, disattiva **Può fare cose** in **Dettagli**. Le tue attività continueranno ad arrivare. Quando la riattivi, solo le attività che deciderai di importare da quel momento in poi verranno aggiunte a Google Tasks.

## Collega Google Tasks

In **Connessioni**, premi **+ Aggiungi**, scegli Google Tasks, poi **Accedi con Google** e autorizza l’accesso alle tue attività. Google ti chiede l’autorizzazione solo quando aggiungi Google Tasks. Il tuo primo accesso a Google non la include. Se rifiuti, non cambia nient’altro: Gmail e Calendar restano collegati come prima. Se gestisci The Machine in autonomia, prima collegala al tuo account.

## Rimuovi Google Tasks

In **Connessioni**, apri Google Tasks, poi **Dettagli** e **Disconnetti**. Verrà revocato solo l’accesso alle tue attività: Gmail e Calendar resteranno collegati. Le attività già importate resteranno qui e le tue liste di Google Tasks non cambieranno.
