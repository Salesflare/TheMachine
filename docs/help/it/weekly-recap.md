---
title: Riepilogo settimanale
area: weekly
summary: Una volta a settimana, scopri com’è andata alla tua Machine: attività, promesse, persone e progetti, e cosa ha notato. Attivo per impostazione predefinita.
covers: weekly-recap
code: assistant.py, machine/app/recap_settings.py, config.example.json
order: 1
translated: 557e58fdf70c3a2e
---
## Cosa include

- Serve il tuo intervento: promesse che ti hanno fatto e sono in ritardo, e le tue promesse in ritardo o in scadenza nelle prossime due settimane. Se hai attivato gli obiettivi, anche un obiettivo molto importante senza attività da 3 settimane, al massimo una volta ogni due settimane e non più di una volta ogni sei settimane per lo stesso obiettivo.
- La prossima settimana: le tue riunioni (con un link quando la preparazione è pronta), le attività in scadenza e le promesse fatte da altre persone per quella settimana.
- Cosa è cambiato: quante attività sono state utili rispetto alla settimana precedente, quante volte **Fallo** ha dato il risultato giusto al primo tentativo, cosa ha modificato nel modo in cui scrivi e nei suoi filtri, e quante bozze sono state inviate così come scritte.
- Per il team di The Machine: apprendimenti da condividere, se ce ne sono in attesa. Vedi [Condividere gli apprendimenti con il team](share-learnings.md).
- Persone e progetti: i progetti che prendono slancio o rallentano, chi è nuovo e chi non si fa più sentire.
- Dietro le quinte: quanti segnali ha controllato questa settimana e quanti sono ancora in attesa.
- Su [Telegram](telegram.md), ti propone alcune opzioni, ciascuna in un messaggio a sé: una fonte con molta attività ma senza risultati (**Smetti di controllare** o **Continua a controllare**) e un’attività posticipata più di una volta (**Non serve**, **Fallo** o **Tieni**). Non cambia nulla finché non tocchi una delle opzioni.

Se smetti di controllare il mittente di un sistema di posta, le sue notifiche di consegna non compariranno nella Posta in arrivo né tra le attività. La tua Machine continuerà comunque a rilevare gli [indirizzi che restituiscono messaggi non recapitati](people.md#bounced), così i promemoria potranno usare un indirizzo funzionante.

## Quando e dove

Una volta a settimana, per impostazione predefinita il venerdì dopo le 16:00 nel tuo fuso orario. Lo ricevi su [Telegram](telegram.md) oppure come notifica intitolata «La tua settimana» dall’[app per il telefono](phone-app.md) e dall’app della dashboard.

## Disattivarlo

È attivo per impostazione predefinita. Disattivalo in Impostazioni › Notifiche con l’interruttore **Riepilogo settimanale**. Se lo hai disattivato, rimane disattivato. Sul tuo computer puoi anche impostare `weekly_recap` in config.json: `enabled` false con `chosen` true e, facoltativamente, `weekday` (da 1 a 7, il venerdì è 5) e `at` ("16:00"). Consulta la [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
