---
title: Todoist
area: connections
summary: Le attività di Todoist che contano adesso diventano attività per te, e quelle che aggiungi qui compaiono anche in Todoist. Se completi un’attività da una parte, risulta completata anche dall’altra.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 8c4c8b693b463b2e
---
## Cosa legge

Le tue attività in Todoist. Un’attività diventa un’attività per te quando conta:

- Scade oggi o è scaduta nelle ultime due settimane.
- È stata aggiunta nell’ultima settimana.

Il resto dell’elenco resta in secondo piano: aiuta a rispondere alle domande e a completare il tuo [Graph](graph.md), senza diventare un’attività per te. Un’attività diventa un’attività per te quando arriva la scadenza.

Il titolo resta quello che hai scelto tu, così come la scadenza. La Machine completa il resto, come per ogni attività che aggiungi.

I progetti condivisi restano esclusi, così come le attività aggiunte da altre persone o assegnate a te.

## Completate da una parte o dall’altra

- Completata in Todoist: l’attività corrispondente viene completata da sola. **Annulla** la riapre. Se completi un’attività ricorrente, l’attività corrispondente viene completata solo per quella volta; se la sposti a un altro giorno, si sposta anche l’attività corrispondente.
- Riaperta in Todoist: si riapre anche l’attività corrispondente.
- Nuovo titolo o nuova scadenza in Todoist: l’attività corrispondente viene aggiornata.
- Eliminata in Todoist: l’attività corrispondente resta qui, ma non è più collegata all’attività di Todoist.

## Le tue attività in Todoist

Anche le attività che trovi in **Per te** compaiono in Todoist, con l’etichetta **machine** e la relativa scadenza: quelle Personali in un progetto chiamato **Personale - The Machine**, quelle di Lavoro in **Lavoro - The Machine**. Puoi rinominare questi progetti. Se non è ancora chiaro a quale area appartenga un’attività, viene inserita in Lavoro e spostata quando si sa a quale area appartiene.

Con il piano gratuito di Todoist, se non c’è spazio per un altro progetto, le attività finiscono nella Posta in arrivo. Succede lo stesso se condividi il progetto. Ognuna contiene un link all’attività corrispondente e alla sua chat.

Quando un’attività non è più in **Per te** (perché è in attesa di altre persone o l’hai posticipata), la sua copia in Todoist viene contrassegnata come completata e si riapre quando l’attività torna. I messaggi dell’attività restano qui. Se avevi già un progetto chiamato **The Machine**, diventa **Lavoro - The Machine**, insieme alle sue attività.

- Se qui contrassegni un’attività come Fatto o Non serve, viene completata anche in Todoist, persino se era una delle tue attività. **Annulla** la riapre anche lì. In Todoist non viene eliminato nulla.
- Se elimini la copia in Todoist, l’attività corrispondente viene contrassegnata come Non serve, con **Annulla**.
- Se sposti un’attività in un progetto condiviso o la assegni a un’altra persona, la tua Machine smette di modificarla.
- Se completi un’attività in Todoist, anche qui viene completata l’attività corrispondente, proprio come succede con le tue attività.

Per interrompere questa sincronizzazione, disattiva **Può fare cose** in **Dettagli**. Le tue attività continueranno ad arrivare. Quando la riattivi, solo le attività che deciderai da quel momento in poi verranno inviate a Todoist. Se hai collegato una sola app per le attività, riceve tutte le tue attività. Se ne hai collegate più di una (Todoist e Microsoft To Do, oppure due account Todoist), ognuna riceve le attività della propria area; se ne hai due nella stessa area, le riceve la prima.

## Collega Todoist

1. Nella dashboard: **Connessioni**, **+ Aggiungi**, Todoist. Oppure, nella pagina di configurazione di una Machine ospitata, all’indirizzo app.themachine.computer/setup: **Altre fonti**, Todoist. Sul tuo computer, prima collega la tua Machine al tuo account.
2. Premi **Accedi con Todoist** e autorizza l’accesso.
3. Tornato in The Machine, l’accesso viene verificato subito e compare il tuo account Todoist.

Scegli **Lavoro** o **Personale**, come per qualsiasi connessione. Le attività vengono aggiunte come attività per te in quell’area.

## Incolla un token API

In **Oppure incolla un token API**, premi **Recupera il tuo token**. Todoist apre **Impostazioni**, **Integrazioni**, **Sviluppatore**: copia il tuo token API, incollalo e premi **Collega**. Sul tuo computer, anche `assistant connect todoist` te lo chiede.

## Rimuovi la connessione

- Nella dashboard: **Connessioni**, apri Todoist, **Dettagli**, poi **Disconnetti**. Le attività già importate restano qui e in Todoist non cambia nulla. La tua Machine dimentica l’accesso.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto a Todoist nella pagina di configurazione.

## Revoca l’accesso in Todoist

In Todoist: **Impostazioni**, **Integrazioni**, **Connesso**, poi rimuovi The Machine. Se hai incollato un token, reimpostalo in **Sviluppatore**.
