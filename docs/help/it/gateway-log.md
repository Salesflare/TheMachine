---
title: Salute della tua Machine
area: connections
summary: Il registro interno della tua Machine, per individuare i problemi. È di sola lettura.
covers: connector:gateway
code: onboarding.py
site: More sources, Remove
translated: fedb39372df30011
---
## Cosa controlla

Il registro interno della tua Machine: esecuzioni non riuscite, passaggi rifiutati, messaggi Telegram non inviati ed errori di The Machine. Un’attività ti avvisa quando serve una correzione.

Può comparire un’attività quando i registri locali confermano che il tuo messaggio nella chat privata del bot Telegram è rimasto senza risposta. La Machine potrebbe essersi fermata prima di inviare una risposta oppure Telegram potrebbe non essere riuscito a recapitarla. L’attività indica la data e l’ora del tuo messaggio. Apri la chat e rispondi al messaggio originale. Il testo della richiesta non viene incluso nella verifica.

Finché una risposta può ancora essere inviata di nuovo o non è certo che sia stata recapitata, l’avviso resta in Salute della tua Machine. Se in seguito viene confermato l’invio di una risposta, l’attività si chiude da sola.

Sul tuo computer, Salute della tua Machine può anche mostrarti **Completa l’installazione dell’ultimo aggiornamento**: una parte dell’aggiornamento richiede un breve riavvio notturno e per alcune notti non è stato possibile farlo. Chiedilo nella sua chat e The Machine completerà l’operazione. L’attività si chiude da sola una volta installata quella parte.

Se l’aggiornamento notturno non riesce o la tua Machine non è aggiornata da più di una settimana (il computer è spento o in sospensione ogni notte, qualcosa viene eseguito ogni notte oppure l’aggiornamento è disattivato), ricevi un’attività, **L’aggiornamento richiede una verifica**, con il motivo. Si chiude da sola una volta installato l’aggiornamento.

La maggior parte degli aggiornamenti non riusciti non richiede il tuo intervento: il tentativo viene ripetuto la notte successiva. Se puoi fare qualcosa, per esempio aggiornare Node.js o riavviare il computer, l’attività te lo segnala. Puoi anche chiedere nella sua chat e The Machine farà una verifica.

## Correzioni messe da parte da un aggiornamento

Quando The Machine si aggiorna e una delle sue correzioni non è più compatibile con la nuova versione, l’aggiornamento la mette da parte e procede, così la tua Machine non resta mai con una versione vecchia. Un’attività, **Rifai una correzione messa da parte dall’aggiornamento**, indica di quale correzione si tratta.

Con **Rifai**, la tua Machine ricrea la correzione nella nuova versione, come per qualsiasi sua correzione: vedi la modifica e tocchi **Unisci la correzione**. Una volta unita, la vecchia copia viene eliminata. In alternativa, chiudi l’attività.

## File tuoi conservati da un aggiornamento

Se una nuova versione include un file con lo stesso nome di uno che hai aggiunto tu, l’aggiornamento rinomina il tuo file invece di sovrascriverlo e procede. Un’attività indica quanti file ha conservato ed elenca per ciascuno il vecchio e il nuovo nome. Chiudila dopo averli controllati.

## Cosa può fare

Controlla i registri locali. Non invia di nuovo i messaggi.

## Collegarlo

- Su una Machine ospitata, lo trovi nella pagina di configurazione, sotto **Altre fonti**, con il nome Salute della tua Machine. Ce n’è uno per ogni Machine.
- Sul tuo computer: **Connessioni**, **Altro**, Salute della tua Machine. Oppure esegui `assistant connect gateway`.

## Rimuoverlo

- Nella dashboard: **Connessioni**, aprilo, poi **Dettagli** e **Disconnetti**.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Salute della tua Machine nella pagina di configurazione.

Non c’è niente da disinstallare altrove.
