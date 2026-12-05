---
title: Todoist
area: connections
summary: Le attività Todoist che ti servono ora diventano attività, e le attività che aggiungi qui compaiono in Todoist. Se ne completi una da una parte, risulta completata anche dall’altra.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 9ce07ab0d6bc55cb
---
## Cosa legge

Le tue attività in Todoist. Un’attività diventa un’attività da fare quando è importante adesso:

- Scade oggi o è scaduta nelle ultime due settimane.
- È stata aggiunta nell’ultima settimana.

Il resto dell’elenco resta in secondo piano: aiuta a rispondere alle domande e a completare il tuo [Graph](graph.md), ma non diventa un’attività da fare. Un’attività diventa un’attività da fare quando arriva la scadenza.

Il titolo resta quello che hai scelto e lo stesso vale per la scadenza. La Machine completa il resto, come per qualsiasi attività da fare che aggiungi.

I progetti condivisi restano esclusi, così come le attività aggiunte da altre persone o assegnate a te.

Todoist include sia Lavoro che Personale, quindi ogni attività viene assegnata a Lavoro o Personale in base al suo contenuto, come un’attività da fare che aggiungi. Un’attività che inserisci in **Work - The Machine** o **Personal - The Machine** va nell’area corrispondente. Se la sposti nell’altra, si sposta anche la relativa attività da fare. Todoist non viene mai condiviso con una Fleet di lavoro.

## Se la completi da una parte

- Completata in Todoist: la relativa attività da fare si chiude automaticamente. **Annulla** la riapre. Se completi una ripetizione, l’attività da fare si chiude solo per quella volta; se la sposti a un altro giorno, si sposta anche l’attività da fare.
- Riaperta in Todoist: si riapre anche la relativa attività da fare.
- Nuovo titolo o nuova scadenza in Todoist: vengono aggiornati anche nell’attività da fare.
- Spostata a un giorno successivo in Todoist: l’attività da fare viene posticipata fino a quel giorno. Se la sposti a oggi o a un giorno precedente, l’attività posticipata ricompare. Un’attività da fare con un orario di Invia più tardi mantiene il suo orario.
- Eliminata in Todoist: l’attività da fare resta qui, ma non è più collegata all’attività.

## Le tue attività da fare in Todoist

Anche le attività da fare che trovi in **Per te** compaiono in Todoist, con l’etichetta **machine** e la relativa scadenza: quelle personali in un progetto chiamato **Personal - The Machine**, quelle di lavoro in **Work - The Machine**. Puoi rinominare questi progetti. Un’attività da fare di cui non si conosce ancora l’area viene assegnata a Lavoro e spostata quando l’area è nota.

Con il piano gratuito di Todoist, se non c’è spazio per un altro progetto, le attività finiscono nella Posta in arrivo. Succede anche quando condividi il progetto. Ognuna contiene un link all’attività da fare e alla chat corrispondenti.

Quando posticipi un’attività da fare, la sua copia resta aperta e viene spostata al giorno in cui ricompare. Se è in attesa di altre persone, la copia riceve l’etichetta **in attesa** e viene spostata al momento in cui è ora di ricontattarle. La scadenza dell’attività da fare resta quella dell’attività (nei piani Todoist Pro e Business, a meno che non sia una tua scadenza) oppure compare come riga «Due» nella descrizione. In **Per te** tornano solo le attività aggiunte dalla tua Machine.

I messaggi dell’attività da fare restano qui. Un progetto chiamato **The Machine** creato in precedenza diventa **Work - The Machine**, insieme alle sue attività.

- Se sposti una copia a un giorno successivo in Todoist, la relativa attività da fare viene posticipata fino a quel giorno e mantiene la sua scadenza.
- Se completi un’attività o la contrassegni come Non serve qui, viene completata anche in Todoist, anche se è una tua attività. **Annulla** la riapre anche lì. L’attività non viene eliminata da Todoist.
- Se elimini la copia in Todoist, l’attività da fare viene chiusa come Non serve, con **Annulla**.
- Se sposti un’attività in un progetto condiviso o la assegni a un’altra persona, la tua Machine smette di modificarla.
- Se completi un’attività in Todoist, la relativa attività da fare si chiude anche qui, come succede con le tue attività.

Se colleghi più app per le attività (Todoist e Microsoft To Do, oppure due account Todoist), ognuna riceve tutte le attività da fare. Completandone una in un’app, l’attività da fare si chiude qui e anche nelle altre app.

Per interrompere la sincronizzazione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continuano ad arrivare. Se riattivi l’opzione, da quel momento in poi verranno inviate a Todoist solo le attività che scegli.

## Collegalo

1. Nella dashboard: **Connessioni**, **+ Aggiungi**, Todoist. Oppure, nella pagina di configurazione di una Machine ospitata, all’indirizzo app.themachine.computer/setup: **Altre fonti**, Todoist. Sul tuo computer, prima devi associarla al tuo account.
2. Premi **Accedi con Todoist** e autorizza l’accesso.
3. Tornando a The Machine, l’accesso viene verificato subito e viene mostrato il tuo account Todoist.

Non ti chiede se scegliere Lavoro o Personale: sulla scheda compare **Lavoro e personale**.

## Incolla un token API

In **Oppure incolla un token API**, premi **Recupera il tuo token**. In Todoist apri **Impostazioni**, **Integrazioni**, **Sviluppatore**: copia il token API, incollalo e premi **Collega**. Anche sul tuo computer, `assistant connect todoist` te lo chiede.

## Rimuovilo

- Nella dashboard: **Connessioni**, apri Todoist, **Dettagli**, poi **Disconnetti**. Le attività già importate restano e Todoist non cambia. La tua Machine dimentica l’accesso.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto a Todoist nella pagina di configurazione.

## Revoca l’accesso in Todoist

In Todoist: **Impostazioni**, **Integrazioni**, **Connesso**, poi rimuovi The Machine. Se hai incollato un token, reimpostalo in **Sviluppatore**.
