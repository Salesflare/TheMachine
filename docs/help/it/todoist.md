---
title: Todoist
area: connections
summary: Le attività di Todoist che contano adesso diventano attività qui, e le tue attività compaiono anche in Todoist. Se ne completi una da una parte, risulta completata anche dall’altra.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 81f036bf9ce3e83f
---
## Cosa legge

Le tue attività in Todoist. Un’attività diventa un’attività qui quando conta adesso:

- Scade oggi o è scaduta nelle ultime due settimane.
- È stata aggiunta nell’ultima settimana.

Il resto dell’elenco rimane in secondo piano: aiuta a rispondere alle domande e a completare il tuo [Graph](graph.md), senza creare un’attività qui. Un’attività diventa un’attività qui quando arriva la scadenza.

Il titolo resta quello che hai scelto, così come la scadenza. La Machine completa il resto, come per qualsiasi attività che aggiungi.

I progetti condivisi restano esclusi, così come le attività aggiunte da altri o assegnate a te.

## Completata da entrambe le parti

- Completata in Todoist: l’attività corrispondente qui si chiude automaticamente. **Annulla** la riapre. Se completi in Todoist un’attività ripetuta, quella qui si chiude solo per quella volta. Se la sposti a un altro giorno, si sposta anche l’attività qui.
- Riaperta in Todoist: si riapre anche l’attività qui.
- Se cambi il titolo o la scadenza in Todoist, la modifica si applica anche all’attività qui.
- Eliminata in Todoist: l’attività qui rimane, ma non è più collegata a quella di Todoist.

## Le tue attività in Todoist

Le attività che trovi in **Per te** compaiono anche in Todoist, con l’etichetta **machine** e la relativa scadenza: quelle personali in un progetto chiamato **Personale - The Machine**, quelle di lavoro in **Lavoro - The Machine**. Puoi rinominare questi progetti. Se non è ancora chiaro a quale area appartiene un’attività, viene aggiunta a Lavoro e spostata quando l’area è nota.

Con il piano gratuito di Todoist, se non c’è spazio per un altro progetto, le attività vengono aggiunte alla Posta in arrivo. Succede anche quando condividi il progetto. Ogni attività contiene un link alla relativa attività qui e alla sua chat.

Quando un’attività esce da **Per te** perché è in attesa di altre persone o perché la posticipi, la copia in Todoist viene contrassegnata come completata. Si riapre quando l’attività torna in **Per te**. I messaggi dell’attività restano qui. Se avevi già un progetto chiamato **The Machine**, diventa **Lavoro - The Machine** e mantiene le sue attività.

- Se completi un’attività qui o la contrassegni come Non serve, viene completata anche in Todoist, anche se era una delle tue attività personali. **Annulla** la riapre anche lì. In Todoist non viene eliminato nulla.
- Se elimini la copia in Todoist, l’attività qui si chiude come Non serve e puoi usare **Annulla** per riaprirla.
- Se sposti un’attività in un progetto condiviso o la assegni a qualcun altro, la tua Machine smette di modificarla.
- Se completi un’attività in Todoist, si chiude anche qui, come succede per le tue attività personali.

Se colleghi più app per gestire le attività, per esempio Todoist e Microsoft To Do o due account Todoist, ognuna riceve tutte le attività. Completandone una in un’app, l’attività si chiude qui e anche le copie nelle altre app.

Per disattivare questa funzione, disattiva **Può fare cose** in **Dettagli**. Le tue attività continueranno ad arrivare. Se la riattivi, da quel momento verranno aggiunte a Todoist solo le attività che decidi di aggiungere.

## Collega Todoist

1. Nella dashboard: **Connessioni**, **+ Aggiungi**, Todoist. Oppure, nella pagina di configurazione di una Machine ospitata su app.themachine.computer/setup: **Altre fonti**, Todoist. Se usi il tuo computer, prima abbina la Machine al tuo account.
2. Premi **Accedi con Todoist** e autorizza l’accesso.
3. Tornata in The Machine, la Machine verifica subito l’accesso e mostra il tuo account Todoist.

Come per qualsiasi connessione, scegli **Lavoro** o **Personale**. Le attività di Todoist diventano attività in quell’area.

## Incolla invece un token API

In **Oppure incolla un token API**, premi **Recupera il tuo token**. In Todoist, apri **Impostazioni**, **Integrazioni**, **Sviluppatore**. Copia il token API, incollalo e premi **Collega**. Se usi il tuo computer, anche `assistant connect todoist` te lo chiede.

## Rimuovi Todoist

- Nella dashboard: **Connessioni**, apri Todoist, **Dettagli**, poi **Disconnetti**. Le attività già importate restano e in Todoist non cambia nulla. La tua Machine dimentica l’accesso.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto a Todoist nella pagina di configurazione.

## Revoca l’accesso in Todoist

In Todoist, apri **Impostazioni**, **Integrazioni**, **Connesso**, poi rimuovi The Machine. Se hai incollato un token, reimpostalo in **Sviluppatore**.
