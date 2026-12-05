---
title: Google Tasks
area: connections
summary: Importa le attività aperte di Google Tasks nella tua Machine e visualizza anche lì le tue attività. Se ne completi una da una parte, risulta completata anche dall’altra.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 9f64aef6d942ab94
---
## Sposta le tue attività

Collega Google Tasks per importare le attività aperte dalle tue liste. Vengono importati anche i titoli e le date di scadenza. Ogni attività viene assegnata a Lavoro o Personale in base al contenuto, come le attività che aggiungi. Un’attività che inserisci in **Lavoro - The Machine** o **Personale - The Machine** va nella sezione corrispondente e la sua scheda mostra **Lavoro e personale**. Le attività completate di recente restano come contesto e non diventano attività.

Sposta un’attività da una di queste due liste all’altra e anche la relativa attività si sposta. Google Tasks non viene mai condiviso con una Fleet di lavoro.

Le liste lunghe potrebbero richiedere più passaggi. Al termine dell’importazione, **Movimenti** mostra quante attività sono state importate. In seguito vengono importate le nuove attività e quelle in scadenza oggi o scadute di recente, quando diventano pertinenti. Un’attività creata da un messaggio Gmail rimanda al messaggio. Se la conversazione contiene già un’attività aperta dallo stesso indirizzo Gmail, l’attività viene aggiunta a quella esistente.

## Cosa resta sincronizzato

- Completare un’attività in Google Tasks completa anche l’attività qui. **Annulla** la ripristina.
- Riaprire un’attività in Google Tasks può riaprire anche l’attività qui. Anche le modifiche al titolo o alla data di scadenza di un’attività aperta vengono riportate qui.
- Se sposti un’attività a un giorno successivo, la relativa attività viene posticipata fino a quel giorno. Se la sposti a oggi o a un giorno precedente, l’attività posticipata viene ripristinata. Un’attività con Invia più tardi mantiene il proprio orario.
- Se elimini una tua attività in Google Tasks, il collegamento viene interrotto e l’attività resta qui.

## Le tue attività in Google Tasks

Le tue attività in **Per te** compaiono anche in Google Tasks, con la data di scadenza e un link all’attività nelle note: quelle personali in una lista chiamata **Personale - The Machine**, quelle di lavoro in **Lavoro - The Machine**. Puoi rinominare queste liste. Un’attività di cui non è ancora chiara l’area viene assegnata a Lavoro e spostata quando l’area è nota.

Quando posticipi un’attività, la sua copia resta aperta e viene spostata al giorno in cui torna. Se l’attività è in attesa di altre persone, nelle note della copia compare la riga «In attesa di altre persone» e la copia viene spostata alla data del prossimo controllo. La data di scadenza dell’attività resta nelle note, nella riga «Scadenza». In **Per te** vengono aggiunte solo le attività create dalla tua Machine.

I messaggi dell’attività restano qui. Se sposti una copia in un’altra lista, il link resta valido finché le note continuano a includerlo.

- Contrassegnare un’attività come Fatto o Non serve qui completa l’attività in Google Tasks, anche se l’hai creata tu e la completi manualmente. **Annulla** la riapre in Google Tasks. In Google Tasks non viene eliminato nulla.
- Se elimini una copia in Google Tasks, l’attività qui viene chiusa come Non serve e puoi usare **Annulla** per ripristinarla.
- Completare un’attività in Google Tasks completa anche la relativa attività qui, come per le attività create da te.

Se hai collegato più app per le attività, per esempio Google Tasks e Todoist o due account Google Tasks, ognuna riceve tutte le attività. Completando un’attività in un’app, la completi qui e anche nelle altre app.

Per interrompere la sincronizzazione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continueranno a essere importate. Se riattivi l’opzione, da quel momento verranno aggiunte a Google Tasks solo le attività che scegli.

## Collega Google Tasks

In **Connessioni**, premi **+ Aggiungi**, scegli Google Tasks, poi **Accedi con Google** e consenti l’accesso alle tue attività. Google lo chiede direttamente e solo quando aggiungi Google Tasks. Il primo accesso a Google non include questa autorizzazione. Se non la concedi, non cambia nient’altro: Gmail e Calendar restano collegati come prima. Se gestisci The Machine autonomamente, associala prima al tuo account.

## Rimuovi Google Tasks

In **Connessioni**, apri Google Tasks, poi **Dettagli** e **Disconnetti**. Viene revocato solo l’accesso alle tue attività: Gmail e Calendar restano collegati. Le attività già importate restano qui e le tue liste di Google Tasks non cambiano.
