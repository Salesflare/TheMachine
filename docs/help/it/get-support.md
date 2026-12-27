---
title: Contatta l’assistenza
area: troubleshooting
summary: Segnala un bug dalla dashboard, scrivici o chiedi al nostro team di controllare la tua Machine per un giorno.
covers: support-bundle, support-access
code: machine/setup/support.py, cli.py, dashboard.html, machine/fleet/core.py
order: 9
translated: 3ecee5046f94d791
---
## Scrivici

Scrivi a support@themachine.computer. Ti risponde una persona.

## Segnala un bug

Apri **Aiuto**, poi **Segnala un bug**. Anche un messaggio di errore include il pulsante **Segnala un bug**.

1. Descrivi il problema.
2. Se può essere utile, aggiungi uno screenshot: fai **Fai uno screenshot** della dashboard oppure **Allega un’immagine**.
3. Se puoi, lascia attiva l’opzione **Includi un report per il supporto**. Il report include versioni, controlli ed errori recenti, ma non messaggi, chiavi o indirizzi, e permette al nostro team di leggere i log e le impostazioni della tua Machine per 24 ore. Consulta [Accesso al supporto](get-support.md#support-access). Se non la selezioni, ci invii solo quello che hai scritto e lo screenshot.
4. Tocca **Invia**. Il modulo si chiude subito e il report per il supporto viene inviato automaticamente.

Poi ce ne occupiamo noi. Una Machine self-hosted può inviare un report quando è collegata alla Network; altrimenti, scrivici.

Puoi anche dire alla tua Machine in chat che c’è un problema. Aprirà **Segnala un bug** per te, con le tue parole e un breve riepilogo già inseriti. Non viene inviato nulla finché non tocchi **Invia**.

Quando correggiamo un bug che hai segnalato e la tua Machine applica la correzione, ti avvisiamo una sola volta: con una breve riga sulla dashboard e un breve messaggio email. Una Machine self-hosted ne viene informata quando è collegata alla Network. In quel caso, l’email arriva appena è disponibile la versione con la correzione e spiega come aggiornare subito e se la tua Machine si aggiornerà da sola stanotte. La riga sulla dashboard compare quando la correzione viene applicata.

La riga ti chiede se ora funziona davvero. Tocca **Ora funziona** oppure **Non ancora a posto** per spiegare cosa non va ancora. Se può essere utile, puoi aggiungere un’immagine. La segnalazione ci arriva come nuovo report, collegato al primo. **×** chiude la riga senza inviare una risposta.

Se sei offline o hai inviato molte segnalazioni di seguito, non perdi il report. La tua Machine lo conserva e lo invia automaticamente più tardi. Nel frattempo, appare sotto **In attesa di invio**.

## Accesso al supporto

Il nostro team può controllare la tua Machine per te, ma solo se gli dai il permesso. Quando segnali un bug con **Includi un report per il supporto** attivo, l’accesso viene abilitato quando tocchi **Invia**. Sul tuo computer, la tua Machine deve essere [associata al tuo account](friends.md).

- Sola lettura: log, impostazioni, versioni, modalità di sincronizzazione di ogni connessione ed errori recenti, ripuliti come nel report per il supporto. Mai i tuoi messaggi, le tue chiavi, le tue password o l’identità dei tuoi contatti.
- L’accesso si attiva solo dopo la conferma del tuo account e si disattiva subito sulla tua Machine. Scade automaticamente dopo 24 ore. Quando è attivo, lo vedi in **Impostazioni**, **Sicurezza**: **Disattiva** termina l’accesso subito.
- Ogni accesso è elencato in Impostazioni, **Movimenti**, con data e ora. Consulta [Movimenti](activity.md).

## Dal tuo computer

Esegui `assistant support-bundle`. Salva un file con le versioni, i controlli di `assistant doctor`, i log recenti e le tue impostazioni, senza chiavi, token, password o indirizzi. Esaminalo, poi invialo a chi ti sta aiutando.

Per segnalare un bug nell’app open source, apri una segnalazione su [GitHub](https://github.com/Salesflare/TheMachine/issues), usando solo dati inventati.
