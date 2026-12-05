---
title: Microsoft To Do
area: connections
summary: Importa in The Machine le attività aperte di Microsoft To Do e visualizza anche lì le tue attività. Se ne completi una da una parte, risulta completata anche dall’altra.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: a23d1220e4cd0fd7
---
## Sposta le tue attività

Collega Microsoft To Do per importare le attività aperte dalle tue liste personali. Non serve esportarle prima. Verranno importati anche i titoli e le scadenze. Le liste condivise non vengono importate. Le attività completate di recente vengono conservate per darti contesto, ma non diventano attività da fare.

Le liste lunghe potrebbero richiedere più passaggi. Quando l’importazione è terminata, **Movimenti** mostra quante attività sono state importate. In seguito, vengono importate le nuove attività e quelle in scadenza oggi o scadute da poco, quando sono pertinenti. Un’email contrassegnata rimanda a Outlook. Se la stessa conversazione ha già un’attività aperta dalla tua casella Outlook collegata, la nuova attività viene associata a quella esistente.

## Cosa resta sincronizzato

- Se completi un’attività in Microsoft To Do, anche qui viene completata. **Annulla** la ripristina.
- Se riapri un’attività in Microsoft To Do, puoi riaprire anche quella qui. Anche le modifiche al titolo o alla scadenza di un’attività aperta vengono riportate qui.
- Se elimini una delle tue attività in Microsoft To Do, il collegamento viene interrotto e l’attività resta qui.

## Le tue attività in Microsoft To Do

Anche le tue attività in **Per te** compaiono in Microsoft To Do, con la relativa scadenza e un link all’attività qui: quelle personali in una lista chiamata **Personale - The Machine**, quelle di lavoro in **Lavoro - The Machine**. Puoi rinominare queste liste. Se non è ancora chiaro a quale area appartiene un’attività, viene aggiunta a Lavoro e spostata quando l’area è nota.

I messaggi dell’attività restano qui. Una lista chiamata **The Machine** che avevi già diventa **Lavoro - The Machine**, insieme alle sue attività.

Quando un’attività esce da **Per te** (perché è in attesa di altre persone o perché la posticipi), la sua copia viene contrassegnata come completata in Microsoft To Do. Quando l’attività torna, viene riaperta. Se una di queste liste è condivisa, non vengono aggiunte copie. Se sposti una copia in un’altra delle tue liste non condivise, il collegamento resta attivo. Se sposti un’attività in una lista condivisa o condividi la sua lista, la tua Machine smette di modificarla.

- Se qui contrassegni un’attività come Fatto o Non serve, viene completata in Microsoft To Do, anche se è una tua attività che completi tu. **Annulla** la riapre lì. Le tue attività non vengono mai eliminate da Microsoft To Do. Microsoft To Do non può spostare un’attività da una lista all’altra, quindi se cambia area viene creata una nuova copia nell’altra lista e quella precedente viene rimossa. Se aggiungi note, un promemoria o un file a una copia, questa resta dov’è.
- Se elimini una copia in Microsoft To Do, la relativa attività qui viene chiusa come Non serve. Puoi usare **Annulla** per ripristinarla.
- Se completi un’attività in Microsoft To Do, viene completata anche qui, come per le tue attività.

Se colleghi più app per le attività (Microsoft To Do e Todoist, oppure due account Microsoft To Do), ognuna riceve tutte le attività. Se ne completi una in un’app, l’attività viene completata qui e anche le sue copie nelle altre app.

Per interrompere questa sincronizzazione, disattiva **Può fare cose** in **Dettagli**. Le tue attività continueranno a essere importate. Quando riattivi l’opzione, da quel momento in poi vengono inviate a Microsoft To Do solo le attività che scegli.

## Collegalo

In **Connessioni**, premi **+ Aggiungi**, scegli Microsoft To Do, poi **Accedi con Microsoft** e autorizza l’accesso. Puoi usare un account personale, di lavoro o scolastico. Se usi una Machine ospitata, puoi trovare Microsoft To Do anche in **Altre fonti** nella pagina di configurazione. Se gestisci The Machine in autonomia, collegala prima al tuo account.

## Rimuovilo

In **Connessioni**, apri Microsoft To Do, poi **Dettagli** e **Disconnetti**. Se usi una Machine ospitata, seleziona **Rimuovi** nella pagina di configurazione. Le attività già importate restano qui e le tue liste Microsoft To Do non cambiano.
