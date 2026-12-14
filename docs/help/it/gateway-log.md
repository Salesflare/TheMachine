---
title: Salute della Machine
area: connections
summary: Il registro della tua Machine, che le permette di individuare i problemi. È in sola lettura.
covers: connector:gateway
code: onboarding.py
site: More sources, Remove
translated: b4accfe20895b234
---
## Cosa legge

Il registro della tua Machine: esecuzioni non riuscite, passaggi rifiutati, messaggi Telegram non inviati ed errori della Machine. Un’attività ti avvisa quando c’è qualcosa da correggere.

Può comparire un’attività quando i dati locali confermano che il tuo messaggio nella chat privata del bot Telegram è rimasto senza risposta. La Machine potrebbe essersi fermata prima di inviare una risposta oppure Telegram potrebbe non essere riuscito a recapitarla. L’attività indica la data e l’ora in cui hai scritto. Apri la chat e rispondi al tuo messaggio originale. Il testo della richiesta non viene incluso nella verifica.

Finché è ancora possibile riprovare a inviare una risposta o non è certo che sia stata recapitata, l’avviso resta in Salute della Machine. Se in seguito la risposta risulta recapitata, l’attività si chiude da sola.

Sul tuo computer, Salute della Machine può anche mostrarti **Completa l’installazione dell’ultimo aggiornamento**: una parte dell’aggiornamento richiede un breve riavvio notturno, ma per alcune notti non è stato possibile farlo. Chiedilo nella chat e The Machine completerà l’operazione. L’attività si chiude da sola quando la parte è installata.

Se l’aggiornamento notturno non riesce oppure la tua Machine non è aggiornata da oltre una settimana (il computer è spento o in sospensione ogni notte, ogni notte è in esecuzione qualcosa oppure l’aggiornamento è disattivato), ricevi un’attività, **L’aggiornamento richiede una verifica**, con il motivo. La tua versione continua a funzionare. Chiedilo nella chat e The Machine verificherà il problema. L’attività si chiude da sola quando l’aggiornamento è installato.

## Correzioni messe da parte da un aggiornamento

Quando The Machine si aggiorna e una delle sue correzioni non è più compatibile con la nuova versione, l’aggiornamento la mette da parte e prosegue, così la tua Machine non resta mai su una versione precedente. Un’attività, **Rifai una correzione messa da parte dall’aggiornamento**, indica di quale correzione si tratta.

Con **Rifai**, la tua Machine la ricrea nella nuova versione, come per qualsiasi correzione che apporta: puoi vedere le modifiche e toccare **Unisci correzione**. Una volta unita, la copia precedente viene eliminata. Oppure chiudi l’attività.

## I tuoi file conservati durante un aggiornamento

Quando una nuova versione include un file con lo stesso nome di uno che hai aggiunto, l’aggiornamento rinomina il tuo file invece di sovrascriverlo e prosegue. Un’attività indica quanti file sono stati conservati e mostra per ciascuno il vecchio e il nuovo nome. Chiudila dopo averli controllati.

## Cosa può fare

Controlla i dati locali. Non invia di nuovo i messaggi.

## Connettila

- Su una Machine ospitata, la trovi nella pagina di configurazione, in **Altre fonti**, come Salute della Machine. Una per ogni Machine.
- Sul tuo computer: **Connessioni**, **Altro**, Salute della Machine. Oppure esegui `assistant connect gateway`.

## Rimuovila

- Nella dashboard: **Connessioni**, aprila, tocca **Dettagli**, poi **Disconnetti**.
- Su una Machine ospitata, puoi anche toccare **Rimuovi** accanto a Salute della Machine nella pagina di configurazione.

Non serve disinstallarla altrove.
