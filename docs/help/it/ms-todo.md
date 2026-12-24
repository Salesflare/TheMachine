---
title: Microsoft To Do
area: connections
summary: Importa in The Machine le attività aperte di Microsoft To Do e visualizza lì anche le tue attività. Se ne completi una da una parte, risulta completata anche dall’altra.
covers: connector:ms_todo
code: connectors/ms_todo.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 9e501138245af7ea
---
## Sposta le tue attività

Collega Microsoft To Do per importare le attività aperte dalle tue liste personali. Non serve esportarle prima. Titoli e date di scadenza vengono importati insieme alle attività. Le liste condivise non vengono importate. Ogni attività viene assegnata a Lavoro o Personale in base all’argomento, come un’attività che aggiungi tu. Le attività che inserisci in **Lavoro - The Machine** o **Personale - The Machine** vengono assegnate alla sezione corrispondente. Le attività completate di recente vengono conservate per dare contesto, ma non diventano attività aperte.

Sposta un’attività tra queste due liste e si sposta anche la relativa attività in The Machine. Microsoft To Do non viene mai condiviso con una Fleet di lavoro.

Le liste più grandi potrebbero richiedere più passaggi. Al termine dell’importazione, **Movimenti** mostra quante attività sono state importate. In seguito vengono importate le nuove attività e quelle in scadenza oggi o scadute da poco, quando è il momento. Le email contrassegnate rimandano a Outlook. Se nella casella Outlook collegata c’è già un’attività aperta per la stessa conversazione, l’attività importata viene aggiunta a quella esistente.

## Cosa resta sincronizzato

- Se completi un’attività in Microsoft To Do, si chiude anche qui. **Annulla** la riapre.
- Se riapri un’attività in Microsoft To Do, potrebbe riaprirsi anche qui. Le modifiche al titolo o alla data di scadenza di un’attività aperta vengono riportate anche qui.
- Se sposti un’attività a un giorno successivo, la relativa attività viene posticipata fino a quel giorno. Se la sposti a oggi o a un giorno precedente, l’attività posticipata viene riaperta. Un’attività con un orario impostato per **Invia più tardi** mantiene quell’orario.
- Se elimini una delle tue attività in Microsoft To Do, il collegamento viene interrotto e l’attività resta qui.

## Le tue attività in Microsoft To Do

Le tue attività aperte compaiono anche in Microsoft To Do, incluse quelle posticipate e in attesa, con la data di scadenza e un link all’attività in The Machine: quelle Personali in una lista chiamata **Personale - The Machine**, quelle di Lavoro in **Lavoro - The Machine**. Puoi rinominare queste liste. Se non è ancora chiaro a quale area appartenga un’attività, viene assegnata a Lavoro e spostata quando l’area viene definita.

I messaggi dell’attività restano qui. Una lista chiamata **The Machine** già esistente diventa **Lavoro - The Machine**, insieme alle sue attività.

Microsoft To Do non può ricevere indicazioni da altre app, quindi le copie che richiedono il tuo intervento vengono contrassegnate come importanti, mentre quelle in attesa o posticipate no. Ordina una lista per importanza per visualizzarle in cima. Se modifichi tu l’importanza, resta così finché l’attività non viene spostata.

Quando posticipi un’attività, la sua copia resta aperta e viene spostata al giorno in cui tornerà. Quando è in attesa di altre persone, la copia riceve la categoria **In attesa** e viene spostata al momento in cui è ora di ricontattarle. La scadenza originale resta sull’attività in The Machine. Le tue note restano come le hai scritte.

Se sposti tu una copia a un giorno successivo, l’attività e le altre sue copie la seguono. Una data impostata da The Machine non viene mai considerata un nuovo posticipo.

Una copia sospesa in attesa di una notifica programmata resta aperta e mantiene quella data finché l’attività non viene completata o la sospensione non termina. Altrimenti, se un’attività risulta completata, viene contrassegnata come completata in Microsoft To Do e riaperta se torna attiva. Se cambi qui il titolo, la modifica viene riportata anche sulla copia, a meno che nel frattempo tu non abbia modificato il titolo in Microsoft To Do: in quel caso prevale la tua versione.

Se una di queste liste è condivisa, le copie non vengono inserite lì. Se sposti una copia in un’altra delle tue liste non condivise, il collegamento resta attivo. Se sposti un’attività in una lista condivisa o condividi la sua lista, la tua Machine smette di modificarla.

- Se qui completi un’attività o indichi che **Non serve**, l’attività viene completata in Microsoft To Do, incluse quelle personali che completi tu. **Annulla** la riapre lì. Le tue attività personali non vengono mai eliminate da Microsoft To Do. Microsoft To Do non può spostare un’attività tra liste, quindi se una copia cambia area viene ricreata nell’altra lista e la copia precedente viene rimossa. Una copia a cui hai aggiunto note, un promemoria o un file resta dov’è.
- Se elimini una copia in Microsoft To Do, la relativa attività qui viene chiusa come Non serve, con **Annulla**.
- Se completi un’attività in Microsoft To Do, si chiude anche qui, come succede per le tue attività personali.

Se hai collegato più app per le attività, come Microsoft To Do e Todoist o due account Microsoft To Do, ognuna riceve tutte le attività. Se ne completi una in un’app, l’attività si chiude qui e anche le sue copie nelle altre app.

Per interrompere questa sincronizzazione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continueranno a essere importate. Se riattivi l’opzione, da quel momento verranno inviate a Microsoft To Do solo le attività che scegli.

## Collega Microsoft To Do

In **Connessioni**, premi **+ Aggiungi**, scegli Microsoft To Do, poi **Accedi con Microsoft** e autorizza l’accesso. Puoi usare un account personale, di lavoro o scolastico. Non ti viene chiesto di scegliere Lavoro o Personale: la scheda mostra **Lavoro e personale**. Se usi una Machine ospitata, puoi trovarlo anche in **Altre fonti** nella pagina di configurazione. Se gestisci The Machine per conto tuo, prima collegala al tuo account.

## Rimuovi Microsoft To Do

In **Connessioni**, apri Microsoft To Do, poi **Dettagli** e **Disconnetti**. Se usi una Machine ospitata, seleziona **Rimuovi** nella pagina di configurazione. Le attività già importate restano qui e le tue liste Microsoft To Do rimangono invariate.
