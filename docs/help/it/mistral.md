---
title: Mistral
area: connections
summary: Usa la tua Machine con i modelli di Mistral tramite una chiave API di Mistral. Le Chat Pro include crediti API.
covers: mistral
code: docs/models.md, dashboard/settings-models.js
site: Other AI services, Save key, Keys, Remove
translated: 6b4229375288ec7f
---
## A cosa serve

Mistral è un fornitore europeo di IA. Con una chiave API di Mistral, la tua Machine legge e prepara bozze con i modelli di Mistral. La Machine non ha un’IA propria: le richieste vanno direttamente a Mistral, con il tuo account e alle condizioni di Mistral.

## Procurati una chiave

Mistral non permette di accedere ad altre app, quindi serve una chiave API. Nella [console di Mistral](https://console.mistral.ai/), apri le chiavi API e creane una. Le Chat Pro include crediti API mensili; una volta esauriti, Mistral ti addebita i costi in base all’utilizzo.

## Collega Mistral

Su una Machine ospitata, apri la pagina di configurazione, vai su La tua IA e apri **Altri servizi di IA**. Scegli Mistral come fornitore, incolla la chiave e premi **Salva chiave**. Prima la chiave viene verificata con Mistral, poi la tua Machine la prova con una richiesta minima. Se la chiave non è valida, lo vedrai subito e non verrà salvato nulla.

Mistral Large diventa il modello principale. È disponibile anche Mistral Small, un’opzione più economica per le chat o come alternativa di riserva.

Se usi il tuo computer, consulta la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

## Utilizzo

In **Impostazioni**, **Modello** indica «Usa la tua chiave API di Mistral». Le chiavi API non hanno limiti di utilizzo, quindi il lavoro in background non si interrompe per questo. Vedi [Modello](model.md).

## Rimuovi Mistral

Nella pagina di configurazione, sotto La tua IA, premi **Rimuovi** accanto a Mistral in **Chiavi**. La chiave viene eliminata dalla tua Machine. Se Mistral era il modello principale, subentra un altro modello collegato. Per annullare la chiave, eliminala nella console di Mistral.
