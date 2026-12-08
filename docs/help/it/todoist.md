---
title: Todoist
area: connections
summary: Le attività di Todoist che contano ora diventano attività nella tua Machine, e le tue attività compaiono anche in Todoist. Se ne completi una in un’app, risulta completata in entrambe.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: e96272ef8c814986
---
## Cosa legge

Le tue attività di Todoist. Un’attività diventa un’attività nella tua Machine quando è rilevante ora:

- Scade oggi o è scaduta nelle ultime due settimane.
- È stata aggiunta nell’ultima settimana.

Il resto dell’elenco rimane in secondo piano: aiuta a rispondere alle domande e a completare il tuo [Graph](graph.md), senza diventare un’attività nella tua Machine. Un’attività diventa tale quando arriva la scadenza.

Il titolo e la data di scadenza restano quelli che hai scelto. La Machine completa il resto, come per ogni attività che aggiungi.

I progetti condivisi restano esclusi, così come le attività aggiunte da altri o assegnate a te.

Todoist contiene sia le attività di lavoro sia quelle personali, quindi ogni attività va in Lavoro o Personale in base all’argomento, come un’attività che aggiungi tu. Se la inserisci in **Lavoro - The Machine** o **Personale - The Machine**, va nella sezione corrispondente. Spostala nell’altra e si sposta anche l’attività nella tua Machine. Todoist non viene mai condiviso con una Fleet di lavoro.

## Completate in entrambe

- Completata in Todoist: l’attività nella tua Machine si chiude da sola. **Annulla** la riapre. Se completi lì un’attività ricorrente, quella nella tua Machine si chiude per quella volta; se la sposti a un altro giorno, si sposta anche l’attività nella tua Machine.
- Riaperta in Todoist: si riapre anche l’attività nella tua Machine.
- Nuovo titolo o nuova data di scadenza in Todoist: l’attività nella tua Machine si aggiorna.
- Spostata a un giorno successivo in Todoist: l’attività nella tua Machine viene posticipata a quel giorno. Se la sposti a oggi o a un giorno precedente, l’attività posticipata torna. Un’attività con un Invia più tardi mantiene il suo orario.
- Eliminata in Todoist: l’attività nella tua Machine resta, ma non è più collegata all’attività di Todoist.

## Le tue attività in Todoist

Anche le tue attività aperte compaiono in Todoist, comprese quelle posticipate e quelle **in attesa**, con l’etichetta **machine** e la data di scadenza: quelle personali in un progetto chiamato **Personale - The Machine**, quelle di lavoro in **Lavoro - The Machine**. Puoi rinominare questi progetti. Un’attività di cui non è ancora chiara l’area va in Lavoro e viene spostata quando l’area è nota.

Con il piano gratuito di Todoist, se non c’è spazio per un altro progetto, le attività vanno nella Posta in arrivo. Succede anche quando condividi quel progetto. Ognuna rimanda alla relativa attività nella tua Machine e alla sua chat.

Quando posticipi un’attività, la sua copia resta aperta e viene spostata al giorno in cui tornerà. Quando è in attesa di altre persone, la sua copia riceve l’etichetta **in attesa** e viene spostata al momento in cui è ora di ricontattarle. La data di scadenza dell’attività nella tua Machine resta la scadenza dell’attività in Todoist (con Todoist Pro e Business, a meno che non abbia una tua data di scadenza) oppure compare in una riga “Scadenza” nella descrizione. Nella sezione **Per te** compaiono solo le attività aggiunte dalla tua Machine.

In Todoist, le attività che sembrano completate vengono contrassegnate e si riaprono se tornano. Anche un nuovo titolo modificato qui viene aggiornato nella copia, a meno che tu non abbia cambiato il titolo in Todoist nel frattempo: in quel caso prevale il tuo.

I messaggi dell’attività nella tua Machine restano qui. Un progetto chiamato **The Machine** creato in precedenza diventa **Lavoro - The Machine**, insieme alle sue attività.

- Se sposti una copia a un giorno successivo in Todoist, l’attività nella tua Machine viene posticipata a quel giorno e la sua data di scadenza resta invariata.
- Se la completi o la contrassegni come **Non serve** qui, anche la relativa attività viene completata in Todoist, comprese le tue attività personali. **Annulla** la riapre anche lì. In Todoist non viene eliminato nulla.
- Se elimini la copia in Todoist, l’attività nella tua Machine si chiude come **Non serve**, con **Annulla**.
- Se sposti un’attività in un progetto condiviso o la assegni a un’altra persona, la tua Machine smette di modificarla.
- Se completi un’attività in Todoist, si chiude anche qui, come per le tue attività personali.

Se colleghi più app di gestione delle attività (Todoist e Microsoft To Do, oppure due account Todoist), ognuna riceve tutte le attività della tua Machine. Se ne completi una in un’app, l’attività si chiude qui e si chiudono anche le sue copie nelle altre app.

Per interrompere la sincronizzazione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continueranno ad arrivare. Quando riattivi l’opzione, da quel momento in poi verrà inviata a Todoist solo ciò che decidi tu.

## Collega Todoist

1. Nella dashboard: **Connessioni**, **+ Aggiungi**, Todoist. Oppure, nella pagina di configurazione di una Machine ospitata su app.themachine.computer/setup: **Altre fonti**, Todoist. Sul tuo computer, prima collega la Machine al tuo account.
2. Premi **Accedi con Todoist** e autorizza l’accesso.
3. Tornata in The Machine, la connessione verifica subito l’accesso e mostra il tuo account Todoist.

Non ti chiede se scegliere Lavoro o Personale: la scheda mostra **Lavoro e personale**.

## Incolla un token API

In **Oppure incolla un token API**, premi **Recupera il tuo token**. Todoist apre **Impostazioni**, **Integrazioni**, **Sviluppatore**: copia il token API, incollalo e premi **Collega**. Sul tuo computer, anche `assistant connect todoist` te lo chiede.

## Rimuovi Todoist

- Nella dashboard: **Connessioni**, apri Todoist, **Dettagli**, poi **Disconnetti**. Quello che è già stato importato resta e in Todoist non cambia nulla. La tua Machine dimentica l’accesso.
- Su una Machine ospitata puoi anche premere **Rimuovi** accanto a Todoist nella pagina di configurazione.

## Revoca l’accesso in Todoist

In Todoist: **Impostazioni**, **Integrazioni**, **Connesso**, poi rimuovi The Machine. Se hai incollato un token, reimpostalo in **Sviluppatore**.
