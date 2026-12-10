---
title: Microsoft To Do
area: connections
summary: Importa in The Machine le attività aperte di Microsoft To Do e visualizza lì anche le tue attività. Se ne completi una in una delle due app, risulta completata in entrambe.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 9b0bfc5f6eb183b2
---
## Sposta le tue attività

Collega Microsoft To Do per importare le attività aperte dai tuoi elenchi personali. Non serve esportarle prima. Verranno importati anche i titoli e le scadenze. Gli elenchi condivisi non vengono importati. Ogni attività viene assegnata a Lavoro o Personale in base all’argomento, come quelle che aggiungi tu. Se sposti un’attività in **Lavoro - The Machine** o **Personale - The Machine**, verrà assegnata a quell’area. Le attività completate di recente vengono conservate come contesto e non diventano attività da fare.

Se sposti un’attività tra questi due elenchi, si sposta anche la relativa attività da fare. Microsoft To Do non viene mai condiviso con una Fleet di lavoro.

Gli elenchi più grandi potrebbero richiedere più passaggi. Al termine dell’importazione, **Movimenti** mostra quante attività da fare sono state importate. In seguito, vengono importate le nuove attività e quelle in scadenza oggi o scadute da poco, quando diventano rilevanti. Un’email contrassegnata rimanda a Outlook. Se nella tua casella Outlook collegata c’è già un’attività da fare aperta per la stessa conversazione, l’attività viene aggiunta a quella esistente.

## Cosa resta sincronizzato

- Se completi un’attività in Microsoft To Do, qui viene chiusa l’attività da fare. **Annulla** la ripristina.
- Se riapri un’attività in Microsoft To Do, qui potrebbe riaprirsi anche l’attività da fare. Le modifiche al titolo o alla scadenza di un’attività aperta vengono riportate anche qui.
- Se sposti un’attività a un giorno successivo, la relativa attività da fare viene posticipata fino a quel giorno. Se la sposti a oggi o a un giorno precedente, l’attività da fare posticipata viene riaperta. Un’attività da fare con un orario di invio impostato con Invia più tardi mantiene quell’orario.
- Se elimini una delle tue attività in Microsoft To Do, il collegamento viene interrotto e l’attività da fare resta qui.

## Le tue attività da fare in Microsoft To Do

Le attività da fare aperte compaiono anche in Microsoft To Do, incluse quelle posticipate e in attesa, con la relativa scadenza e un link all’attività da fare: quelle personali nell’elenco **Personale - The Machine**, quelle di lavoro in **Lavoro - The Machine**. Puoi rinominare questi elenchi. Se non è ancora chiaro a quale area appartiene un’attività da fare, viene assegnata a Lavoro e spostata quando l’area è nota.

I messaggi dell’attività da fare restano qui. Un elenco chiamato **The Machine** creato in precedenza diventa **Lavoro - The Machine** e mantiene le sue attività.

Microsoft To Do non può ricevere indicazioni di priorità da altre app, quindi le copie per cui serve il tuo intervento vengono contrassegnate come importanti, mentre quelle in attesa o posticipate no. Ordina un elenco per importanza per visualizzarle in cima. Se modifichi l’importanza manualmente, resta invariata finché l’attività da fare non viene spostata.

Quando posticipi un’attività da fare, la sua copia resta aperta e viene spostata al giorno in cui ricompare. Quando è in attesa di altre persone, alla copia viene assegnata la categoria **In attesa** e viene spostata al momento in cui è previsto il controllo. La scadenza originale resta sull’attività da fare in The Machine. Le tue note restano come le hai scritte.

Un’attività da fare che risulta completata viene contrassegnata come completata in Microsoft To Do e si riapre se ricompare. Se qui modifichi il titolo, la modifica viene riportata anche nella copia, a meno che nel frattempo tu non abbia modificato il titolo in Microsoft To Do: in quel caso, prevale la tua modifica.

Se uno di questi elenchi è condiviso, le copie non vengono aggiunte. Se sposti una copia in un altro tuo elenco non condiviso, il collegamento resta attivo. Se sposti un’attività in un elenco condiviso o condividi il suo elenco, la tua Machine smette di modificarla.

- Se qui contrassegni un’attività come Fatto o Non serve, l’attività viene completata in Microsoft To Do, anche se l’hai aggiunta tu e la chiudi personalmente. **Annulla** la riapre. Le attività che hai aggiunto tu non vengono mai eliminate da Microsoft To Do. Microsoft To Do non può spostare un’attività tra elenchi, quindi se cambia area la copia viene ricreata nell’altro elenco e quella precedente viene rimossa. Una copia a cui hai aggiunto note, un promemoria o un file resta dov’è.
- Se elimini una copia in Microsoft To Do, la relativa attività da fare viene chiusa qui con Non serve. Puoi usare **Annulla** per ripristinarla.
- Se completi un’attività in Microsoft To Do, la relativa attività da fare viene chiusa qui, come succede con quelle che hai aggiunto tu.

Se hai collegato più app per le attività, ad esempio Microsoft To Do e Todoist o due account Microsoft To Do, ognuna riceve tutte le attività da fare. Se ne completi una in un’app, l’attività da fare viene chiusa qui e anche le sue copie nelle altre app.

Per interrompere la sincronizzazione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continueranno a essere importate. Se la riattivi, da quel momento in poi verranno inviate a Microsoft To Do solo quelle che decidi tu.

## Collega Microsoft To Do

In **Connessioni**, premi **+ Aggiungi**, scegli Microsoft To Do, poi seleziona **Accedi con Microsoft** e autorizza l’accesso. Puoi usare un account personale, aziendale o scolastico. Non ti viene chiesto se usare Lavoro o Personale: sulla relativa scheda compare **Lavoro e personale**. Se usi una Machine ospitata, puoi trovarlo anche in **Altre fonti** nella pagina di configurazione. Se gestisci The Machine per conto tuo, prima associala al tuo account.

## Rimuovi Microsoft To Do

In **Connessioni**, apri Microsoft To Do, poi **Dettagli** e **Disconnetti**. Se usi una Machine ospitata, seleziona **Rimuovi** nella pagina di configurazione. Le attività da fare già importate restano qui e i tuoi elenchi Microsoft To Do non cambiano.
