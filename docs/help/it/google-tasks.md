---
title: Google Tasks
area: connections
summary: Importa in The Machine le attività aperte di Google Tasks e ritrovale anche qui. Se ne completi una da una delle due parti, risulta completata anche nell’altra.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: b02c4e22d47cc0d1
---
## Sposta le tue attività

Collega Google Tasks per importare le attività aperte dalle tue liste. Verranno importati anche i titoli e le date di scadenza. Ogni attività viene assegnata a Lavoro o Personale in base al contenuto, come le attività che aggiungi tu. Le attività che inserisci in **Lavoro - The Machine** o **Personale - The Machine** vengono assegnate alla categoria corrispondente e la relativa scheda mostra **Lavoro e personale**. Le attività completate di recente restano per riferimento e non diventano attività da fare.

Sposta un’attività tra queste due liste e si sposterà anche la relativa attività da fare. Google Tasks non viene mai condiviso con una Fleet di lavoro.

Le liste più lunghe potrebbero richiedere più passaggi. Al termine dell’importazione, **Movimenti** mostra quante attività sono state importate. In seguito, vengono importate le nuove attività e quelle in scadenza oggi o scadute da poco, quando diventano rilevanti. Se hai creato un’attività da un messaggio Gmail, questa rimanda al messaggio. Se la conversazione ha già un’attività da fare aperta dallo stesso indirizzo Gmail, l’attività viene aggiunta a quella esistente.

## Cosa rimane sincronizzato

- Se completi un’attività in Google Tasks, qui viene chiusa la relativa attività da fare. **Annulla** la riapre.
- Se riapri un’attività in Google Tasks, qui può riaprirsi anche la relativa attività da fare. Le modifiche al titolo o alla data di scadenza di un’attività aperta vengono riportate anche qui.
- Se elimini una delle tue attività in Google Tasks, il collegamento viene interrotto e qui l’attività da fare rimane.

## Le tue attività da fare in Google Tasks

Anche le tue attività da fare in **Per te** compaiono in Google Tasks, con la data di scadenza e un link all’attività da fare nelle note dell’attività: quelle personali in una lista chiamata **Personale - The Machine**, quelle di lavoro in **Lavoro - The Machine**. Puoi rinominare queste liste. Un’attività da fare la cui area non è ancora certa viene assegnata a Lavoro e spostata quando l’area viene definita.

I messaggi dell’attività da fare rimangono qui. Se sposti una copia in un’altra lista, il collegamento rimane, purché le note continuino a contenerlo.

- Se qui selezioni Fatto o Non serve, l’attività viene completata in Google Tasks, comprese quelle che hai creato tu e chiudi personalmente. **Annulla** la riapre in Google Tasks. In Google Tasks non viene eliminato nulla.
- Se elimini una copia in Google Tasks, qui la relativa attività da fare viene chiusa come Non serve e puoi usare **Annulla**.
- Se completi un’attività in Google Tasks, qui viene chiusa la relativa attività da fare, proprio come per le attività che hai creato tu.

Se colleghi più app per le attività, come Google Tasks e Todoist o due account Google Tasks, ognuna riceve tutte le attività da fare. Se ne completi una in un’app, qui viene chiusa l’attività da fare e anche le sue copie nelle altre app.

Per disattivare questa funzione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continueranno a essere importate. Quando la riattivi, solo le attività che deciderai da quel momento in poi verranno inviate a Google Tasks.

## Collegalo

In **Connessioni**, premi **+ Aggiungi**, scegli Google Tasks, poi **Accedi con Google** e consenti l’accesso alle tue attività. Google te lo chiede direttamente, solo quando aggiungi Google Tasks. Il primo accesso a Google non include mai questa richiesta. Se rifiuti, non cambia nient’altro: Gmail e Calendar rimangono collegati come prima. Se gestisci The Machine in autonomia, collegala prima al tuo account.

## Rimuovilo

In **Connessioni**, apri Google Tasks, poi **Dettagli** e **Disconnetti**. Verrà revocato solo l’accesso alle tue attività: Gmail e Calendar rimangono collegati. Le attività da fare già importate restano qui e le tue liste di Google Tasks non cambiano.
