---
title: Todoist
area: connections
summary: Le attività di Todoist che contano adesso diventano attività, e le attività che aggiungi in The Machine compaiono anche in Todoist. Se completi un’attività da una parte, risulta completata anche dall’altra.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 145c570782bd4727
---
## Cosa legge

Le tue attività in Todoist. Un’attività diventa un’attività da seguire quando conta adesso:

- Scade oggi o è scaduta nelle ultime due settimane.
- È stata aggiunta nell’ultima settimana.

Il resto dell’elenco resta sullo sfondo: aiuta a rispondere alle domande e a completare il tuo [Graph](graph.md), senza diventare un’attività da seguire. Un’attività diventa un’attività da seguire quando arriva la scadenza.

Il titolo resta quello che hai scelto, così come la scadenza. La Machine completa il resto, come per ogni attività che aggiungi.

I progetti condivisi restano esclusi, così come le attività aggiunte da altre persone o assegnate a te.

Todoist include sia il Lavoro sia la sfera Personale, quindi ogni attività viene assegnata al Lavoro o alla sfera Personale in base al suo contenuto, come un’attività che aggiungi. Le attività che metti in **Lavoro - The Machine** o **Personale - The Machine** vengono assegnate a quella sfera. Se le sposti nell’altro progetto, si sposta anche l’attività corrispondente. Todoist non viene mai condiviso con una Fleet di lavoro.

## Completata da una parte, completata anche dall’altra

- Completata in Todoist: l’attività corrispondente si chiude da sola. **Annulla** la riapre. Se completi lì un’attività ricorrente, l’attività corrispondente si chiude solo per quella volta. Se la sposti a un altro giorno, si sposta anche l’attività corrispondente.
- Riaperta in Todoist: si riapre anche l’attività corrispondente.
- Se cambi titolo o scadenza in Todoist, la modifica viene applicata anche all’attività corrispondente.
- Se la sposti a un giorno successivo in Todoist, l’attività corrispondente viene posticipata fino a quel giorno. Se la sposti a oggi o a un giorno precedente, l’attività posticipata torna. Un’attività con un «Invia più tardi» mantiene l’orario.
- Eliminata in Todoist: l’attività corrispondente resta qui, ma non è più collegata all’attività di Todoist.

## Le tue attività in Todoist

Anche le attività aperte compaiono in Todoist, comprese quelle posticipate e in attesa, con il titolo e la scadenza: quelle personali in un progetto chiamato **Personale - The Machine**, quelle di lavoro in **Lavoro - The Machine**. Puoi rinominare questi progetti. Le attività di cui non è ancora chiara la sfera vengono assegnate al Lavoro e spostate quando si sa a quale sfera appartengono.

Con il piano gratuito di Todoist, se non c’è spazio per un altro progetto, le attività finiscono nella Posta in arrivo. Succede anche se condividi quel progetto. Ognuna ha un link **Apri in The Machine** nella descrizione. Le copie create senza quel link ricevono invece l’etichetta **machine**.

Quando posticipi un’attività, la sua copia resta aperta e viene spostata al giorno in cui tornerà. Se è in attesa di altre persone, la copia viene spostata al momento in cui è il caso di ricontattarle. La scadenza dell’attività resta la data limite dell’attività in Todoist (con Todoist Pro e Business, a meno che non abbia una tua scadenza) oppure compare come riga «Scadenza» nella descrizione. In **Per te** tornano solo le attività aggiunte dalla tua Machine.

In ogni progetto, la tua Machine aggiunge tre sezioni, nello stesso ordine delle attività in The Machine: **Serve il tuo intervento** in cima, poi **In attesa** e infine **Più tardi** (posticipate), ciascuna con la data in cui torna. Vengono create una sola volta e non vengono mai eliminate; le tue sezioni restano come sono. Se trascini una copia altrove, resta lì finché l’attività corrispondente non passa a un’altra sezione.

Un’attività che risulta completata viene spuntata in Todoist e si riapre se torna. Se cambi il titolo qui, cambia anche quello della copia, a meno che tu non abbia modificato il titolo in Todoist nel frattempo: in quel caso, prevale il tuo titolo.

I messaggi dell’attività restano qui. Un progetto chiamato **The Machine** già esistente diventa **Lavoro - The Machine**, insieme alle sue attività.

- Se sposti una copia a un giorno successivo in Todoist, l’attività corrispondente viene posticipata fino a quel giorno e la sua scadenza resta invariata.
- Se completi un’attività o scegli **Non serve** qui, viene completata anche in Todoist, anche se è una delle tue attività. **Annulla** la riapre anche lì. In Todoist non viene eliminato nulla.
- Se elimini la copia in Todoist, l’attività corrispondente si chiude come Non serve, con **Annulla**.
- Se sposti un’attività in un progetto condiviso o la assegni a un’altra persona, la tua Machine smette di modificarla.
- Se completi un’attività in Todoist, si chiude anche qui, come per le tue attività.

Se hai collegato più app per le attività (Todoist e Microsoft To Do, oppure due account Todoist), ognuna riceve tutte le attività da seguire. Completandone una in un’app, l’attività si chiude qui e anche le copie nelle altre app.

Per interrompere questa sincronizzazione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continueranno ad arrivare. Se riattivi l’opzione, da quel momento in poi verrà inviata a Todoist solo ciò che decidi tu.

## Collega Todoist

1. Nella dashboard: **Connessioni**, **+ Aggiungi**, Todoist. Oppure, nella pagina di configurazione di una Machine ospitata, all’indirizzo app.themachine.computer/setup: **Altre fonti**, Todoist. Sul tuo computer, prima devi associarla al tuo account.
2. Premi **Accedi con Todoist** e autorizza l’accesso.
3. Tornata in The Machine, la connessione verifica subito l’accesso e mostra il tuo account Todoist.

Non ti chiede se si tratta di Lavoro o sfera Personale: la scheda mostra **Lavoro e personale**.

## Incolla un token API

In **Oppure incolla un token API**, premi **Recupera il tuo token**. Todoist apre **Impostazioni**, **Integrazioni**, **Sviluppatore**: copia il token API, incollalo e premi **Collega**. Sul tuo computer, anche `assistant connect todoist` te lo chiede.

## Rimuovi la connessione

- Nella dashboard: **Connessioni**, apri Todoist, **Dettagli**, poi **Disconnetti**. Quello che è già stato importato resta qui e in Todoist non cambia nulla. La tua Machine dimentica l’accesso.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Todoist nella pagina di configurazione.

## Revoca l’accesso in Todoist

In Todoist: **Impostazioni**, **Integrazioni**, **Connesso**, poi rimuovi The Machine. Se hai incollato un token, reimpostalo in **Sviluppatore**.
