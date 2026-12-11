---
title: Todoist
area: connections
summary: Le attività Todoist che contano adesso diventano attività da fare, e le tue attività da fare compaiono in Todoist. Se ne completi una da una parte, risulta completata anche dall’altra.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 5ca0d2b87655fe23
---
## Cosa legge

Le tue attività personali in Todoist. Un’attività diventa un’attività da fare quando conta adesso:

- È in scadenza oggi o è scaduta nelle ultime due settimane.
- È stata aggiunta nell’ultima settimana.

Il resto dell’elenco resta in secondo piano: aiuta a rispondere alle domande e a completare il tuo [Graph](graph.md), senza creare attività da fare. Un’attività diventa un’attività da fare quando arriva la sua scadenza.

Il titolo e la data di scadenza restano quelli che hai scelto. The Machine completa il resto, come per qualsiasi attività da fare che aggiungi.

I progetti condivisi restano esclusi, così come le attività aggiunte da altre persone o assegnate a te.

Todoist include sia Lavoro sia Personale, quindi ogni attività viene assegnata a Lavoro o Personale in base al suo contenuto, come un’attività da fare che aggiungi tu. Un’attività che inserisci in **Work - The Machine** o **Personal - The Machine** va nella sezione corrispondente. Se la sposti nell’altra, si sposta anche la relativa attività da fare. Todoist non viene mai condiviso con una Fleet di lavoro.

## Completate da una parte, completate anche dall’altra

- Completata in Todoist: la relativa attività da fare si chiude automaticamente. **Annulla** la riapre. Se completi un’attività ricorrente in Todoist, la relativa attività da fare si chiude solo per quella volta; se la sposti a un altro giorno, si sposta anche la relativa attività da fare.
- Riaperta in Todoist: si riapre anche la relativa attività da fare.
- Nuovo titolo o nuova data di scadenza in Todoist: vengono aggiornati anche nell’attività da fare.
- Spostata a un giorno successivo in Todoist: la relativa attività da fare viene posticipata fino a quel giorno. Se la sposti a oggi o a un giorno precedente, l’attività da fare posticipata torna. Un’attività da fare con l’opzione Invia più tardi mantiene l’orario impostato.
- Eliminata in Todoist: la relativa attività da fare resta qui, ma non è più collegata all’attività.

## Le tue attività da fare in Todoist

Anche le attività da fare aperte compaiono in Todoist, incluse quelle posticipate e quelle in attesa, con il titolo e la data di scadenza: quelle Personali in un progetto chiamato **Personal - The Machine**, quelle di Lavoro in **Work - The Machine**. Puoi rinominare questi progetti. Un’attività da fare di cui non è ancora chiara l’area viene assegnata a Lavoro e spostata quando l’area è definita.

Con il piano gratuito di Todoist, se non c’è spazio per un altro progetto, le attività vengono aggiunte alla Posta in arrivo. Succede anche quando condividi il progetto. Ognuna ha un link **Apri in The Machine** nella descrizione. Una copia creata senza quel link riceve invece l’etichetta **machine**.

Quando posticipi un’attività da fare, la sua copia resta aperta e viene spostata al giorno in cui tornerà. Quando è in attesa di altre persone, la copia viene spostata al momento in cui è previsto un nuovo controllo. La scadenza originale resta in The Machine e nel campo Scadenza di Todoist nei piani Pro e Business, a meno che tu non abbia già impostato una scadenza lì.

In ogni progetto, la tua Machine aggiunge tre sezioni, nello stesso ordine delle attività da fare in The Machine: **Serve il tuo intervento** in cima, poi **In attesa**, quindi **Più tardi** (posticipate), ciascuna con la data in cui le attività tornano. Vengono create una sola volta e non vengono mai eliminate, mentre le tue sezioni restano invariate. Se trascini una copia altrove, resta lì finché la relativa attività da fare non passa a un’altra sezione.

Una copia messa in attesa per una notifica programmata resta aperta e prende quella data finché la relativa attività da fare non si chiude o l’attesa non termina. Altrimenti, un’attività da fare che sembra completata viene contrassegnata come completata in Todoist e si riapre se torna. Se modifichi il titolo qui, cambia anche nella copia, a meno che tu non abbia modificato il titolo in Todoist nel frattempo: in quel caso, prevale il tuo titolo.

I messaggi dell’attività da fare restano qui. Un progetto chiamato **The Machine** creato in precedenza diventa **Work - The Machine**, insieme alle sue attività.

- Se sposti una copia a un giorno successivo in Todoist, la relativa attività da fare viene posticipata fino a quel giorno e la sua data di scadenza resta invariata.
- Se la contrassegni come completata o selezioni Non serve qui, anche l’attività risulta completata in Todoist, comprese quelle che hai aggiunto tu. **Annulla** la riapre in Todoist. In Todoist non viene eliminato nulla.
- Se elimini la copia in Todoist, la relativa attività da fare si chiude come Non serve, con l’opzione **Annulla**.
- Se sposti un’attività in un progetto condiviso o la assegni a un’altra persona, la tua Machine smette di modificarla.
- Completata in Todoist: la relativa attività da fare si chiude qui, come succede per le tue attività personali.

Se hai collegato più app per le attività (Todoist e Microsoft To Do, oppure due account Todoist), ognuna riceve tutte le attività da fare. Se ne completi una in un’app, si chiude qui e si chiudono anche le copie nelle altre app.

Per interrompere la sincronizzazione, disattiva **Aggiungere e chiudere compiti** in **Dettagli**. Le tue attività continueranno ad arrivare. Se riattivi l’opzione, da quel momento Todoist riceverà solo le attività che decidi di inviare.

## Collegalo

1. Nella dashboard: **Connessioni**, **+ Aggiungi**, Todoist. Oppure, nella pagina di configurazione di una Machine ospitata, all’indirizzo app.themachine.computer/setup: **Altre fonti**, Todoist. Sul tuo computer, prima abbinala al tuo account.
2. Premi **Accedi con Todoist** e autorizza l’accesso.
3. Tornando a The Machine, l’accesso viene verificato subito e viene mostrato il tuo account Todoist.

Non ti chiede se vuoi Lavoro o Personale: sulla scheda trovi **Lavoro e personale**.

## Incolla un token API

In **Oppure incolla un token API**, premi **Recupera il tuo token**. Todoist apre **Impostazioni**, **Integrazioni**, **Sviluppatore**: copia il token API, incollalo e premi **Collega**. Sul tuo computer, anche `assistant connect todoist` te lo chiede.

## Rimuovilo

- Nella dashboard: **Connessioni**, apri Todoist, **Dettagli**, poi **Disconnetti**. Quello che è già stato importato resta e in Todoist non cambia nulla. La tua Machine dimentica l’accesso.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Todoist nella pagina di configurazione.

## Revoca l’accesso da Todoist

In Todoist: **Impostazioni**, **Integrazioni**, **Connesso**, poi rimuovi The Machine. Se hai incollato un token, reimpostalo in **Sviluppatore**.
