---
title: Microsoft To Do
area: connections
summary: Importa in The Machine le attività aperte di Microsoft To Do e visualizza lì anche le tue attività. Se ne completi una in uno dei due, risulta completata in entrambi.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 7a80dc33cae356d7
---
## Sposta le tue attività

Collega Microsoft To Do per importare le attività aperte dai tuoi elenchi. Non serve esportarle prima. Verranno importati anche i titoli e le date di scadenza. Gli elenchi condivisi non vengono importati. Ogni attività viene assegnata a Lavoro o Personale in base all’argomento, proprio come le attività che aggiungi. Le attività che sposti in **Lavoro - The Machine** o **Personale - The Machine** vengono assegnate a quell’area. Le attività completate di recente vengono conservate come contesto, ma non diventano attività qui.

Se sposti un’attività da uno di questi elenchi all’altro, si sposta anche l’attività corrispondente qui. Microsoft To Do non viene mai condiviso con una Fleet di lavoro.

Gli elenchi più grandi potrebbero richiedere più passaggi. Quando l’importazione è terminata, **Movimenti** mostra quante attività sono state importate. In seguito vengono importate le nuove attività e quelle in scadenza oggi o scadute di recente, man mano che diventano rilevanti. Un’email contrassegnata contiene un link a Outlook. Se nella casella Outlook collegata c’è già un’attività aperta relativa alla stessa conversazione, l’attività importata viene aggiunta a quella esistente.

## Cosa resta sincronizzato

- Completare un’attività in Microsoft To Do la chiude qui. **Annulla** la ripristina.
- Riaprire un’attività in Microsoft To Do può riaprire anche l’attività qui. Anche le modifiche al titolo o alla data di scadenza di un’attività aperta vengono riportate qui.
- Se sposti un’attività a un giorno successivo, la sua attività qui viene posticipata fino a quel giorno. Spostandola a oggi o a un giorno precedente, un’attività posticipata torna attiva. Un’attività con un’opzione Invia più tardi mantiene lo stesso orario.
- Se elimini una delle tue attività in Microsoft To Do, il collegamento viene interrotto e l’attività resta qui.

## Le tue attività in Microsoft To Do

Anche le tue attività aperte compaiono in Microsoft To Do, incluse quelle posticipate e in attesa, con la data di scadenza e un link all’attività qui: quelle Personali in un elenco chiamato **Personale - The Machine**, quelle di Lavoro in **Lavoro - The Machine**. Puoi rinominare questi elenchi. Un’attività di cui non è ancora chiara l’area viene assegnata a Lavoro e si sposta quando l’area è definita.

I messaggi dell’attività restano qui. Un elenco chiamato **The Machine** già esistente diventa **Lavoro - The Machine**, con le relative attività.

Microsoft To Do non può ricevere dalle altre app l’ordine delle attività, quindi le copie che richiedono il tuo intervento vengono contrassegnate come importanti, mentre quelle in attesa e posticipate no. Ordina un elenco per importanza per visualizzarle in cima. Se cambi l’importanza manualmente, la modifica resta finché l’attività non si sposta.

Quando posticipi un’attività, la sua copia resta aperta e viene spostata al giorno in cui tornerà attiva. Quando l’attività è in attesa di altre persone, la copia riceve la categoria **In attesa** e viene spostata al momento in cui è ora di ricontattarle. La data di scadenza dell’attività resta nelle note come riga «Scadenza», a meno che le note non abbiano formattazione: in quel caso non vengono mai modificate. In **Per te** compare solo ciò che ha aggiunto la tua Machine.

Un’attività che sembra completata viene contrassegnata come tale in Microsoft To Do e si riapre se torna attiva. Se cambi il titolo qui, la modifica viene riportata anche sulla copia, a meno che nel frattempo tu non abbia cambiato il titolo in Microsoft To Do: in quel caso prevale la tua modifica.

Se uno di questi elenchi è condiviso, non vi vengono aggiunte copie. Se sposti una copia in un altro tuo elenco non condiviso, il collegamento resta attivo. Se sposti un’attività in un elenco condiviso o condividi l’elenco in cui si trova, la tua Machine smette di modificarla.

- Completare qui un’attività con Fatto o Non serve la completa anche in Microsoft To Do, comprese le attività che hai creato tu e che chiudi manualmente. **Annulla** la riapre in Microsoft To Do. Le attività che hai creato tu non vengono mai eliminate da Microsoft To Do. Microsoft To Do non può spostare un’attività da un elenco all’altro, quindi quando una copia cambia area ne viene creata una nell’altro elenco e la vecchia viene rimossa. Se hai aggiunto note, un promemoria o un file a una copia, questa resta dov’è.
- Se elimini una copia in Microsoft To Do, qui la relativa attività viene chiusa come Non serve, con **Annulla**.
- Completare un’attività in Microsoft To Do la chiude qui, come avviene per le attività che hai creato tu.

Se colleghi più app per le attività, come Microsoft To Do e Todoist o due account Microsoft To Do, ognuna riceve tutte le attività. Completandone una in un’app, l’attività viene chiusa qui e anche nelle altre app.

Per interrompere questa sincronizzazione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continueranno a essere importate. Se riattivi l’opzione, da quel momento in poi verranno inviate a Microsoft To Do solo le attività che scegli.

## Collega Microsoft To Do

In **Connessioni**, premi **+ Aggiungi**, scegli Microsoft To Do, poi **Accedi con Microsoft** e consenti l’accesso. Puoi usare un account personale, di lavoro o scolastico. Non ti chiede di scegliere tra Lavoro e Personale: nella scheda trovi **Lavoro e personale**. Su una Machine ospitata, puoi trovarlo anche in **Altre origini** nella pagina di configurazione. Se gestisci The Machine in autonomia, prima collegala al tuo account.

## Rimuovi Microsoft To Do

In **Connessioni**, apri Microsoft To Do, poi **Dettagli** e **Disconnetti**. Su una Machine ospitata, usa **Rimuovi** nella pagina di configurazione. Le attività già importate restano qui e i tuoi elenchi Microsoft To Do non cambiano.
