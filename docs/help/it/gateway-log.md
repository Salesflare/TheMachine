---
title: Stato della Machine
area: connections
summary: Il registro della tua Machine, per individuare i suoi problemi. È solo in lettura.
covers: connector:gateway
code: onboarding.py
site: More sources, Remove
translated: c75c98082e880fb9
---
## Cosa controlla

Il registro della tua Machine: esecuzioni non riuscite, passaggi rifiutati, messaggi Telegram non inviati ed errori della Machine stessa. Un’attività ti avvisa quando c’è qualcosa da sistemare.

Un’attività può comparire quando i registri locali confermano che il tuo messaggio nella chat privata del bot Telegram è rimasto senza risposta. La Machine potrebbe essersi fermata prima di inviare una risposta, oppure Telegram potrebbe non essere riuscito a recapitarla. L’attività indica la data e l’ora in cui hai scritto. Apri la chat e rispondi al tuo messaggio originale. Il testo della richiesta non viene incluso nel controllo.

Finché una risposta può ancora essere inviata di nuovo o non si sa con certezza se è stata recapitata, l’avviso resta nello Stato della Machine. Se in seguito la risposta risulta recapitata, l’attività si chiude da sola.

Sul tuo computer, lo Stato della Machine può anche mostrarti **Completa l’installazione dell’ultimo aggiornamento**: una parte dell’aggiornamento richiede un breve riavvio notturno, ma per alcune notti non è stato possibile eseguirlo. Chiedilo nella chat della Machine e The Machine completerà l’operazione. L’attività si chiude da sola quando la parte è installata.

## Correzioni accantonate da un aggiornamento

Quando The Machine si aggiorna e una delle sue correzioni non è più compatibile con la nuova versione, l’aggiornamento la accantona e prosegue, così la tua Machine non resta mai su una versione precedente. Un’attività, **Rifai una correzione messa da parte dall’aggiornamento**, indica di quale correzione si tratta.

Con **Rifai**, la tua Machine ricrea la correzione sulla nuova versione, come per qualsiasi correzione creata da lei: vedi la modifica e tocchi **Unisci correzione**. Una volta unita, la vecchia copia viene eliminata. Puoi anche chiudere l’attività.

## I tuoi file conservati da un aggiornamento

Quando una nuova versione include un file con lo stesso nome di uno che hai aggiunto tu, l’aggiornamento rinomina il tuo file invece di sovrascriverlo e prosegue. Un’attività indica quanti file sono stati conservati e mostra per ciascuno il vecchio e il nuovo nome. Chiudila dopo averli controllati.

## Cosa può fare

Controlla i registri locali. Non invia di nuovo i messaggi.

## Collegala

- Su una Machine ospitata, la trovi nella pagina di configurazione, sotto **Altre fonti**, con il nome Stato della Machine. Una per ogni Machine.
- Sul tuo computer: **Connessioni**, **Altro**, Stato della Machine. Oppure esegui `assistant connect gateway`.

## Rimuovila

- Nella dashboard: **Connessioni**, aprila, poi **Dettagli** e **Disconnetti**.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto alla voce nella pagina di configurazione.

Non c’è nulla da disinstallare altrove.
