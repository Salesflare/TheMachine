---
title: Todoist
area: connections
summary: Le attività di Todoist che ti servono ora diventano attività, e le tue attività compaiono anche in Todoist. Se ne completi una da una parte, risulta completata anche dall’altra.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 996ce0845bc84f5a
---
## Cosa legge

Le tue attività in Todoist. Un’attività diventa un’attività quando ti serve ora:

- Scade oggi o è scaduta nelle ultime due settimane.
- È stata aggiunta nell’ultima settimana.

Il resto dell’elenco rimane sullo sfondo: aiuta a rispondere alle domande e a completare il tuo [Graph](graph.md), senza creare attività. Un’attività diventa un’attività quando arriva la scadenza.

Il titolo e la scadenza restano quelli che hai scelto. The Machine completa il resto, come per qualsiasi attività che aggiungi.

I progetti condivisi restano esclusi, così come le attività aggiunte da altre persone o assegnate a te.

Todoist contiene sia Lavoro sia Personale, quindi ogni attività viene assegnata a Lavoro o Personale in base al suo contenuto, come un’attività che aggiungi. Un’attività inserita in **Work - The Machine** o **Personal - The Machine** viene assegnata a quell’area. Se la sposti nell’altra, si sposta anche l’attività corrispondente. Todoist non viene mai condiviso con una Fleet di lavoro.

## Completate da una parte o dall’altra

- Se la completi in Todoist, l’attività corrispondente si chiude automaticamente. **Annulla** la riapre. Se completi lì un’attività ricorrente, la relativa attività si chiude solo per quella volta; se la sposti a un altro giorno, si sposta anche l’attività corrispondente.
- Se la riapri in Todoist, si riapre anche l’attività corrispondente.
- Se cambi il titolo o la scadenza in Todoist, la modifica viene applicata anche all’attività corrispondente.
- Se la elimini in Todoist, l’attività corrispondente resta qui, ma non è più collegata all’attività di Todoist.

## Le tue attività in Todoist

Anche le attività che trovi in **Per te** compaiono in Todoist, con l’etichetta **machine** e la relativa scadenza: quelle personali in un progetto chiamato **Personal - The Machine**, quelle di lavoro in **Work - The Machine**. Puoi rinominare questi progetti. Un’attività di cui non è ancora chiara l’area viene assegnata a Lavoro e spostata quando si conosce l’area.

Con il piano gratuito di Todoist, se non c’è spazio per un altro progetto, le attività vengono aggiunte alla Posta in arrivo. Succede lo stesso se condividi il progetto. Ogni attività rimanda alla relativa attività e alla sua chat.

Quando un’attività esce da **Per te** (perché è in attesa di altre persone o la posticipi), la sua copia viene contrassegnata come completata in Todoist e si riapre quando l’attività torna. I messaggi dell’attività restano qui. Un progetto chiamato **The Machine**, creato in precedenza, diventa **Work - The Machine**, insieme alle sue attività.

- Se la completi o la contrassegni come Non serve qui, anche l’attività corrispondente risulta completata in Todoist, anche se l’avevi creata tu. **Annulla** la riapre anche lì. In Todoist non viene eliminato nulla.
- Se elimini la copia in Todoist, l’attività corrispondente si chiude con lo stato Non serve. Puoi usare **Annulla**.
- Se sposti un’attività in un progetto condiviso o la assegni a qualcun altro, la tua Machine smette di modificarla.
- Se la completi in Todoist, si chiude anche qui, come per le attività che hai creato tu.

Se colleghi più app per le attività (Todoist e Microsoft To Do, oppure due account Todoist), ognuna riceve tutte le attività. Se ne completi una in un’app, l’attività si chiude qui e anche le copie nelle altre app.

Per disattivare questa funzione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continuano ad arrivare. Quando la riattivi, solo le attività che decidi da quel momento in poi vengono aggiunte a Todoist.

## Collegare Todoist

1. Nella dashboard: **Connessioni**, **+ Aggiungi**, Todoist. Oppure, nella pagina di configurazione di una Machine ospitata, all’indirizzo app.themachine.computer/setup: **Altre fonti**, Todoist. Sul tuo computer, collega prima la Machine al tuo account.
2. Premi **Accedi con Todoist** e autorizza l’accesso.
3. Tornata in The Machine, la connessione verifica subito l’accesso e mostra il tuo account Todoist.

Non ti chiede di scegliere tra Lavoro e Personale: sulla scheda compare **Lavoro e personale**.

## Incollare un token API

In **Oppure incolla un token API**, premi **Recupera il tuo token**. Todoist apre **Impostazioni**, **Integrazioni**, **Sviluppatore**: copia il token API, incollalo e premi **Collega**. Anche sul tuo computer, `assistant connect todoist` te lo chiede.

## Rimuovere Todoist

- Nella dashboard: **Connessioni**, apri Todoist, **Dettagli**, poi **Disconnetti**. Le attività già importate restano e in Todoist non cambia nulla. La tua Machine dimentica l’accesso.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Todoist nella pagina di configurazione.

## Revocare l’accesso in Todoist

In Todoist: **Impostazioni**, **Integrazioni**, **Connesso**, poi rimuovi The Machine. Se hai incollato un token, reimpostalo in **Sviluppatore**.
