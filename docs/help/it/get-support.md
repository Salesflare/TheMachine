---
title: Contatta l’assistenza
area: troubleshooting
summary: Segnala un bug dalla dashboard, scrivici o consenti al nostro team di esaminare la tua Machine per un giorno.
covers: support-bundle, support-access
code: support.py, cli.py, dashboard.html, machine/fleet/core.py
order: 9
translated: 8cb27bcdaf480788
---
## Scrivici

Scrivi a support@themachine.computer. Ti risponderà una persona.

## Segnala un bug

Apri **Aiuto**, poi **Segnala un bug**. Anche un messaggio di errore include il pulsante **Segnala un bug**.

1. Spiega che cosa non ha funzionato.
2. Aggiungi uno screenshot, se può essere utile: **Fai uno screenshot** della dashboard oppure **Allega un’immagine**.
3. Se puoi, lascia attiva l’opzione **Includi un report per il supporto**. Aggiunge versioni, controlli ed errori recenti, senza messaggi, chiavi o indirizzi, e consente al nostro team di leggere i log e le impostazioni della tua Machine per 24 ore. Vedi [Accesso per il supporto](get-support.md#support-access). Se deselezioni l’opzione, ci arriveranno solo quello che hai scritto e lo screenshot.
4. Tocca **Invia**. Il modulo si chiude subito e il report per il supporto viene inviato automaticamente.

Al resto pensiamo noi. Una Machine self-hosted può inviare una segnalazione quando è connessa alla Network. Altrimenti, scrivici.

Oppure scrivi alla tua Machine in chat che c’è qualcosa che non va. Aprirà **Segnala un bug** per te, con le tue parole e un breve riepilogo già inseriti. Non viene inviato nulla finché non tocchi **Invia**.

Quando correggiamo un bug che hai segnalato e la tua Machine applica la correzione, ti avvisiamo una sola volta: con una breve nota sulla dashboard e un’email. Una Machine self-hosted riceve l’avviso quando è connessa alla Network. In quel caso, l’email arriva non appena è disponibile la versione con la correzione, e ti spiega come aggiornare subito e se la tua Machine si aggiornerà da sola stanotte. La nota sulla dashboard appare quando la tua Machine applica la correzione.

La nota ti chiede se ora funziona davvero. Tocca **Ora funziona** oppure **Non ancora a posto** per dirci che cosa non va, aggiungendo un’immagine se può essere utile. La risposta ci arriva come una nuova segnalazione, collegata alla prima. **×** chiude la nota senza inviare una risposta.

Se la tua Machine è offline o invii molte segnalazioni di seguito, la segnalazione non va persa. La tua Machine la conserva e la invia automaticamente più tardi. Nel frattempo, la trovi in **In attesa di invio**.

## Accesso per il supporto

Il nostro team può esaminare la tua Machine, ma solo se lo autorizzi. Quando segnali un bug con **Includi un report per il supporto** attivo, l’accesso si attiva quando tocchi **Invia**. Sul tuo computer, la tua Machine deve essere [collegata al tuo account](friends.md).

- Solo lettura: log, impostazioni, versioni, modalità di sincronizzazione di ogni connessione ed errori recenti, ripuliti come nel report per il supporto. Mai i tuoi messaggi, le tue chiavi, le tue password o l’identità dei tuoi contatti.
- L’accesso si attiva solo dopo la conferma del tuo account e si disattiva subito dalla tua Machine. Scade automaticamente dopo 24 ore. Mentre è attivo, lo trovi in **Impostazioni**, **Sicurezza**. Tocca **Disattiva** per terminarlo subito.
- Ogni accesso è elencato in **Impostazioni**, **Movimenti**, con data e ora. Vedi [Movimenti](activity.md).

## Dal tuo computer

Esegui `assistant support-bundle`. Salva un file con le versioni, i controlli di `assistant doctor`, i log recenti e le tue impostazioni, senza chiavi, token, password o indirizzi. Esaminalo, poi invialo a chi ti aiuta.

Per segnalare un bug nell’app open source, apri una segnalazione su [GitHub](https://github.com/Salesflare/TheMachine/issues), usando solo dati inventati.
