---
title: Contatta l’assistenza
area: troubleshooting
summary: Segnala un bug dalla dashboard, scrivici oppure fai controllare la tua Machine dal nostro team per un giorno.
covers: support-bundle, support-access
code: machine/setup/support.py, cli.py, dashboard.html, machine/fleet/core.py
order: 9
translated: 06b58e830789e37b
---
## Scrivici

Scrivi a support@themachine.computer. Ti risponderà una persona.

## Segnala un bug

Apri **Aiuto**, poi **Segnala un bug**. Anche un messaggio di errore include il pulsante **Segnala un bug**.

1. Descrivi il problema.
2. Se può essere utile, aggiungi uno screenshot: **Fai uno screenshot** della dashboard oppure **Allega un’immagine**.
3. Se puoi, lascia attiva l’opzione **Includi un report per il supporto**. Il report include versioni, controlli ed errori recenti, ma non messaggi, chiavi o indirizzi. Inoltre, permette al nostro team di leggere i log e le impostazioni della tua Machine per 24 ore. Scopri di più in [Accesso per l’assistenza](get-support.md#support-access). Se deselezioni l’opzione, ci arriveranno solo il testo che hai scritto e lo screenshot.
4. Tocca **Invia**. Il modulo si chiude subito e il report per il supporto viene inviato automaticamente.

Poi ce ne occupiamo noi. Una Machine self-hosted può inviare un report quando è collegata al Network. Altrimenti, il modulo te lo segnala e **Scrivi un’email** apre un messaggio per contattarci con il testo che hai scritto.

Puoi anche dire alla tua Machine in chat che c’è un problema. Aprirà **Segnala un bug** per te, con le tue parole e un breve riepilogo già inseriti. Non viene inviato nulla finché non tocchi **Invia**.

Quando correggiamo un bug che hai segnalato e la tua Machine applica la correzione, te lo comunichiamo una sola volta: con una breve notifica sulla dashboard e un’email. Una Machine self-hosted riceve la notifica quando è collegata al Network. In quel caso, l’email arriva appena è disponibile la versione con la correzione. Ti spiega come aggiornare subito e se la tua Machine si aggiornerà da sola stanotte. La notifica sulla dashboard compare quando la correzione viene applicata.

La notifica ti chiede se ora funziona davvero. Tocca **Ora funziona** oppure **Non ancora a posto** per dirci cosa non va ancora, aggiungendo un’immagine se può essere utile. La tua risposta ci arriva come nuova segnalazione, collegata alla prima. Tocca **×** per chiudere la notifica senza rispondere.

Se sei offline o invii molte segnalazioni di seguito, non perderai nulla. La tua Machine le conserva e le invia automaticamente più tardi. Nel frattempo, le trovi sotto **In attesa di invio**.

## Accesso per l’assistenza

Il nostro team può controllare la tua Machine, ma solo se lo autorizzi. Quando segnali un bug con **Includi un report per il supporto** attivo, l’accesso si attiva quando premi **Invia**. Sul tuo computer, la tua Machine deve essere [abbinata al tuo account](friends.md).

- Sola lettura: log, impostazioni, versioni, modalità di sincronizzazione di ogni connessione ed errori recenti, ripuliti come nel report per il supporto. Mai i tuoi messaggi, le tue chiavi, le tue password o l’identità dei tuoi contatti.
- L’accesso si attiva solo dopo la conferma del tuo account e viene disattivato subito sulla tua Machine. Scade automaticamente dopo 24 ore. Quando è attivo, lo trovi in **Impostazioni**, **Sicurezza**: tocca **Disattiva** per interromperlo subito.
- Ogni accesso è registrato in Impostazioni, sotto **Movimenti**, con data e ora. Scopri di più in [Movimenti](activity.md).

## Dal tuo computer

Esegui `assistant support-bundle`. Viene salvato un file con le versioni, i controlli di `assistant doctor`, i log recenti e le impostazioni, senza chiavi, token, password o indirizzi. Esaminalo, poi invialo a chi ti sta aiutando.

Per segnalare un bug nell’app open source, apri una segnalazione su [GitHub](https://github.com/Salesflare/TheMachine/issues), usando solo dati inventati.
