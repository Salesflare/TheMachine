---
title: Microsoft To Do
area: connections
summary: Importa in The Machine le attività aperte di Microsoft To Do e visualizza anche lì le tue attività. Se ne completi una da una delle due parti, risulta completata in entrambe.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 1ad6df7af223a3bb
---
## Sposta le tue attività

Collega Microsoft To Do per importare le attività aperte dalle tue liste. Non devi prima esportarle. Verranno importati anche i titoli e le scadenze. Le liste condivise non vengono importate. Ogni attività viene assegnata a Lavoro o Personale in base al suo contenuto, come le attività che aggiungi tu. Se la sposti in **Lavoro - The Machine** o **Personale - The Machine**, verrà assegnata alla stessa area. Le attività completate di recente vengono conservate come riferimento, ma non diventano attività qui.

Se sposti un'attività da una di queste due liste all'altra, si sposta anche la relativa attività qui. Microsoft To Do non viene mai condiviso con una Fleet di lavoro.

Le liste molto lunghe potrebbero richiedere più passaggi. Quando l'importazione è completata, **Movimenti** mostra quante attività sono state importate. In seguito, vengono importate le nuove attività e quelle con scadenza oggi o scadute di recente, quando diventano rilevanti. Le email contrassegnate rimandano a Outlook. Se nella casella di posta Outlook collegata c'è già un'attività aperta per la stessa conversazione, l'attività viene aggiunta a quella esistente.

## Cosa resta sincronizzato

- Se completi un'attività in Microsoft To Do, qui viene chiusa. **Annulla** la riapre.
- Se riapri un'attività in Microsoft To Do, potrebbe riaprirsi anche qui. Le modifiche al titolo o alla scadenza di un'attività aperta vengono riportate anche qui.
- Se sposti un'attività a un giorno successivo, la relativa attività viene posticipata fino a quel giorno. Se la sposti a oggi o a un giorno precedente, l'attività posticipata viene riaperta. Un'attività con un invio programmato conserva l'orario.
- Se elimini una tua attività in Microsoft To Do, il collegamento viene interrotto e l'attività resta qui.

## Le tue attività in Microsoft To Do

Anche le tue attività aperte vengono visualizzate in Microsoft To Do, comprese quelle posticipate e in attesa, con la relativa scadenza e un link all'attività: quelle personali nella lista **Personale - The Machine** e quelle di lavoro in **Lavoro - The Machine**. Puoi rinominare queste liste. Se l'area di un'attività non è ancora certa, viene assegnata a Lavoro e spostata quando l'area è nota.

I messaggi dell'attività restano qui. Una lista che prima si chiamava **The Machine** diventa **Lavoro - The Machine**, insieme alle sue attività.

Microsoft To Do non può recepire le priorità impostate nelle altre app, quindi le copie su cui devi intervenire vengono contrassegnate come importanti, mentre quelle in attesa o posticipate no. Ordina una lista per importanza per visualizzarle in cima. Se modifichi questa impostazione manualmente, resta così finché l'attività non viene spostata.

Quando posticipi un'attività, la relativa copia resta aperta e viene spostata al giorno in cui tornerà. Se è in attesa di altre persone, la copia riceve la categoria **In attesa** e viene spostata al momento in cui è previsto un controllo. La scadenza originale resta sull'attività in The Machine. Le tue note personali restano come le hai scritte.

Una copia sospesa in attesa di una notifica programmata resta aperta e assume quella data finché l'attività non viene chiusa o la sospensione non termina. Altrimenti, un'attività che risulta completata viene contrassegnata come tale in Microsoft To Do e riaperta se ricompare. Se modifichi qui il titolo, la modifica viene riportata anche sulla copia, a meno che tu non abbia modificato il titolo in Microsoft To Do nel frattempo: in quel caso, prevale la tua modifica.

Se una di queste liste è condivisa, le copie non vengono aggiunte. Se sposti una copia in un'altra delle tue liste non condivise, il collegamento resta attivo. Se sposti un'attività in una lista condivisa o condividi la sua lista, la tua Machine non potrà più modificarla.

- Se qui contrassegni un'attività come Fatto o Non serve, l'attività viene completata in Microsoft To Do. Questo vale anche per le tue attività, quando le chiudi tu. **Annulla** la riapre lì. Le tue attività non vengono mai eliminate da Microsoft To Do. Microsoft To Do non può spostare un'attività da una lista all'altra, quindi una copia che cambia area viene ricreata nell'altra lista e quella vecchia viene rimossa. Una copia a cui hai aggiunto note, un promemoria o un file resta dov'è.
- Se elimini una copia in Microsoft To Do, la relativa attività qui viene chiusa come Non serve. Puoi usare **Annulla** per riaprirla.
- Se completi un'attività in Microsoft To Do, la relativa attività qui viene chiusa, come succede con le tue attività.

Se colleghi più app per le attività, per esempio Microsoft To Do e Todoist o due account Microsoft To Do, ognuna riceve tutte le attività. Se ne completi una in un'app, l'attività qui viene chiusa, insieme alle sue copie nelle altre app.

Per interrompere questa sincronizzazione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continueranno a essere importate. Quando riattivi l'opzione, solo le attività che deciderai di inviare da quel momento in poi verranno trasferite a Microsoft To Do.

## Collegalo

In **Connessioni**, premi **+ Aggiungi**, scegli Microsoft To Do, poi **Accedi con Microsoft** e consenti l'accesso. Puoi usare un account personale, aziendale o scolastico. Non ti chiede di scegliere tra Lavoro e Personale: sulla scheda compare **Lavoro e personale**. Se usi una Machine ospitata, puoi trovarlo anche in **Altre fonti** nella pagina di configurazione. Se gestisci The Machine in autonomia, prima collegala al tuo account.

## Rimuovilo

In **Connessioni**, apri Microsoft To Do, poi **Dettagli** e **Disconnetti**. Se usi una Machine ospitata, seleziona **Rimuovi** nella pagina di configurazione. Le attività già importate restano qui e le tue liste di Microsoft To Do non cambiano.
