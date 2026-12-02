---
title: Contatta l’assistenza
area: troubleshooting
summary: Segnala un bug dalla dashboard, scrivici oppure permetti al nostro team di controllare la tua Machine per un giorno.
covers: support-bundle, support-access
code: support.py, cli.py, dashboard.html, fleet.py
site: Report a problem
order: 9
translated: 7b7407ccd97daf31
---
## Scrivici

Scrivi a support@themachine.computer. Ti risponde una persona.

Se hai una Machine ospitata, nel piè di pagina della dashboard trovi «Something's wrong?», che apre il modulo **Segnala un problema** del tuo account.

## Segnala un bug

Apri **Aiuto**, poi **Segnala un bug**. Anche i messaggi di errore hanno un pulsante **Segnala un bug**.

1. Descrivi il problema.
2. Se può essere utile, aggiungi uno screenshot: fai **Fai uno screenshot** della dashboard oppure **Allega un’immagine**.
3. Se puoi, lascia attiva l’opzione **Includi un report per il supporto**. Aggiunge versioni, controlli ed errori recenti, senza messaggi, chiavi o indirizzi, e permette al nostro team di leggere i log e le impostazioni della tua Machine per 24 ore. Scopri di più in [Accesso per il supporto](get-support.md#support-access). Se non la selezioni, verranno inviati solo il testo che hai scritto e lo screenshot.
4. Tocca **Invia**. Il modulo si chiude subito e il report per il supporto viene inviato automaticamente.

Da lì ci pensiamo noi. Una Machine self-hosted può inviare una segnalazione quando è connessa al Network; altrimenti, scrivici.

Oppure, dì semplicemente alla tua Machine in chat che c’è un problema. Aprirà **Segnala un bug** per te, con le tue parole e un breve riepilogo già compilati. Non viene inviato nulla finché non tocchi **Invia**.

Quando correggiamo un bug che hai segnalato e la tua Machine applica la correzione, ti avvisiamo una sola volta: con una breve nota sulla dashboard e una breve email. Una Machine self-hosted riceve la notifica quando è connessa al Network.

La nota ti chiede se ora funziona davvero. Tocca **Ora funziona** oppure **Non ancora a posto** per descrivere cosa non va ancora. Se può essere utile, puoi aggiungere un’immagine. La segnalazione ci arriva come nuova segnalazione, collegata alla prima. **×** chiude la nota senza inviare una risposta.

La tua Machine è offline o hai inviato molte segnalazioni di seguito? La segnalazione non va persa. La tua Machine la conserva e la invia automaticamente più tardi. Nel frattempo, la trovi in **In attesa di invio**.

## Accesso per il supporto

Il nostro team può controllare la tua Machine, ma solo se glielo permetti. Quando segnali un bug con **Includi un report per il supporto** attivo, l’accesso si attiva quando tocchi **Invia**. Se usi il tuo computer, la tua Machine deve essere [collegata al tuo account](friends.md).

- Solo lettura: log, impostazioni, versioni, modalità di sincronizzazione di ogni connessione ed errori recenti, ripuliti come nel report per il supporto. Mai i tuoi messaggi, le tue chiavi o password, né i nomi dei tuoi contatti.
- L’accesso si attiva solo dopo la conferma del tuo account e si disattiva subito dalla tua Machine. Scade automaticamente dopo 24 ore. Mentre è attivo, lo trovi in **Impostazioni**, **Sicurezza**: tocca **Disattiva** per terminare l’accesso subito.
- Ogni accesso è elencato in **Impostazioni**, **Movimenti**, con la data e l’ora. Scopri di più in [Movimenti](activity.md).

## Dal tuo computer

Esegui `assistant support-bundle`. Salva un file con le versioni, i controlli di `assistant doctor`, i log recenti e le tue impostazioni, senza chiavi, token, password o indirizzi. Esaminalo e poi invialo a chi ti sta aiutando.

Per segnalare un bug nell’app open source, apri una segnalazione su [GitHub](https://github.com/Salesflare/TheMachine/issues), usando solo dati inventati.
