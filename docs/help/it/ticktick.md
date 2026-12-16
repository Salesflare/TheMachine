---
title: TickTick
area: connections
summary: Importa le attività di TickTick e mantienile sincronizzate con le tue attività.
covers: connector:ticktick
code: connectors/ticktick.py, task_sync.py, machine/app/task_sync.py
site: Sign in with TickTick
translated: b35692075fbbf8bc
---
## Collegare TickTick

In **Connessioni**, scegli **+ Aggiungi**, poi **TickTick**. Se disponibile, scegli **Accedi con TickTick**. In alternativa, apri **Impostazioni** di TickTick, poi **Account** e infine **Token API**. Copia il token e incollalo in The Machine. Scegli **Aggiungine un altro** per collegare un altro account. The Machine rifiuta un accesso che riconosce come già collegato.

Quando TickTick assegna una scadenza al tuo accesso, la connessione ti chiede di riconnetterti una settimana prima che scada. Riconnettiti con lo stesso account TickTick. Se The Machine non riesce a verificare che si tratti dello stesso account, mantiene il vecchio accesso e ti chiede di aggiungere un altro account.

Se The Machine ha sostituito la tua connessione TickTick personalizzata, continua comunque a leggere solo le attività. Attiva **Aggiungere e chiudere compiti** o riconnettiti per sincronizzare le modifiche anche in TickTick.

Quando disconnetti TickTick, The Machine elimina l’accesso salvato e chiede a TickTick di revocarlo. Un token API che hai incollato resta valido in TickTick finché non lo sostituisci lì.

## Cosa viene importato

The Machine legge le attività aperte nei tuoi progetti e nella Posta in arrivo, comprese quelle senza data. I progetti condivisi, le attività assegnate ad altre persone e le note non vengono importati. Le copie di The Machine non vengono reimportate come nuove attività.

Un’attività con scadenza oggi o nei 14 giorni precedenti diventa un’attività in The Machine. Lo stesso vale per un’attività rilevata per la prima volta dopo il primo controllo. TickTick non comunica a The Machine quando è stata creata un’attività, quindi non può stabilire quali attività senza data fossero nuove prima della connessione.

## Cosa viene sincronizzato in TickTick

Quando **Aggiungere e chiudere compiti** è attivo, le altre tue attività vengono copiate in **Lavoro - The Machine** o **Personale - The Machine**. Ogni copia include il titolo, la data e, se disponibile, un link all’attività originale. The Machine non elimina mai nulla in TickTick.

TickTick sincronizza Fatto, Non serve e la riapertura, se li supporta. Le modifiche al titolo o alla data in TickTick vengono riportate nell’attività. Rimandare una copia sposta la data di scadenza, senza modificare la data di inizio, il fuso orario o l’impostazione per tutto il giorno. Quando l’attività torna, viene ripristinata anche la scadenza precedente, a meno che tu non l’abbia modificata in TickTick.

Se elimini una tua attività in TickTick, l’attività resta qui e il collegamento viene interrotto. Eliminare una copia può impostare l’attività su Non serve, se The Machine riesce a confermare l’eliminazione. Se non riesce a stabilire se un’attività è stata eliminata o spostata fuori dalla vista, non la modifica.

Se un’attività viene spostata in un altro progetto privato, mantiene il collegamento quando The Machine rileva lo spostamento. L’archiviazione di un progetto sospende i collegamenti finché non lo ripristini. Se un progetto diventa condiviso, The Machine smette di seguire le attività al suo interno.

## Cosa TickTick non consente a The Machine di fare

The Machine può ordinare le copie all’interno di un progetto, ma TickTick non permette di inserirle nelle sezioni. I controlli vengono eseguiti circa ogni cinque minuti. Se un controllo restituisce solo una parte della cronologia, The Machine non presume quali attività siano state completate o eliminate.

Per un’attività ricorrente, The Machine aspetta che non sia più possibile annullare Fatto, poi completa quell’occorrenza in TickTick. Non termina la serie. TickTick non permette a The Machine di annullare un’occorrenza completata né di associarla sempre a quella successiva.

L’estensione browser Tasks di The Machine non aggiunge pulsanti a TickTick.
