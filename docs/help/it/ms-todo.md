---
title: Microsoft To Do
area: connections
summary: Importa in The Machine le attività aperte di Microsoft To Do e ritrova lì anche le tue attività. Se ne completi una da una parte, risulta completata anche dall’altra.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: db9c2aa2e6a13624
---
## Sposta le tue attività

Collega Microsoft To Do per importare le attività aperte dalle tue liste personali. Non serve esportarle prima. Verranno importati anche i titoli e le scadenze. Le liste condivise non vengono importate. Ogni attività viene assegnata a Lavoro o Personale in base al contenuto, come quelle che aggiungi tu. Le attività che inserisci in **Lavoro - The Machine** o **Personale - The Machine** vengono assegnate alla rispettiva area. Le attività completate di recente vengono conservate come contesto, ma non diventano attività.

Sposta un’attività tra queste due liste e si sposta anche la relativa attività qui. Microsoft To Do non viene mai condiviso con una Fleet di lavoro.

Le liste più grandi potrebbero richiedere più passaggi. Al termine dell’importazione, in **Movimenti** trovi il numero di attività importate. In seguito, vengono importate quando serve anche le nuove attività e quelle in scadenza oggi o scadute da poco. Un’email contrassegnata rimanda a Outlook. Se la stessa conversazione ha già un’attività aperta dalla tua casella Outlook collegata, l’attività viene aggiunta a quella esistente.

## Cosa resta sincronizzato

- Se completi un’attività in Microsoft To Do, qui viene chiusa. **Annulla** la ripristina.
- Se riapri un’attività in Microsoft To Do, qui potrebbe riaprirsi anche l’attività corrispondente. Le modifiche al titolo o alla scadenza di un’attività aperta vengono riportate anche qui.
- Se sposti un’attività a un giorno successivo, la relativa attività qui viene posticipata fino a quel giorno. Se la sposti a oggi o a un giorno precedente, l’attività posticipata viene riattivata. Un’attività con Invia più tardi mantiene il suo orario.
- Se elimini una delle tue attività in Microsoft To Do, il collegamento viene interrotto e l’attività resta qui.

## Le tue attività in Microsoft To Do

Le attività in **Per te** compaiono anche in Microsoft To Do, con la relativa scadenza e un link per tornare all’attività qui: quelle Personali in una lista chiamata **Personale - The Machine**, quelle di Lavoro in **Lavoro - The Machine**. Puoi rinominare queste liste. Un’attività la cui area non è ancora certa viene assegnata a Lavoro e spostata quando l’area viene definita.

I messaggi dell’attività restano qui. Una lista chiamata **The Machine** creata in precedenza diventa **Lavoro - The Machine**, con le sue attività.

Quando posticipi un’attività, la sua copia resta aperta e viene spostata al giorno in cui torna. Se è in attesa di altre persone, la copia riceve la categoria **In attesa** e viene spostata al momento in cui è ora di ricontattarle. La scadenza dell’attività resta nelle note come riga «Scadenza», a meno che le note non abbiano una formattazione, che non viene mai modificata. Tornando in **Per te**, vengono trasferite solo le attività aggiunte dalla tua Machine.

Se una di queste liste è condivisa, le copie non vengono inserite lì. Se sposti una copia in un’altra delle tue liste non condivise, il collegamento resta attivo. Se sposti un’attività in una lista condivisa o condividi la sua lista, la tua Machine smette di modificarla.

- Se qui contrassegni un’attività come Fatto o Non serve, l’attività viene completata in Microsoft To Do. Questo vale anche per le tue attività, quando le chiudi tu. **Annulla** la riapre lì. Le tue attività non vengono mai eliminate da Microsoft To Do. Microsoft To Do non può spostare un’attività tra liste, quindi quando una copia cambia area ne viene creata una nuova nell’altra lista e la vecchia viene rimossa. Una copia a cui aggiungi note, un promemoria o un file resta dov’è.
- Se elimini una copia in Microsoft To Do, la relativa attività qui viene chiusa come Non serve. Puoi usare **Annulla** per ripristinarla.
- Se completi un’attività in Microsoft To Do, la relativa attività qui viene chiusa, come succede con le tue attività.

Se colleghi più app per le attività, per esempio Microsoft To Do e Todoist o due account Microsoft To Do, ognuna riceve tutte le attività. Se ne completi una in un’app, l’attività viene chiusa qui e anche le sue copie nelle altre app.

Per interrompere questa sincronizzazione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continueranno a essere importate. Quando riattivi l’opzione, da quel momento in poi verranno trasferite in Microsoft To Do solo le attività che decidi tu.

## Collega Microsoft To Do

In **Connessioni**, premi **+ Aggiungi**, scegli Microsoft To Do, poi **Accedi con Microsoft** e consenti l’accesso. Puoi usare un account personale, aziendale o scolastico. Non ti viene chiesto se usare Lavoro o Personale: la scheda mostra **Lavoro e personale**. Se usi una Machine ospitata, puoi trovarlo anche in **Altre fonti** nella pagina di configurazione. Se gestisci The Machine in autonomia, prima collegala al tuo account.

## Rimuovi Microsoft To Do

In **Connessioni**, apri Microsoft To Do, poi **Dettagli** e **Disconnetti**. Se usi una Machine ospitata, seleziona **Rimuovi** nella pagina di configurazione. Le attività già importate restano qui e le tue liste di Microsoft To Do rimangono invariate.
