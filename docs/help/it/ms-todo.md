---
title: Microsoft To Do
area: connections
summary: Porta le attività aperte di Microsoft To Do in The Machine e visualizza lì anche le tue attività. Se ne completi una in una delle due app, risulta completata anche nell’altra.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 33d930e60f0cf7a8
---
## Sposta le attività

Collega Microsoft To Do per importare le attività aperte dalle tue liste personali. Non serve esportarle prima. I titoli e le scadenze vengono importati con le attività. Le liste condivise non vengono importate. Ogni attività viene assegnata a Lavoro o Personale in base al suo contenuto, come un’attività che aggiungi. Un’attività che sposti in **Lavoro - The Machine** o **Personale - The Machine** viene assegnata alla stessa area. Le attività completate di recente vengono conservate come riferimento, ma non diventano attività.

Se sposti un’attività tra queste due liste, si sposta anche la relativa attività qui. Microsoft To Do non viene mai condiviso con una Fleet di lavoro.

Le liste più lunghe potrebbero richiedere alcuni passaggi. Al termine dell’importazione, **Movimenti** mostra quante attività sono state importate. In seguito, vengono importate man mano che diventano rilevanti le nuove attività e quelle in scadenza oggi o scadute da poco. Un’email contrassegnata rimanda a Outlook. Se la conversazione ha già un’attività aperta dalla tua casella Outlook collegata, l’attività viene aggiunta a quella esistente.

## Cosa resta sincronizzato

- Se completi un’attività in Microsoft To Do, qui viene completata anche la relativa attività. **Annulla** la ripristina.
- Se riapri un’attività in Microsoft To Do, qui potrebbe riaprirsi anche la relativa attività. Qui vengono aggiornate anche le modifiche al titolo o alla scadenza di un’attività aperta.
- Se sposti un’attività a un giorno successivo, la relativa attività viene posticipata fino a quel giorno. Se la sposti a oggi o a un giorno precedente, un’attività posticipata torna attiva. Un’attività con Invia più tardi mantiene il proprio orario.
- Se elimini una delle tue attività in Microsoft To Do, il collegamento viene interrotto e l’attività resta qui.

## Le tue attività in Microsoft To Do

Le tue attività aperte compaiono anche in Microsoft To Do, incluse quelle posticipate e in attesa, con la relativa scadenza e un link all’attività: quelle personali in una lista chiamata **Personale - The Machine**, quelle di lavoro in **Lavoro - The Machine**. Puoi rinominare queste liste. Un’attività la cui area non è ancora certa viene assegnata a Lavoro e spostata quando l’area è nota.

I messaggi dell’attività restano qui. Una lista chiamata **The Machine** già esistente diventa **Lavoro - The Machine**, con le relative attività.

Microsoft To Do non può ricevere istruzioni da altre app, quindi le copie che richiedono il tuo intervento vengono contrassegnate come importanti, mentre quelle in attesa o posticipate no. Ordina una lista per importanza per vederle in cima. Se modifichi l’importanza manualmente, resta invariata finché l’attività non si sposta.

Quando posticipi un’attività, la relativa copia resta aperta e viene spostata al giorno in cui torna attiva. Quando è in attesa di altre persone, la copia riceve la categoria **In attesa** e viene spostata al momento in cui è ora di ricontattarle. La scadenza originale resta nell’attività in The Machine. Le tue note restano come le hai scritte.

Se sposti manualmente una copia a un giorno successivo, anche l’attività viene spostata, insieme alle sue altre copie. Una data impostata da The Machine non viene mai considerata un nuovo posticipo.

Una copia sospesa per una notifica programmata resta aperta e mantiene quella data finché l’attività non viene completata o la sospensione non termina. Negli altri casi, un’attività che sembra completata viene contrassegnata come completata in Microsoft To Do e riaperta se torna attiva. Se cambi qui il titolo, la modifica viene applicata anche alla copia, a meno che tu non abbia modificato il titolo in Microsoft To Do nel frattempo: in quel caso, prevale il titolo che hai impostato lì.

Se una di queste liste è condivisa, le copie non vengono aggiunte. Se sposti una copia in un’altra delle tue liste non condivise, il collegamento resta attivo. Se sposti un’attività in una lista condivisa o condividi la sua lista, la tua Machine smette di modificarla.

- Se qui scegli **Fatto** o **Non serve**, l’attività viene completata in Microsoft To Do, anche se è una delle tue attività e la completi tu. **Annulla** la riapre lì. Le tue attività non vengono mai eliminate da Microsoft To Do. Microsoft To Do non può spostare un’attività tra liste, quindi se cambia area viene creata di nuovo nell’altra lista e la vecchia copia viene rimossa. Una copia a cui hai aggiunto note, un promemoria o un file resta dov’è.
- Se elimini una copia in Microsoft To Do, qui la relativa attività viene completata come **Non serve**, con **Annulla**.
- Se completi un’attività in Microsoft To Do, qui viene completata anche la relativa attività, come per le tue attività.

Se hai collegato più app per le attività, ad esempio Microsoft To Do e Todoist oppure due account Microsoft To Do, ognuna riceve tutte le attività. Se completi un’attività in un’app, qui viene completata anche la relativa attività e vengono completate le sue copie nelle altre app.

Per interrompere questa sincronizzazione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continueranno a essere importate. Se riattivi l’opzione, da quel momento in poi verranno inviate a Microsoft To Do solo le attività che scegli.

## Collega Microsoft To Do

In **Connessioni**, tocca **+ Aggiungi**, scegli Microsoft To Do, poi **Accedi con Microsoft** e consenti l’accesso. Puoi usare un account personale, aziendale o scolastico. Non ti chiede se è Lavoro o Personale: sulla scheda compare **Lavoro e personale**. Su una Machine ospitata, puoi trovarlo anche in **Altre fonti** nella pagina di configurazione. Se gestisci The Machine in autonomia, prima collegala al tuo account.

## Rimuovi Microsoft To Do

In **Connessioni**, apri Microsoft To Do, poi **Dettagli** e **Disconnetti**. Su una Machine ospitata, usa **Rimuovi** nella pagina di configurazione. Le attività già importate restano qui e le tue liste Microsoft To Do non cambiano.
