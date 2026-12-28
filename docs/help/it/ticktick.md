---
title: TickTick
area: connections
summary: Importa le attività di TickTick e sincronizzale con le tue attività.
covers: connector:ticktick
code: connectors/ticktick.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with TickTick
translated: ddb0528a8896bef9
---
## Collega TickTick

In **Connessioni**, scegli **+ Aggiungi**, poi **TickTick**. Se disponibile, scegli **Accedi con TickTick**. Altrimenti, apri **Impostazioni** in TickTick, poi **Account** e infine **Token API**. Copia il token e incollalo in The Machine. Scegli **Aggiungine un altro** per aggiungere un altro account. The Machine rifiuta gli accessi che riconosce come già collegati.

Quando TickTick assegna una scadenza al tuo accesso, la connessione ti chiede di riconnetterti una settimana prima che scada. Riconnettiti con lo stesso account TickTick. Se The Machine non riesce a verificare che sia lo stesso account, conserva il vecchio accesso e ti chiede di aggiungere un altro account.

Se The Machine ha sostituito la connessione TickTick che avevi configurato autonomamente, continua comunque a leggere solo le attività. Attiva **Aggiungere e chiudere compiti** oppure riconnettiti per sincronizzare le modifiche.

Quando scolleghi TickTick, The Machine elimina l’accesso salvato e chiede a TickTick di revocarlo. Un token API che hai incollato resta valido in TickTick finché non lo sostituisci lì.

## Cosa viene importato

The Machine legge le attività aperte nei tuoi progetti e nella tua Posta in arrivo, comprese quelle senza data. I progetti condivisi, le attività assegnate ad altre persone e le note non vengono importati. Le copie create da The Machine non vengono importate di nuovo come nuove attività.

Un’attività con scadenza oggi o nelle ultime due settimane entra tra le tue attività in The Machine. Lo stesso vale per un’attività rilevata per la prima volta dopo il controllo iniziale.

Di solito, contrassegnare un’attività come completata in TickTick chiude l’attività collegata entro un minuto o due, anche per le attività ricorrenti. Se sposti o salti la data di un’attività ricorrente senza completarla, cambia solo la data.

## Cosa viene sincronizzato con TickTick

Con **Aggiungere e chiudere compiti** attivo, le altre tue attività vengono copiate in **Work - The Machine** o **Personal - The Machine**. La copia include il titolo, la data e, se disponibile, un link all’attività originale. The Machine non elimina mai nulla in TickTick.

Gli stati Fatto e Non serve, e la riapertura, vengono sincronizzati se TickTick li supporta. Se rinomini un’attività o ne modifichi la data in TickTick, la modifica viene riportata sull’attività. Posticipare una copia sposta la data di scadenza e non modifica la data di inizio, il fuso orario né l’impostazione per tutto il giorno. Quando ricompare, viene ripristinata anche la data di scadenza precedente, a meno che tu non l’abbia modificata in TickTick.

Se elimini la tua attività in TickTick, l’attività resta qui e il collegamento viene interrotto. Se elimini una copia, l’attività può essere contrassegnata come Non serve quando The Machine riesce a confermare l’eliminazione. Se non riesce a capire se un’attività è stata eliminata o semplicemente non è più visibile, non modifica l’attività.

Se un’attività viene spostata in un altro progetto privato, mantiene il collegamento quando The Machine rileva lo spostamento. Se archivi un progetto, i suoi collegamenti vengono sospesi finché non lo ripristini. The Machine smette di seguire le attività di un progetto che diventa condiviso.

## Cosa TickTick non permette a The Machine di fare

The Machine può ordinare le copie in un progetto, ma TickTick non permette di inserirle nelle sezioni. I controlli completi vengono eseguiti circa ogni cinque minuti. Se un controllo non riesce a confermare cosa è successo a un’attività, The Machine non la modifica.

Per un’attività ricorrente, The Machine aspetta che non sia più possibile annullare lo stato Fatto prima di completare quell’occorrenza in TickTick. Non interrompe la serie. TickTick non permette a The Machine di annullare un’occorrenza completata. Se un’occorrenza completata potrebbe appartenere a più di una serie, The Machine non modifica l’attività, a meno che la data di scadenza precedente non chiarisca a quale serie appartiene.

L’estensione per browser The Machine: Tasks non aggiunge pulsanti a TickTick.
