---
title: Microsoft To Do
area: connections
summary: Importa in The Machine le attività aperte di Microsoft To Do e visualizza anche lì le tue attività. Se ne completi una in un’app, risulta completata anche nell’altra.
covers: connector:ms_todo
code: connectors/ms_todo.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 59997092f0868d94
---
## Sposta le tue attività

Collega Microsoft To Do per importare le attività aperte dalle tue liste. Non serve esportarle prima. I titoli e le scadenze vengono importati insieme alle attività. Le liste condivise non vengono importate. Ogni attività viene assegnata a Lavoro o Personale in base all’argomento, come quelle che aggiungi tu. Le attività che sposti in **Lavoro - The Machine** o **Personale - The Machine** vengono assegnate all’area corrispondente. Le attività completate di recente vengono conservate come contesto e non diventano attività da fare.

Se sposti un’attività tra queste due liste, si sposta anche la relativa attività da fare. Microsoft To Do non viene mai condiviso con una Fleet di lavoro.

Le liste grandi potrebbero richiedere più passaggi. Al termine dell’importazione, **Movimenti** mostra quante attività da fare sono state importate. In seguito vengono importate le nuove attività e quelle in scadenza oggi o scadute da poco, quando diventano rilevanti. Le email contrassegnate includono un link a Outlook. Se nella tua casella Outlook collegata c’è già un’attività da fare aperta per la stessa conversazione, l’attività viene aggiunta a quella esistente.

## Cosa resta sincronizzato

- Se completi un’attività in Microsoft To Do, qui viene chiusa anche l’attività da fare. **Annulla** la riapre.
- Se riapri un’attività in Microsoft To Do, qui potrebbe riaprirsi anche l’attività da fare. Le modifiche al titolo o alla scadenza di un’attività aperta vengono applicate anche qui.
- Se sposti un’attività a un giorno successivo, la relativa attività da fare viene posticipata fino a quel giorno. Se la sposti a oggi o a un giorno precedente, l’attività da fare posticipata viene riaperta. Un’attività da fare con un invio programmato mantiene il suo orario.
- Se elimini una delle tue attività in Microsoft To Do, il collegamento viene interrotto e l’attività da fare resta qui.

## Le tue attività da fare in Microsoft To Do

Anche le tue attività da fare aperte vengono visualizzate in Microsoft To Do, comprese quelle posticipate e in attesa, con la relativa scadenza e un link all’attività da fare: quelle personali nella lista **Personale - The Machine**, quelle di lavoro in **Lavoro - The Machine**. Puoi rinominare queste liste. Un’attività da fare la cui area non è ancora certa viene assegnata a Lavoro e spostata quando se ne conosce l’area.

I messaggi dell’attività da fare restano qui. Una lista già chiamata **The Machine** diventa **Lavoro - The Machine**, insieme alle sue attività.

Microsoft To Do non può ricevere istruzioni da altre app. Perciò le copie che richiedono il tuo intervento vengono contrassegnate come importanti, mentre quelle in attesa e posticipate no. Ordina una lista per importanza per vederle in cima. Se modifichi l’importanza, la modifica resta finché l’attività da fare non si sposta.

Quando posticipi un’attività da fare, la relativa copia resta aperta e viene spostata al giorno in cui torna. Quando è in attesa di altre persone, la copia riceve la categoria **In attesa** e viene spostata al momento del controllo. La scadenza originale resta sull’attività da fare in The Machine. Le tue note restano come le hai scritte.

Se sposti manualmente una copia a un giorno successivo, si sposta anche l’attività da fare, insieme alle altre copie. Una data impostata da The Machine non viene mai considerata un nuovo posticipo.

Una copia sospesa per una notifica programmata resta aperta e mantiene quella data finché l’attività da fare non viene chiusa o la sospensione non termina. Altrimenti, un’attività da fare che risulta completata viene contrassegnata come completata in Microsoft To Do e riaperta se torna attiva. Se cambi il titolo qui, la modifica viene applicata anche alla copia, a meno che tu non abbia modificato il titolo in Microsoft To Do nel frattempo. In quel caso, prevale la tua modifica.

Se una di queste liste è condivisa, le copie non vengono aggiunte. Se sposti una copia in un’altra delle tue liste non condivise, il collegamento resta attivo. Se sposti un’attività in una lista condivisa o condividi la sua lista, la tua Machine smette di modificarla.

- Se qui scegli Fatto o Non serve, l’attività viene completata in Microsoft To Do, anche quando chiudi una tua attività manualmente. **Annulla** la riapre lì. Le tue attività non vengono mai eliminate da Microsoft To Do. Microsoft To Do non può spostare un’attività tra liste. Perciò, se cambia area, viene creata di nuovo nell’altra lista e la vecchia copia viene rimossa. Una copia a cui hai aggiunto note, un promemoria o un file resta dov’è.
- Se elimini una copia in Microsoft To Do, qui la relativa attività da fare viene chiusa come Non serve. Puoi usare **Annulla** per ripristinarla.
- Se completi un’attività in Microsoft To Do, qui viene chiusa anche la relativa attività da fare, come per le tue attività.

Se colleghi più app per le attività, per esempio Microsoft To Do e Todoist oppure due account Microsoft To Do, ognuna riceve tutte le attività da fare. Se ne completi una in un’app, l’attività da fare viene chiusa qui e anche le sue copie nelle altre app.

Per interrompere la sincronizzazione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continueranno a essere importate. Quando riattivi l’opzione, solo le attività che scegli da quel momento in poi verranno inviate a Microsoft To Do.

## Collega Microsoft To Do

In **Connessioni**, premi **+ Aggiungi**, scegli Microsoft To Do, poi **Accedi con Microsoft** e autorizza l’accesso. Puoi usare un account personale, di lavoro o scolastico. Non ti viene chiesto di scegliere Lavoro o Personale: sulla scheda compare **Lavoro e personale**. Se usi una Machine ospitata, puoi trovarlo anche in **Altre fonti** nella pagina di configurazione. Se gestisci The Machine in autonomia, prima collegala al tuo account.

## Rimuovi Microsoft To Do

In **Connessioni**, apri Microsoft To Do, poi **Dettagli** e **Disconnetti**. Se usi una Machine ospitata, **Rimuovi ↗** apre la pagina di configurazione: premi **Rimuovi** lì. Le attività da fare già importate restano qui e le tue liste Microsoft To Do non cambiano.
