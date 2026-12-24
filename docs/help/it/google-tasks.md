---
title: Google Tasks
area: connections
summary: Porta le attività aperte di Google Tasks in The Machine e visualizza lì anche le tue attività. Se ne completi una in una delle due app, risulta completata in entrambe.
covers: connector:google_tasks
code: connectors/google_tasks.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 67d671646ed82eba
---
## Sposta le tue attività

Collega Google Tasks per importare le attività aperte dai tuoi elenchi. Verranno importati anche i titoli e le scadenze. Ogni attività viene assegnata a Lavoro o Personale in base all’argomento, come le attività che aggiungi tu. Se sposti un’attività in **Lavoro - The Machine** o **Personale - The Machine**, verrà assegnata a quell’area e la sua scheda mostrerà **Lavoro e personale**. Le attività completate di recente vengono conservate come contesto e non diventano attività.

Se sposti un’attività tra questi due elenchi, si sposta anche la relativa attività. Google Tasks non viene mai condiviso con una Fleet di lavoro.

Gli elenchi lunghi potrebbero richiedere più passaggi. Al termine dell’importazione, **Movimenti** mostra quante attività sono state importate. In seguito, vengono importate le nuove attività e quelle in scadenza oggi o scadute di recente, quando sono pertinenti. Un’attività creata da un messaggio di Gmail rimanda al messaggio. Se quella conversazione ha già un’attività aperta dallo stesso indirizzo Gmail, l’attività si aggiunge a quella esistente.

## Cosa resta sincronizzato

- Se completi un’attività in Google Tasks, qui viene chiusa la relativa attività. **Annulla** la riapre.
- Se riapri un’attività in Google Tasks, potrebbe riaprirsi anche la relativa attività qui. Le modifiche al titolo o alla scadenza di un’attività aperta vengono applicate anche qui.
- Se sposti un’attività a un giorno successivo, la relativa attività viene posticipata fino a quel giorno. Se la sposti a oggi o a un giorno precedente, la relativa attività posticipata viene riattivata. Un’attività con un orario di Invia più tardi mantiene quell’orario.
- Se elimini una delle tue attività in Google Tasks, il collegamento viene interrotto e la relativa attività resta qui.

## Le tue attività in Google Tasks

Anche le tue attività aperte compaiono in Google Tasks, incluse quelle posticipate e in attesa, con la scadenza e un link all’attività nelle note. Quelle personali sono in un elenco chiamato **Personale - The Machine**, quelle di lavoro in **Lavoro - The Machine**. Puoi rinominare questi elenchi. Un’attività di cui non è ancora chiaro l’ambito viene assegnata a Lavoro e spostata quando l’ambito è noto.

Le copie seguono lo stesso ordine delle tue attività in The Machine: prima quelle che richiedono il tuo intervento, poi quelle in attesa e infine quelle posticipate, ognuna con la data in cui torna attiva. Se ne trascini una altrove, resta lì finché l’ordine in The Machine non cambia.

Quando posticipi un’attività, la relativa copia resta aperta e viene spostata al giorno in cui torna attiva. Se è in attesa di altre persone, la copia viene spostata al momento in cui è ora di ricontattarle. La scadenza originale resta nell’attività in The Machine. Nelle note della copia c’è una riga **Apri in The Machine**, insieme a qualsiasi altra nota che hai aggiunto.

Google Tasks conserva solo il giorno. Se sposti tu una copia a un giorno successivo, l’attività e le altre sue copie si spostano di conseguenza. Una data impostata da The Machine non viene mai considerata un nuovo posticipo.

Una copia in attesa di una notifica programmata resta aperta e assume quella data finché l’attività non viene chiusa o l’attesa non termina. Negli altri casi, un’attività che sembra completata viene contrassegnata come completata in Google Tasks e si riapre se torna attiva. Se cambi il titolo qui, viene aggiornato anche quello della copia, a meno che tu non abbia modificato nel frattempo il titolo in Google Tasks. In quel caso, prevale il titolo scelto da te.

I messaggi dell’attività restano qui. Se sposti una copia in un altro elenco, il collegamento resta attivo, purché le note continuino a contenerlo.

- Se qui contrassegni un’attività come **Fatto** o **Non serve**, l’attività viene completata in Google Tasks, anche se è una tua attività che chiudi manualmente. **Annulla** la riapre in Google Tasks. Non viene eliminato nulla da Google Tasks.
- Se elimini una copia in Google Tasks, la relativa attività qui viene chiusa come Non serve, con **Annulla**.
- Se completi un’attività in Google Tasks, si chiude anche la relativa attività qui, come succede con le tue attività.

Se hai collegato più app per le attività, ad esempio Google Tasks e Todoist o due account Google Tasks, ognuna riceve tutte le attività. Se ne completi una in un’app, la relativa attività qui e le sue copie nelle altre app vengono chiuse.

Per interrompere questa sincronizzazione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continueranno a essere importate. Se riattivi l’opzione, solo le attività che deciderai da quel momento in poi verranno inviate a Google Tasks.

## Collega Google Tasks

In **Connessioni**, premi **+ Aggiungi**, scegli Google Tasks, poi seleziona **Accedi con Google** e consenti l’accesso alle tue attività. Google lo chiede direttamente, solo quando aggiungi Google Tasks. Al primo accesso a Google non viene mai richiesto. Se rifiuti, non cambia nient’altro: Gmail e Calendar restano collegati come prima. Se usi The Machine in autonomia, collegalo prima al tuo account.

## Rimuovi Google Tasks

In **Connessioni**, apri Google Tasks, poi **Dettagli** e **Disconnetti**. Verrà rimosso solo l’accesso alle tue attività: Gmail e Calendar resteranno collegati. Le attività già importate resteranno qui e i tuoi elenchi di Google Tasks non cambieranno.
