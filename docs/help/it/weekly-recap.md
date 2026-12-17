---
title: Riepilogo settimanale
area: weekly
summary: Una volta a settimana, scopri com’è andata alla tua Machine: attività, promesse, persone e progetti, e cosa ha notato. Attivo per impostazione predefinita.
covers: weekly-recap
code: assistant.py, machine/app/recap_settings.py, config.example.json
order: 1
translated: fc1426c5d6d0ef50
---
## Cosa include

- Richiede il tuo intervento: promesse in ritardo fatte a te e le tue promesse in ritardo o in scadenza nelle prossime due settimane. Se Obiettivi è attivo, include anche un obiettivo molto importante senza attività nelle prossime 3 settimane, al massimo una volta ogni due settimane e non più di una volta ogni sei per lo stesso obiettivo.
- La prossima settimana: le tue riunioni (con un link quando la preparazione è pronta), le attività in scadenza e le promesse fatte da altre persone per la settimana successiva.
- Cosa è cambiato: quante attività sono state utili rispetto alla settimana precedente, quante volte **Fallo** è stata la scelta giusta al primo tentativo, cosa ha modificato nel tuo modo di scrivere e nei suoi filtri, e quante bozze sono state inviate senza modifiche.
- Per il team di The Machine: apprendimenti da condividere, se ce ne sono in attesa. Vedi [Condividere gli apprendimenti con il team](share-learnings.md).
- Persone e progetti: i progetti che prendono o perdono slancio, chi è nuovo e chi non si fa più sentire.
- Dietro le quinte: quanti segnali ha controllato questa settimana e quanti sono ancora in attesa.
- Su [Telegram](telegram.md), ricevi le scelte da fare, ciascuna in un messaggio separato: una fonte molto attiva senza risultati (**Smetti di controllare** o **Continua a controllare**) e un’attività posticipata più di una volta (**Non serve**, **Fallo** o **Tieni**). Non cambia nulla finché non tocchi una scelta.

Se smetti di controllare il mittente di un sistema di posta, i suoi rapporti di consegna non compariranno nella Posta in arrivo né tra le attività. La tua Machine continua comunque a rilevare gli [indirizzi email non recapitabili](people.md#bounced), così potrai usare un indirizzo funzionante per i follow-up.

## Quando e dove

Per impostazione predefinita, una volta a settimana, il venerdì dopo le 16:00 nel tuo fuso orario. Arriva su [Telegram](telegram.md) oppure come notifica intitolata "La tua settimana" dall’[app per il telefono](phone-app.md) e dall’app della dashboard. Arriva anche via email se l’email è attiva per **Riepilogo del mattino** in Impostazioni › Notifiche. Con il livello [prudente](security-levels.md), o se **Testo nelle notifiche** è disattivato, non arriva via email.

## Disattivarlo

È attivo per impostazione predefinita. Per disattivarlo, vai in Impostazioni › Notifiche e disattiva **Riepilogo settimanale**. Se lo avevi già disattivato, resta disattivato. Sul tuo computer puoi anche impostare `weekly_recap` in config.json: `enabled` false con `chosen` true e, facoltativamente, `weekday` (da 1 a 7, il venerdì è 5) e `at` ("16:00"). Vedi la [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
