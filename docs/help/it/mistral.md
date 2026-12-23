---
title: Mistral
area: connections
summary: Usa la tua Machine con i modelli di Mistral tramite una chiave API. Le Chat Pro include crediti API.
covers: mistral
code: docs/models.md, dashboard/settings-models.js
site: Other AI services, Save key, Keys, Remove
translated: 0479f4cb460cb2a1
---
## A cosa serve

Mistral è un provider europeo di IA. Con una chiave API di Mistral, la tua Machine usa i modelli di Mistral per leggere e creare bozze. Non addestriamo modelli di IA: le richieste vanno direttamente a Mistral, con il tuo account e secondo i termini del servizio. Se invece scegli IA inclusa, le richieste vengono elaborate con Microsoft Azure OpenAI. Le richieste possono essere elaborate anche fuori dall’UE.

## Crea una chiave

Mistral non consente di accedere da altre app, quindi serve una chiave API. Apri la sezione delle chiavi API nella [console Mistral](https://console.mistral.ai/) e creane una. Le Chat Pro include crediti API mensili. Esauriti quelli, Mistral addebita i costi in base all’utilizzo.

## Collega Mistral

Se usi una Machine ospitata, apri la pagina di configurazione, vai su La tua IA e apri **Altri servizi IA**. Scegli Mistral come provider, incolla la chiave e premi **Salva chiave**. Prima la chiave viene verificata con Mistral, poi la tua Machine la prova con una richiesta minima. Se la chiave non è corretta, viene mostrato un avviso e non viene salvato nulla.

Mistral Large diventa il modello principale. Puoi usare anche Mistral Small, un’opzione più economica per le chat o come alternativa di riserva.

Se usi il tuo computer, consulta la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

## Utilizzo

In **Impostazioni**, **Modello** indica «Usa la tua chiave API di Mistral». Le chiavi API non hanno limiti di utilizzo, quindi le attività in background non vengono mai sospese. Consulta [Modello](model.md).

## Rimuovi Mistral

Nella pagina di configurazione, sotto La tua IA, premi **Rimuovi** accanto a Mistral nella sezione **Chiavi**. La chiave viene eliminata dalla tua Machine e, se Mistral era il modello principale, subentra un altro modello collegato. Per annullare la chiave, eliminala dalla console Mistral.
