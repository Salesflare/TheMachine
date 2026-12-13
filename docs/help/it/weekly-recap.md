---
title: Riepilogo settimanale
area: weekly
summary: Una volta a settimana, scopri come è andata alla tua Machine: attività, promesse, persone e progetti, e cosa ha notato. Attivo per impostazione predefinita.
covers: weekly-recap
code: assistant.py, machine/app/recap_settings.py, config.example.json
order: 1
translated: f8f5e9c29dbbae14
---
## Cosa include

- Richiede il tuo intervento: promesse in ritardo fatte a te e promesse che hai fatto tu, in ritardo o in scadenza nelle prossime due settimane. Se gli obiettivi sono attivi, include anche un obiettivo molto importante senza attività da 3 settimane, al massimo una volta ogni due settimane e lo stesso obiettivo al massimo una volta ogni sei settimane.
- La prossima settimana: le tue riunioni, con un link quando la preparazione è pronta, le attività in scadenza e le promesse che altre persone hanno fatto per allora.
- Cosa è cambiato: quante attività sono valse la pena rispetto alla settimana precedente, quante volte **Fallo** è stata la scelta giusta al primo tentativo, cosa ha modificato nel tuo modo di scrivere e nei suoi filtri e quante bozze sono state inviate così come scritte.
- Per il team di The Machine: apprendimenti da condividere, se ce ne sono in attesa. Vedi [Condividere gli apprendimenti con il team](share-learnings.md).
- Persone e progetti: i progetti in crescita o in calo, le nuove persone e chi non si fa più sentire.
- Dietro le quinte: quanti segnali ha controllato questa settimana e quanti sono ancora in attesa.
- Su [Telegram](telegram.md), ricevi una scelta per messaggio: una fonte molto attiva senza risultati (**Smetti di controllare** o **Continua a controllare**) e un’attività posticipata più di una volta (**Non serve**, **Fallo** o **Tieni**). Non cambia nulla finché non tocchi.

## Quando e dove

Una volta a settimana, per impostazione predefinita il venerdì dopo le 16:00 nel tuo fuso orario. La ricevi su [Telegram](telegram.md) oppure come notifica intitolata «La tua settimana» dall’[app per telefono](phone-app.md) e dall’app dashboard. La ricevi anche via email quando l’email è attiva per **Riepilogo del mattino** in Impostazioni › Notifiche. Con [Attenta](security-levels.md), o se **Testo nelle notifiche** è disattivato, non viene inviata via email.

## Disattivarla

È attiva per impostazione predefinita. Disattivala in Impostazioni › Notifiche con l’interruttore **Riepilogo settimanale**. Se l’hai disattivata, resta disattivata. Sul tuo computer puoi anche impostare `weekly_recap` in config.json: `enabled` false con `chosen` true e, facoltativamente, `weekday` (da 1 a 7, il venerdì è 5) e `at` ("16:00"). Consulta la [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
