---
title: Todoist
area: connections
summary: Le attività di Todoist che contano adesso diventano attività in The Machine, e le tue attività in The Machine compaiono anche in Todoist. Se ne completi una da una parte, risulta completata anche dall’altra.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: c78d25f8ee88375d
---
## Cosa legge

Le attività che hai creato in Todoist. Un’attività diventa un’attività in The Machine quando è il momento di occuparsene:

- Scade oggi o è scaduta nelle ultime due settimane.
- È stata aggiunta nell’ultima settimana.

Il resto dell’elenco rimane in secondo piano: aiuta a rispondere alle domande e a completare il tuo [Graph](graph.md), ma non diventa un’attività in The Machine. Un’attività di Todoist diventa un’attività in The Machine quando arriva la scadenza.

Il titolo e la scadenza restano quelli che hai impostato. La tua Machine completa il resto, come per ogni attività che aggiungi.

I progetti condivisi restano esclusi, così come le attività aggiunte da altre persone o assegnate a te.

Todoist include sia il lavoro sia le attività personali, quindi ogni attività viene assegnata a Lavoro o Personale in base al contenuto, come quelle che aggiungi tu. Le attività che inserisci in **Lavoro - The Machine** o **Personale - The Machine** vengono assegnate alla categoria corrispondente. Se le sposti nell’altra categoria, si sposta anche la relativa attività in The Machine. Todoist non viene mai condiviso con una Fleet di lavoro.

## Completate da una parte o dall’altra

- Completata in Todoist: la relativa attività in The Machine viene chiusa automaticamente. **Annulla** la riapre. Se completi lì un’attività ricorrente, la relativa attività in The Machine viene chiusa solo per quella ricorrenza; se la sposti a un altro giorno, si sposta anche l’attività in The Machine.
- Riaperta in Todoist: si riapre anche la relativa attività in The Machine.
- Se cambi il titolo o la scadenza in Todoist, le modifiche vengono applicate anche all’attività in The Machine.
- Se la sposti a un giorno successivo in Todoist, la relativa attività viene posticipata fino a quel giorno. Se la sposti a oggi o a un giorno precedente, l’attività posticipata torna attiva. Un’attività con **Invia più tardi** mantiene l’orario impostato.
- Eliminata in Todoist: l’attività in The Machine rimane, ma non è più collegata a quella di Todoist.

## Le tue attività in Todoist

Anche le attività aperte in The Machine compaiono in Todoist, comprese quelle posticipate e in attesa, con il titolo e la scadenza: quelle personali nel progetto **Personale - The Machine**, quelle di lavoro in **Lavoro - The Machine**. Puoi rinominare questi progetti. Un’attività di cui non è ancora chiara la categoria viene assegnata a Lavoro e spostata quando la categoria è nota.

Con il piano gratuito di Todoist, se non c’è spazio per un altro progetto, le attività vengono aggiunte alla Posta in arrivo. Succede lo stesso se condividi il progetto. Ognuna include nella descrizione un link **Apri in The Machine**. Una copia senza quel link viene invece contrassegnata con l’etichetta **machine**.

Quando posticipi un’attività, la sua copia resta aperta e viene spostata al giorno in cui torna attiva. Se è in attesa di altre persone, la copia viene spostata al momento in cui è previsto un nuovo controllo. La scadenza originale resta in The Machine e, con i piani Pro e Business, nel campo della scadenza di Todoist, a meno che tu non abbia già impostato una scadenza lì.

Se sposti tu una copia a un giorno successivo, l’attività e le altre sue copie seguono lo spostamento. Una data impostata da The Machine non viene mai considerata un nuovo posticipo.

In ogni progetto, la tua Machine aggiunge tre sezioni, nello stesso ordine delle attività in The Machine: **Serve il tuo intervento** in alto, poi **In attesa** e infine **Più tardi** (posticipate), ognuna con la data in cui torna attiva. Le sezioni vengono create una sola volta e non vengono mai eliminate. Le sezioni che hai creato tu restano invariate. Se trascini una copia in un’altra sezione, vi rimane finché la relativa attività non passa a un’altra sezione.

Una copia messa da parte per una notifica programmata resta aperta e mantiene quella data finché l’attività non viene chiusa o termina la sospensione. Altrimenti, un’attività che risulta completata viene contrassegnata come completata in Todoist e si riapre se torna attiva. Se cambi il titolo qui, cambia anche nella copia, a meno che tu non abbia modificato il titolo in Todoist nel frattempo: in quel caso, prevale la modifica fatta lì.

I messaggi dell’attività restano in The Machine. Un progetto chiamato **The Machine**, creato in precedenza, diventa **Lavoro - The Machine**, insieme alle sue attività.

- Se sposti una copia a un giorno successivo in Todoist, l’attività viene posticipata fino a quel giorno e la scadenza non cambia.
- Se la completi o la contrassegni come **Non serve** qui, anche l’attività in Todoist risulta completata, comprese quelle che hai creato tu. **Annulla** la riapre anche lì. Le attività non vengono eliminate da Todoist.
- Se elimini la copia in Todoist, l’attività viene chiusa come **Non serve**, con l’opzione **Annulla**.
- Se sposti un’attività in un progetto condiviso o la assegni a un’altra persona, la tua Machine smette di modificarla.
- Completata in Todoist: anche la relativa attività qui viene chiusa, come succede per le attività che hai creato tu.

Se hai collegato più app per le attività, ad esempio Todoist e Microsoft To Do oppure due account Todoist, ognuna riceve tutte le attività. Se ne completi una in un’app, l’attività viene chiusa qui e anche le sue copie nelle altre app.

Per interrompere la sincronizzazione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continueranno ad arrivare. Se riattivi l’opzione, da quel momento verranno inviate a Todoist solo le attività che scegli.

## Collegalo

1. Nella dashboard: **Connessioni**, **+ Aggiungi**, Todoist. Oppure, nella pagina di configurazione di una Machine ospitata, vai su app.themachine.computer/setup e seleziona **Altre fonti**, Todoist. Sul tuo computer, prima devi associarla al tuo account.
2. Premi **Accedi con Todoist** e autorizza l’accesso.
3. Tornando a The Machine, l’accesso viene verificato subito e viene mostrato il tuo account Todoist.

Non ti chiede se usare Lavoro o Personale: sulla scheda compare **Lavoro e personale**.

## Incolla un token API

In **Oppure incolla un token API**, premi **Recupera il tuo token**. In Todoist vai su **Impostazioni**, **Integrazioni**, **Sviluppatore**. Copia il token API, incollalo e premi **Collega**. Sul tuo computer, anche `assistant connect todoist` te lo chiede.

## Rimuovilo

- Nella dashboard: **Connessioni**, apri Todoist, seleziona **Dettagli**, poi **Disconnetti**. Le attività già importate restano e in Todoist non cambia nulla. La tua Machine dimentica l’accesso.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto a Todoist nella pagina di configurazione.

## Revoca l’accesso in Todoist

In Todoist: **Impostazioni**, **Integrazioni**, **Connesso**, poi rimuovi The Machine. Se hai incollato un token, reimpostalo in **Sviluppatore**.
