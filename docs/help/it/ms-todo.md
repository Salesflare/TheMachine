---
title: Microsoft To Do
area: connections
summary: Importa in The Machine le attività ancora aperte di Microsoft To Do e visualizza lì anche le tue attività. Se ne completi una da una parte, risulta completata anche dall’altra.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 150a0831ddb3d939
---
## Sposta le tue attività

Collega Microsoft To Do per importare le attività aperte dai tuoi elenchi personali. Non serve esportarle prima. Vengono importati anche i titoli e le scadenze. Gli elenchi condivisi sono esclusi. Ogni attività viene assegnata a Lavoro o Personale in base all’argomento, come quelle che aggiungi tu. Le attività che sposti in **Lavoro - The Machine** o **Personale - The Machine** vengono assegnate alla rispettiva area. Le attività completate di recente restano come contesto e non vengono importate come attività.

Se sposti un’attività da un elenco all’altro, si sposta anche la relativa attività qui. Microsoft To Do non viene mai condiviso con una Fleet di lavoro.

L’importazione degli elenchi più grandi può richiedere più passaggi. Al termine dell’importazione, **Movimenti** mostra quante attività sono state importate. In seguito, vengono importate le nuove attività e quelle in scadenza oggi o scadute di recente, quando serve. Un’email contrassegnata rimanda a Outlook. Se la stessa conversazione ha già un’attività aperta proveniente dalla casella Outlook collegata, la nuova attività viene aggiunta a quella esistente.

## Cosa resta sincronizzato

- Completare un’attività in Microsoft To Do la chiude anche qui. **Annulla** la ripristina.
- Se riapri un’attività in Microsoft To Do, è possibile che si riapra anche qui. Anche le modifiche al titolo o alla scadenza di un’attività aperta vengono riportate qui.
- Se elimini una delle tue attività in Microsoft To Do, il collegamento viene interrotto e l’attività resta qui.

## Le tue attività in Microsoft To Do

Le tue attività in **Per te** vengono visualizzate anche in Microsoft To Do, con la relativa scadenza e un link all’attività: quelle personali nell’elenco **Personale - The Machine**, quelle di lavoro in **Lavoro - The Machine**. Puoi rinominare questi elenchi. Se non è ancora chiaro a quale area appartiene un’attività, viene assegnata a Lavoro e spostata quando l’area è nota.

I messaggi dell’attività restano qui. Un elenco chiamato **The Machine** creato in precedenza diventa **Lavoro - The Machine**, con le relative attività.

Quando un’attività esce da **Per te** perché è in attesa di altri o perché la posticipi, la sua copia viene completata in Microsoft To Do e si riapre quando l’attività torna in **Per te**. Se uno di questi elenchi è condiviso, le copie non vengono aggiunte. Se sposti una copia in un altro tuo elenco non condiviso, il collegamento resta attivo. Se sposti un’attività in un elenco condiviso o condividi il suo elenco, la tua Machine smette di modificarla.

- Se qui contrassegni un’attività come Fatto o Non serve, l’attività viene completata in Microsoft To Do. Questo vale anche per le attività che chiudi tu. Con **Annulla** la riapri anche lì. Le tue attività non vengono mai eliminate da Microsoft To Do. Microsoft To Do non può spostare un’attività da un elenco all’altro, quindi quando cambia area viene creata una nuova copia nell’altro elenco e quella precedente viene rimossa. Se aggiungi note, un promemoria o un file a una copia, questa resta dov’è.
- Se elimini una copia in Microsoft To Do, qui la relativa attività viene chiusa come Non serve, con **Annulla**.
- Completare un’attività in Microsoft To Do la chiude anche qui, come succede con le tue attività.

Se colleghi più app per le attività, ad esempio Microsoft To Do e Todoist o due account Microsoft To Do, ognuna riceve tutte le attività. Completandone una in un’app, l’attività viene chiusa qui e anche le sue copie nelle altre app vengono chiuse.

Per interrompere questa sincronizzazione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continueranno a essere importate. Se riattivi l’opzione, solo le attività che deciderai di importare da quel momento in poi verranno aggiunte a Microsoft To Do.

## Collegalo

In **Connessioni**, premi **+ Aggiungi**, scegli Microsoft To Do, poi **Accedi con Microsoft** e consenti l’accesso. Puoi usare un account personale, di lavoro o scolastico. Non ti chiede di scegliere tra Lavoro e Personale: sulla scheda compare **Lavoro e personale**. Se usi una Machine ospitata, puoi trovarlo anche in **Altre fonti** nella pagina di configurazione. Se gestisci autonomamente The Machine, collegala prima al tuo account.

## Rimuovilo

In **Connessioni**, apri Microsoft To Do, poi **Dettagli** e **Disconnetti**. Se usi una Machine ospitata, seleziona **Rimuovi** nella pagina di configurazione. Le attività già importate restano qui e i tuoi elenchi Microsoft To Do non cambiano.
