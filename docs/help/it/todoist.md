---
title: Todoist
area: connections
summary: Le attività di Todoist che contano adesso diventano attività da seguire, e le tue attività da seguire compaiono in Todoist. Se completi un’attività da una parte, risulta completata anche dall’altra.
covers: connector:todoist
code: connectors/todoist.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 6052214cadf8b332
---
## Cosa legge

Le attività che hai creato tu in Todoist. Un’attività entra tra quelle da seguire quando conta adesso:

- Scade oggi o è scaduta nelle ultime due settimane.
- È stata aggiunta nell’ultima settimana.

Il resto dell’elenco rimane in secondo piano: aiuta a rispondere alle domande e a completare il tuo [Graph](graph.md), ma non diventa un’attività da seguire. Un’attività diventa un’attività da seguire quando arriva la scadenza.

Il titolo e la scadenza restano quelli che hai impostato. La tua Machine completa il resto, come per qualsiasi attività che aggiungi.

I progetti condivisi restano esclusi, così come le attività aggiunte da altre persone o assegnate a te.

Todoist contiene sia attività di lavoro sia personali, quindi ogni attività viene assegnata a Lavoro o Personale in base all’argomento, proprio come quelle che aggiungi. Un’attività che metti in **Work - The Machine** o **Personal - The Machine** finisce nella categoria corrispondente. Spostala nell’altra e si sposterà anche l’attività da seguire. Todoist non viene mai condiviso con una Fleet di lavoro.

## Completate da entrambe le parti

- Completata in Todoist: l’attività da seguire si chiude da sola. **Annulla** la riapre. Se completi lì un’attività ricorrente, l’attività da seguire si chiude solo per quella volta; se la sposti a un altro giorno, si sposta anche l’attività da seguire.
- Riaperta in Todoist: si riapre anche l’attività da seguire.
- Nuovo titolo o nuova scadenza in Todoist: vengono aggiornati anche nell’attività da seguire.
- Spostata a un giorno successivo in Todoist: l’attività da seguire viene posticipata fino a quel giorno. Se la sposti a oggi o a un giorno precedente, l’attività posticipata ricompare. Un’attività da seguire con **Invia più tardi** mantiene il suo orario.
- Eliminata in Todoist: l’attività da seguire resta qui, ma non è più collegata all’attività di Todoist.

## Le tue attività da seguire in Todoist

Le attività da seguire aperte compaiono anche in Todoist, incluse quelle posticipate e in attesa, con titolo e scadenza: quelle personali in un progetto chiamato **Personal - The Machine**, quelle di lavoro in **Work - The Machine**. Puoi rinominare questi progetti. Un’attività da seguire di cui non è ancora chiara la categoria finisce in Lavoro e viene spostata quando la categoria è nota.

Con il piano gratuito di Todoist, se non c’è spazio per un altro progetto, le attività finiscono nella tua Posta in arrivo. Succede anche quando condividi il progetto. Ognuna ha un link **Open in The Machine** nella descrizione. Una copia creata senza quel link riceve invece l’etichetta **machine**.

Quando posticipi un’attività da seguire, la sua copia resta aperta e viene spostata al giorno in cui ricompare. Quando è in attesa di altre persone, la copia viene spostata al momento in cui è ora di ricontattarle. La scadenza originale resta in The Machine e nel campo della scadenza di Todoist con Pro e Business, a meno che tu non abbia già impostato una scadenza lì.

Se sposti tu una copia a un giorno successivo, l’attività da seguire e le sue altre copie si spostano di conseguenza. Una data impostata da The Machine non viene mai considerata un nuovo posticipo.

In ogni progetto la tua Machine aggiunge tre sezioni, nello stesso ordine delle attività da seguire in The Machine: **Needs you** (serve il tuo intervento) in cima, poi **Waiting** (in attesa), infine **Later** (posticipate), ciascuna con la data in cui ricompare. Vengono create una sola volta e non vengono mai eliminate; le tue sezioni restano invariate. Se trascini una copia altrove, resta lì finché la sua attività da seguire non passa a un’altra sezione.

Una copia messa in attesa di una notifica programmata resta aperta e mantiene quella data finché l’attività da seguire non si chiude o l’attesa non termina. Altrimenti, un’attività da seguire che sembra completata viene contrassegnata come completata in Todoist e si riapre se ricompare. Un nuovo titolo impostato qui viene aggiornato anche nella copia, a meno che nel frattempo tu non abbia modificato il titolo in Todoist: in quel caso, prevale il titolo di Todoist.

I messaggi dell’attività da seguire restano qui. Un progetto chiamato **The Machine** creato in precedenza diventa **Work - The Machine**, insieme alle sue attività.

- Hai spostato una copia a un giorno successivo in Todoist: l’attività da seguire viene posticipata fino a quel giorno e la sua scadenza resta invariata.
- Completata o contrassegnata come Non serve qui: anche la sua attività viene completata in Todoist, comprese quelle che hai creato tu. **Annulla** la riapre lì. In Todoist non viene eliminato nulla.
- Hai eliminato la copia in Todoist: l’attività da seguire si chiude come Non serve, con **Annulla**.
- Hai spostato un’attività in un progetto condiviso o l’hai assegnata a un’altra persona: la tua Machine smette di modificarla.
- Completata in Todoist: anche qui l’attività da seguire si chiude, proprio come per le attività che hai creato tu.

Se hai collegate più app per le attività, come Todoist e Microsoft To Do o due account Todoist, ognuna riceve tutte le attività da seguire. Se completi un’attività in un’app, l’attività da seguire si chiude qui e anche le sue copie nelle altre app.

Per interrompere questa sincronizzazione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continueranno ad arrivare. Se riattivi l’opzione, da quel momento verrà inviata a Todoist solo ciò che decidi tu.

## Collega Todoist

1. Nella dashboard: **Connessioni**, **Progetti e attività**, Todoist. Oppure nella pagina di configurazione della tua Machine ospitata su app.themachine.computer/setup: **Altre fonti**, Todoist. Sul tuo computer, prima abbina la tua Machine al tuo account.
2. Premi **Accedi con Todoist** e autorizza l’accesso.
3. Tornando in The Machine, l’accesso viene verificato subito e viene mostrato il tuo account Todoist.

Non ti chiede se è per Lavoro o Personale: sulla scheda compare **Lavoro e personale**.

## Incolla un token API

In **Oppure incolla un token API**, premi **Recupera il tuo token**. Todoist apre **Impostazioni**, **Integrazioni**, **Sviluppatore**: copia il token API, incollalo e premi **Collega**. Sul tuo computer, anche `assistant connect todoist` te lo chiede.

## Rimuovi Todoist

- Nella dashboard: **Connessioni**, apri Todoist, **Dettagli**, poi **Disconnetti**. Quello che è già stato importato resta e in Todoist non cambia nulla. La tua Machine dimentica l’accesso.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Todoist nella pagina di configurazione.

## Revoca l’accesso in Todoist

In Todoist: **Impostazioni**, **Integrazioni**, **Connesso**, poi rimuovi The Machine. Se hai incollato un token, reimpostalo in **Sviluppatore**.
