---
title: Todoist
area: connections
summary: Le attività di Todoist che ti servono ora diventano attività da seguire e le attività da seguire compaiono anche in Todoist. Se ne completi una da una parte, risulta completata anche dall’altra.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: c76253a3d285f53b
---
## Cosa legge

Le tue attività personali in Todoist. Un’attività viene aggiunta alle attività da seguire quando è il momento:

- Scade oggi o è scaduta nelle ultime due settimane.
- È stata aggiunta nell’ultima settimana.

Il resto dell’elenco rimane sullo sfondo: aiuta a rispondere alle domande e a completare il tuo [Graph](graph.md), senza diventare un’attività da seguire. Un’attività viene aggiunta alle attività da seguire quando arriva la scadenza.

Il titolo e la scadenza restano quelli che hai scelto. La tua Machine completa il resto, come per ogni altra attività da seguire che aggiungi.

I progetti condivisi restano esclusi, così come le attività aggiunte da altre persone o assegnate a te.

Todoist include sia Lavoro sia Personale, quindi ogni attività viene assegnata a Lavoro o Personale in base al suo contenuto, proprio come un’attività da seguire che aggiungi. Un’attività che inserisci in **Lavoro - The Machine** o **Personale - The Machine** va nell’area corrispondente. Spostala nell’altra area e si sposterà anche l’attività da seguire. Todoist non viene mai condiviso con una Fleet di lavoro.

## Completate da una parte o dall’altra

- Completata in Todoist: l’attività da seguire si chiude automaticamente. **Annulla** la riapre. Se completi lì un’attività ricorrente, l’attività da seguire si chiude per quella volta; se la sposti a un altro giorno, si sposta anche l’attività da seguire.
- Riaperta in Todoist: si riapre anche l’attività da seguire.
- Nuovo titolo o nuova scadenza in Todoist: vengono aggiornati anche nell’attività da seguire.
- Spostata a un giorno successivo in Todoist: l’attività da seguire viene posticipata fino a quel giorno. Se la sposti a oggi o a un giorno precedente, l’attività posticipata torna. Un’attività da seguire con Invia più tardi mantiene il suo orario.
- Eliminata in Todoist: l’attività da seguire rimane qui, ma non è più collegata all’attività.

## Le tue attività da seguire in Todoist

Anche le attività da seguire aperte compaiono in Todoist, incluse quelle posticipate e quelle in attesa, con il titolo e la scadenza: quelle Personali in un progetto chiamato **Personale - The Machine**, quelle di Lavoro in **Lavoro - The Machine**. Puoi rinominare questi progetti. Un’attività da seguire di cui non è ancora chiara l’area viene assegnata a Lavoro e si sposta quando l’area è definita.

Con il piano gratuito di Todoist, se non c’è spazio per un altro progetto, le attività finiscono nella Posta in arrivo. Succede lo stesso se condividi quel progetto. Ognuna include nella descrizione un link **Apri in The Machine**. Una copia creata senza quel link riceve invece l’etichetta **machine**.

Quando posticipi un’attività da seguire, la sua copia resta aperta e si sposta al giorno in cui tornerà. Quando è in attesa di altre persone, la copia si sposta al momento in cui dovrai ricontattarle. La scadenza originale resta in The Machine e nel campo della scadenza di Todoist con i piani Pro e Business, a meno che tu non abbia già impostato una scadenza lì.

In ogni progetto, la tua Machine aggiunge tre sezioni, nello stesso ordine delle attività da seguire in The Machine: **Serve il tuo intervento** in alto, poi **In attesa** e infine **Più tardi** (posticipate), ognuna con la data in cui l’attività torna. Le sezioni vengono create una sola volta e non vengono mai eliminate; le tue sezioni restano invariate. Se trascini una copia altrove, resta lì finché la sua attività da seguire non passa a un’altra sezione.

Un’attività da seguire che risulta completata viene contrassegnata come completata in Todoist e si riapre se torna. Se cambi il titolo qui, cambia anche quello della copia, a meno che tu non abbia modificato il titolo in Todoist nel frattempo: in quel caso, prevale la modifica fatta lì.

I messaggi dell’attività da seguire restano qui. Un progetto chiamato **The Machine** creato in precedenza diventa **Lavoro - The Machine**, con le sue attività.

- Se sposti una copia a un giorno successivo in Todoist, l’attività da seguire viene posticipata fino a quel giorno e mantiene la sua scadenza.
- Se la completi o indichi che **Non serve** qui, anche la sua attività viene completata in Todoist, anche se è una delle tue attività personali. **Annulla** la riapre lì. In Todoist non viene eliminato nulla.
- Se elimini la copia in Todoist, l’attività da seguire si chiude come Non serve, con l’opzione **Annulla**.
- Se sposti un’attività in un progetto condiviso o la assegni a qualcun altro, la tua Machine smette di modificarla.
- Se la completi in Todoist, l’attività da seguire si chiude anche qui, proprio come per le tue attività personali.

Quando colleghi più app per le attività (Todoist e Microsoft To Do, oppure due account Todoist), ognuna riceve tutte le attività da seguire. Completandone una in un’app, l’attività da seguire si chiude qui e anche le sue copie nelle altre app.

Per interrompere questa sincronizzazione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continueranno ad arrivare. Se lo riattivi, solo le attività che deciderai da quel momento in poi verranno inviate a Todoist.

## Collega Todoist

1. Nella dashboard: **Connessioni**, **+ Aggiungi**, Todoist. Oppure, nella pagina di configurazione di una Machine ospitata all’indirizzo app.themachine.computer/setup: **Altre fonti**, Todoist. Se usi il tuo computer, prima abbinalo al tuo account.
2. Premi **Accedi con Todoist** e autorizza l’accesso.
3. Tornando a The Machine, l’accesso viene verificato subito e viene mostrato il tuo account Todoist.

Non ti chiede se scegliere Lavoro o Personale: sulla scheda compare **Lavoro e personale**.

## Incolla un token API

In **Oppure incolla un token API**, premi **Recupera il tuo token**. Todoist apre **Impostazioni**, **Integrazioni**, **Sviluppatore**: copia il token API, incollalo e premi **Collega**. Se usi il tuo computer, anche `assistant connect todoist` te lo chiede.

## Rimuovi Todoist

- Nella dashboard: **Connessioni**, apri Todoist, **Dettagli**, poi **Disconnetti**. Le informazioni già importate restano e in Todoist non cambia nulla. La tua Machine dimentica l’accesso.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto a Todoist nella pagina di configurazione.

## Revoca l’accesso in Todoist

In Todoist: **Impostazioni**, **Integrazioni**, **Connesso**, poi rimuovi The Machine. Se hai incollato un token, reimpostalo in **Sviluppatore**.
