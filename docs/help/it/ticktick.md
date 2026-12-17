---
title: TickTick
area: connections
summary: Importa le attività di TickTick e sincronizzale con le tue attività.
covers: connector:ticktick
code: connectors/ticktick.py, task_sync.py, machine/app/task_sync.py
site: Sign in with TickTick
translated: 5be66ce5c5184b25
---
## Collega TickTick

In **Connessioni**, scegli **+ Aggiungi**, poi **TickTick**. Se disponibile, scegli **Accedi con TickTick**. In alternativa, apri **Impostazioni** di TickTick, poi **Account** e **Token API**. Copia il token e incollalo in The Machine. Per un altro account, scegli **Aggiungine un altro**. The Machine rifiuta gli accessi che riconosce come già collegati.

Quando TickTick imposta una scadenza per il tuo accesso, la connessione ti chiede di riconnetterti una settimana prima che scada. Riconnettiti con lo stesso account TickTick. Se The Machine non riesce a verificare che si tratti dello stesso account, conserva il vecchio accesso e ti chiede invece di aggiungere un altro account.

Se The Machine ha rilevato una connessione TickTick che avevi creato tu, continua comunque a leggere solo le attività. Attiva **Aggiungere e chiudere compiti** oppure riconnettiti per sincronizzare le modifiche.

Quando scolleghi TickTick, The Machine elimina l’accesso salvato e chiede a TickTick di revocarlo. Un token API che hai incollato resta valido in TickTick finché non lo sostituisci lì.

## Cosa viene importato

The Machine legge le attività aperte nei tuoi progetti personali e nella Posta in arrivo, comprese quelle senza data. I progetti condivisi, le attività assegnate a qualcun altro e le note non vengono importati. Le copie di The Machine non vengono reimportate come nuove attività.

Un’attività con scadenza oggi o negli ultimi due settimane diventa un’attività. Lo stesso vale per un’attività rilevata per la prima volta dopo il primo controllo.

Di solito, completare un’attività in TickTick chiude l’attività collegata entro un minuto o due, anche nel caso delle attività ricorrenti. Se sposti o salti la data di un’attività ricorrente senza completarla, cambia solo la data.

## Cosa viene sincronizzato in TickTick

Con **Aggiungere e chiudere compiti** attivo, le altre tue attività vengono copiate in **Lavoro - The Machine** o **Personale - The Machine**. La copia include il titolo, la data e, se disponibile, un link all’originale. The Machine non elimina mai nulla in TickTick.

**Fatto**, **Non serve** e la riapertura si sincronizzano quando TickTick li supporta. Se rinomini un’attività o ne cambi la data in TickTick, la modifica viene riportata nell’attività. Posticipare una copia sposta la scadenza, ma non modifica la data di inizio, il fuso orario o l’impostazione per l’intera giornata. Quando l’attività viene sincronizzata di nuovo, torna anche la scadenza precedente, a meno che tu non l’abbia modificata in TickTick.

Se elimini una tua attività in TickTick, l’attività qui resta e il collegamento viene rimosso. Eliminare una copia può impostare l’attività su **Non serve**, se The Machine riesce a confermare l’eliminazione. Se non riesce a capire se l’attività è stata eliminata o semplicemente spostata fuori dalla visualizzazione, non la modifica.

Se The Machine rileva che un’attività è stata spostata in un altro progetto privato, il collegamento resta attivo. Se archivi un progetto, i suoi collegamenti vengono sospesi finché non lo ripristini. The Machine smette di seguire le attività di un progetto che diventa condiviso.

## Cosa non può fare The Machine in TickTick

The Machine può ordinare le copie all’interno di un progetto, ma TickTick non permette di inserirle nelle sezioni. I controlli completi vengono eseguiti circa ogni cinque minuti. Se un controllo non riesce a confermare cosa è successo a un’attività, The Machine non la modifica.

Per un’attività ricorrente, The Machine aspetta che non sia più possibile annullare lo stato **Fatto** prima di completare quell’occorrenza in TickTick. Non interrompe la serie. TickTick non permette a The Machine di annullare un’occorrenza completata. Se un’occorrenza completata potrebbe appartenere a più serie, The Machine non modifica l’attività, a meno che la scadenza precedente non permetta di stabilirlo.

L’estensione del browser The Machine: Tasks non aggiunge pulsanti a TickTick.
