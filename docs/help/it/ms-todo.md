---
title: Microsoft To Do
area: connections
summary: Importa in The Machine le attività aperte di Microsoft To Do e visualizza lì anche le tue attività. Se ne completi una in una delle due app, risulta completata anche nell’altra.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: d709207efdc0024c
---
## Sposta le tue attività

Collega Microsoft To Do per importare le attività aperte delle tue liste. Non serve esportarle prima. Verranno importati anche i titoli e le scadenze. Le liste condivise non vengono importate. Ogni attività viene assegnata a Lavoro o Personale in base all’argomento, come le attività che aggiungi tu. Le attività che inserisci in **Lavoro - The Machine** o **Personale - The Machine** vengono assegnate all’area corrispondente. Le attività completate di recente vengono conservate come contesto e non diventano attività.

Se sposti un’attività da una di queste due liste all’altra, anche la relativa attività viene spostata. Microsoft To Do non viene mai condiviso con una Fleet di lavoro.

Le liste più grandi potrebbero richiedere più passaggi. Quando l’importazione è completa, **Movimenti** mostra quante attività sono state importate. In seguito vengono importate, quando diventano pertinenti, le nuove attività e quelle in scadenza oggi o scadute da poco. Un’email contrassegnata rimanda a Outlook. Se la stessa conversazione ha già un’attività aperta dalla casella Outlook collegata, la nuova attività viene aggiunta a quella esistente.

## Cosa resta sincronizzato

- Se completi un’attività in Microsoft To Do, viene chiusa anche qui. **Annulla** la riapre.
- Se riapri un’attività in Microsoft To Do, potrebbe riaprirsi anche qui. Anche le modifiche al titolo o alla scadenza di un’attività aperta vengono applicate qui.
- Se sposti un’attività a un giorno successivo, l’attività corrispondente viene posticipata fino a quel giorno. Se la sposti a oggi o a un giorno precedente, l’attività posticipata viene riaperta. Un’attività con l’opzione Invia più tardi mantiene il suo orario.
- Se elimini una delle tue attività in Microsoft To Do, il collegamento viene interrotto e l’attività resta qui.

## Le tue attività in Microsoft To Do

Le tue attività aperte compaiono anche in Microsoft To Do, incluse quelle posticipate e quelle in attesa, con la relativa scadenza e un collegamento all’attività: quelle Personali in una lista chiamata **Personale - The Machine**, quelle di Lavoro in **Lavoro - The Machine**. Puoi rinominare queste liste. Un’attività di cui non è ancora chiara l’area viene assegnata a Lavoro e spostata quando l’area è nota.

I messaggi dell’attività restano qui. Una lista chiamata **The Machine** già esistente diventa **Lavoro - The Machine**, insieme alle sue attività.

Quando posticipi un’attività, la sua copia resta aperta e viene spostata al giorno in cui torna. Quando è in attesa di altre persone, la copia riceve la categoria **In attesa** e viene spostata al giorno in cui è il momento di ricontattarle. La scadenza dell’attività resta nelle note come una riga «Scadenza», a meno che le note non abbiano una formattazione, che non viene mai modificata. In **Per te**, vengono mostrate solo le attività aggiunte dalla tua Machine.

Un’attività che sembra completata viene contrassegnata come completata in Microsoft To Do e riaperta se torna attiva. Se modifichi il titolo qui, la modifica viene applicata anche alla copia, a meno che nel frattempo tu non abbia modificato il titolo in Microsoft To Do. In quel caso, prevale il titolo in Microsoft To Do.

Se una di queste liste è condivisa, non vengono inserite copie. Se sposti una copia in un’altra delle tue liste non condivise, il collegamento resta attivo. Se sposti un’attività in una lista condivisa o condividi la sua lista, la tua Machine smette di modificarla.

- Se qui imposti un’attività come Fatto o Non serve, viene completata in Microsoft To Do, incluse le tue attività quando le chiudi tu. **Annulla** la riapre lì. Le tue attività non vengono mai eliminate da Microsoft To Do. Microsoft To Do non può spostare un’attività da una lista all’altra, quindi, se cambia area, ne viene creata una copia nell’altra lista e quella precedente viene rimossa. Una copia a cui hai aggiunto note, un promemoria o un file resta dov’è.
- Se elimini una copia in Microsoft To Do, la relativa attività viene chiusa qui come Non serve, con **Annulla**.
- Se completi un’attività in Microsoft To Do, viene chiusa qui, come per le tue attività.

Se colleghi più app per le attività (Microsoft To Do e Todoist, oppure due account Microsoft To Do), ognuna riceve tutte le attività. Se ne completi una in un’app, l’attività viene chiusa qui e anche le sue copie nelle altre app.

Per interrompere questa sincronizzazione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continueranno a essere importate. Quando riattivi l’opzione, da quel momento in poi verranno inviate a Microsoft To Do solo le attività che decidi tu.

## Collega Microsoft To Do

In **Connessioni**, seleziona **+ Aggiungi**, scegli Microsoft To Do, poi **Accedi con Microsoft** e autorizza l’accesso. Puoi usare un account personale, di lavoro o scolastico. Non ti chiede di scegliere tra Lavoro e Personale: la scheda mostra **Lavoro e personale**. Se usi una Machine ospitata, puoi trovarlo anche in **Altre fonti** nella pagina di configurazione. Se gestisci The Machine in autonomia, collegala prima al tuo account.

## Rimuovi Microsoft To Do

In **Connessioni**, apri Microsoft To Do, poi **Dettagli** e **Disconnetti**. Se usi una Machine ospitata, seleziona **Rimuovi** nella pagina di configurazione. Le attività già importate restano qui e le tue liste di Microsoft To Do non cambiano.
