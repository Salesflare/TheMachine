---
title: Riepilogo settimanale
area: weekly
summary: Una volta alla settimana, un breve riepilogo della tua settimana: cosa richiede il tuo intervento e cosa ti aspetta. Attivo per impostazione predefinita.
covers: weekly-recap
code: assistant.py, machine/app/recap_week.py, machine/app/recap_settings.py, config.example.json
order: 1
translated: ef5cc184e6ef7bd7
---
## Cosa include

Un breve messaggio, da leggere in 20 secondi:

- Una riga su com’è andata la settimana: quante attività hai completato o se è stata tranquilla, intensa o la tua prima settimana. Se sei stato via per una settimana, indica quante attività possono aspettare e quante no. Se una fonte si è interrotta, indica da quando non arrivano più novità.
- **Serve il tuo intervento**: al massimo tre cose. Prima una fonte a cui accedere di nuovo, poi le promesse fatte e le scadenze, infine ciò che gli altri ti devono e ciò che è pronto per la tua approvazione. Se gli obiettivi sono attivi, a volte mostra anche un obiettivo molto importante che non ha ricevuto attività per 3 settimane.
- **La prossima settimana**: al massimo tre cose. Prima quelle con un’attività o una data, poi gli incontri con altre persone.

Una settimana tranquilla si riassume in due righe.

## La settimana completa

Tocca **Vedi tutta la settimana** o la notifica per aprire La tua settimana nella dashboard. Oltre a ciò che trovi nel messaggio, vedrai:

- Cos’altro richiede il tuo intervento e cos’altro ti aspetta la prossima settimana.
- I progetti che si sono fatti più intensi e le nuove persone di cui conosci il nome.
- **Ti è ancora utile?**: una fonte molto attiva che non ha generato attività (**Smetti di controllare** o **Continua a controllare**) e un’attività che hai posticipato più di una volta (**Non serve**, **Fallo** o **Tieni**). Non cambia nulla finché non fai una scelta. **Annulla** riattiva il controllo di una fonte.
- Per il team di The Machine: apprendimenti da condividere, se ce ne sono in attesa. Vedi [Condividere gli apprendimenti con il team](share-learnings.md).

Se smetti di controllare il mittente di un sistema di posta, le sue notifiche di consegna non compariranno nella Posta in arrivo né tra le attività. La tua Machine continuerà comunque a rilevare gli [indirizzi che restituiscono messaggi non recapitati](people.md#bounced), così i ricontatti potranno usare un indirizzo funzionante.

## Quando e dove

Una volta alla settimana, di venerdì dopo le 16:00 nel tuo fuso orario, per impostazione predefinita, e mai il giorno in cui configuri The Machine. La ricevi su [Telegram](telegram.md) oppure come notifica intitolata “La tua settimana” dall’[app per telefono](phone-app.md) e dall’app dashboard. Se hai disattivato il testo delle notifiche, la notifica ti avvisa soltanto che la tua settimana è disponibile.

La tua Machine registra quali tipi di righe apri per quattro settimane, per mettere in cima quelle più utili. I conteggi restano sulla tua Machine e non indicano di quale riga si trattava.

## Disattivarlo

È attivo per impostazione predefinita. Disattivalo in Impostazioni › Notifiche con l’interruttore **Riepilogo settimanale**. Se lo hai disattivato, rimane disattivato. Sul tuo computer puoi anche impostare `weekly_recap` in config.json: `enabled` false con `chosen` true e, facoltativamente, `weekday` (da 1 a 7, il venerdì è 5) e `at` ("16:00"). Consulta la [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
