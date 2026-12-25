---
title: Mistral
area: connections
summary: Usa i modelli di Mistral sulla tua Machine con una chiave API di Mistral. Le Chat Pro include crediti API.
covers: mistral
code: docs/models.md, dashboard/settings-models.js
site: Other AI services, Save key, Keys, Remove
translated: 5535b38238c8c890
---
## A cosa serve

Mistral è un provider europeo di IA. Con una chiave API di Mistral, la tua Machine usa i modelli di Mistral per leggere e creare bozze. Non addestriamo modelli di IA: le richieste vanno direttamente a Mistral, con il tuo account e secondo i suoi termini. Se scegli invece IA inclusa, le richieste vengono elaborate con Microsoft Azure OpenAI. Possono anche essere elaborate al di fuori dell’UE.

## Crea una chiave

Mistral non consente l’accesso da altre app, quindi serve una chiave API. Nella [console di Mistral](https://console.mistral.ai/), apri la sezione delle chiavi API e creane una. Le Chat Pro include crediti API mensili. Una volta esauriti, Mistral ti addebita l’utilizzo.

## Collega Mistral

Su una Machine ospitata, apri la pagina di configurazione, vai a La tua IA e apri **Altri servizi di IA**. Scegli Mistral come provider, incolla la chiave e premi **Salva chiave**. Prima la chiave viene verificata con Mistral, poi la tua Machine la prova con una richiesta minima. Se la chiave non è valida, te lo segnala subito e non salva nulla.

Mistral Large diventa il modello principale. È disponibile anche Mistral Small, un’opzione più economica per le chat o da usare come alternativa.

Se usi il tuo computer, consulta la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

## Utilizzo

In **Impostazioni**, **Modello** indica «Usa la tua chiave API di Mistral». Le chiavi API non hanno limiti di utilizzo, quindi le attività in background non si interrompono mai per questo motivo. Consulta [Modello](model.md).

## Rimuovi Mistral

Nella pagina di configurazione, sotto La tua IA, premi **Rimuovi** accanto a Mistral in **Chiavi**. La chiave viene eliminata dalla tua Machine e, se Mistral era il modello principale, subentra un altro modello collegato. Per annullare la chiave, eliminala nella console di Mistral. Finché non lo fai, continua a funzionare e le vecchie copie di backup crittografate della tua Machine potrebbero conservarla fino alla scadenza.
