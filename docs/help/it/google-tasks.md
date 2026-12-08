---
title: Google Tasks
area: connections
summary: Importa in The Machine le attività aperte di Google Tasks e visualizza lì anche le tue attività. Se ne completi una da una parte, risulta completata anche dall’altra.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: b095632d297baaa2
---
## Sposta le attività

Collega Google Tasks per importare le attività aperte delle tue liste. I titoli e le date di scadenza vengono importati insieme alle attività. Ognuna viene assegnata a Lavoro o Personale in base all’argomento, come un’attività che aggiungi tu. Un’attività che sposti in **Lavoro - The Machine** o **Personale - The Machine** viene assegnata a quell’area e la relativa scheda mostra **Lavoro e personale**. Le attività completate di recente vengono conservate come contesto e non diventano attività da gestire.

Sposta un’attività da una di queste liste all’altra e si sposta anche la relativa attività in The Machine. Google Tasks non viene mai condiviso con una Fleet di lavoro.

Le liste più grandi potrebbero richiedere più passaggi. Al termine dell’importazione, **Movimenti** mostra quante attività sono state importate. In seguito, vengono importate man mano le nuove attività e quelle in scadenza oggi o scadute da poco, quando diventano rilevanti. Un’attività creata da un messaggio Gmail rimanda al messaggio. Se la conversazione ha già un’attività aperta dallo stesso indirizzo Gmail, l’attività viene aggiunta a quella esistente.

## Cosa viene sincronizzato

- Se completi un’attività in Google Tasks, l’attività qui viene chiusa. **Annulla** la ripristina.
- Se riapri un’attività in Google Tasks, anche l’attività qui potrebbe riaprirsi. Le modifiche al titolo o alla data di scadenza di un’attività aperta vengono applicate anche qui.
- Se sposti un’attività a un giorno successivo, la relativa attività viene posticipata fino a quel giorno. Spostandola a oggi o a un giorno precedente, un’attività posticipata viene ripristinata. Un’attività con Invia più tardi mantiene il suo orario.
- Se elimini una delle tue attività in Google Tasks, il collegamento viene interrotto e l’attività rimane qui.

## Le tue attività in Google Tasks

Le tue attività aperte vengono visualizzate anche in Google Tasks, comprese quelle posticipate e in attesa, con la data di scadenza e un link all’attività in The Machine nelle note: quelle personali in una lista chiamata **Personale - The Machine**, quelle di lavoro in **Lavoro - The Machine**. Puoi rinominare queste liste. Un’attività la cui area non è ancora certa viene assegnata a Lavoro e spostata quando l’area è nota.

Le copie seguono lo stesso ordine delle attività in The Machine: prima quelle che richiedono il tuo intervento, poi quelle in attesa e infine quelle posticipate, ciascuna con la data in cui torna. Se ne trascini una in un’altra posizione, rimane lì finché non cambia l’ordine in The Machine.

Quando posticipi un’attività, la copia rimane aperta e viene spostata al giorno in cui torna. Quando l’attività è in attesa di altre persone, nelle sue note compare la riga «In attesa di altri» e la copia viene spostata alla data in cui è il momento di fare un controllo. La data di scadenza dell’attività rimane nelle note nella riga «Scadenza». In **Per te** vengono mostrate solo le attività aggiunte dalla tua Machine.

Un’attività che risulta completata viene contrassegnata come tale in Google Tasks e riaperta se torna. Se modifichi qui il titolo, la modifica viene applicata anche alla copia, a meno che nel frattempo tu non abbia modificato il titolo in Google Tasks: in quel caso prevale la tua modifica.

I messaggi dell’attività rimangono qui. Se sposti una copia in un’altra lista, il collegamento rimane, a condizione che le note continuino a contenerlo.

- Completare un’attività qui con Fatto o Non serve completa l’attività in Google Tasks, comprese quelle che hai creato tu e che chiudi personalmente. **Annulla** la riapre lì. Le attività non vengono eliminate da Google Tasks.
- Se elimini una copia in Google Tasks, la relativa attività qui viene chiusa con lo stato Non serve. Puoi ripristinarla con **Annulla**.
- Se completi un’attività in Google Tasks, la relativa attività qui viene chiusa, come succede con le attività che hai creato tu.

Se hai collegato più app di attività, per esempio Google Tasks e Todoist o due account Google Tasks, ognuna riceve tutte le attività. Completando un’attività in un’app, questa viene chiusa qui e anche le sue copie nelle altre app.

Per interrompere questa sincronizzazione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continueranno a essere importate. Se riattivi l’opzione, da quel momento in poi verranno inviate a Google Tasks solo le attività che decidi tu.

## Collegalo

In **Connessioni**, premi **+ Aggiungi**, scegli Google Tasks, poi **Accedi con Google** e consenti l’accesso alle tue attività. Google te lo chiederà direttamente, solo quando aggiungi Google Tasks. Al primo accesso a Google non viene mai richiesto. Se rifiuti, non cambia nient’altro: Gmail e Calendar rimangono collegati come prima. Se gestisci The Machine in autonomia, collegala prima al tuo account.

## Rimuovilo

In **Connessioni**, apri Google Tasks, poi **Dettagli** e **Disconnetti**. Verrà rimosso solo l’accesso alle tue attività: Gmail e Calendar rimarranno collegati. Le attività già importate rimarranno qui e le tue liste di Google Tasks non cambieranno.
