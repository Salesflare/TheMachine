---
title: Contatta l’assistenza
area: troubleshooting
summary: Segnala un bug dalla dashboard, scrivici o lascia che il nostro team dia un’occhiata alla tua Machine per un giorno.
covers: support-bundle, support-access
code: support.py, cli.py, dashboard.html, fleet.py
site: Report a problem
order: 9
translated: f1bd4eb2de1b8794
---
## Scrivici

Scrivi a support@themachine.computer. Ti risponderà una persona.

Se la tua Machine è ospitata, nel piè di pagina della dashboard trovi «Qualcosa non va?», che apre il modulo **Segnala un problema** del tuo account.

## Segnala un bug

Apri **Aiuto**, poi **Segnala un bug**. Anche un messaggio di errore include il pulsante **Segnala un bug**.

1. Descrivi il problema.
2. Se può essere utile, aggiungi uno screenshot: **Fai uno screenshot** della dashboard oppure **Allega un’immagine**.
3. Se puoi, lascia attiva l’opzione **Includi un report per il supporto**. Il report include versioni, controlli ed errori recenti, ma non messaggi, chiavi o indirizzi. Inoltre, permette al nostro team di leggere i log e le impostazioni della tua Machine per 24 ore. Scopri di più in [Accesso per il supporto](get-support.md#support-access). Se non selezioni l’opzione, ci invii solo quello che hai scritto e lo screenshot.
4. Tocca **Invia**. Il modulo si chiude subito e il report per il supporto viene inviato automaticamente.

Poi ce ne occupiamo noi. Una Machine installata in autonomia può inviare un report quando è sulla Network. Altrimenti, scrivici.

Puoi anche dire alla tua Machine in chat che c’è un problema. Aprirà il modulo **Segnala un bug** per te, con le tue parole e un breve riepilogo già inseriti. Non viene inviato nulla finché non tocchi **Invia**.

Quando correggiamo un bug che hai segnalato e la tua Machine applica la correzione, te lo comunichiamo una sola volta: con un breve messaggio sulla dashboard e un’email. Una Machine installata in autonomia riceve la notifica quando è sulla Network. In quel caso, l’email arriva non appena è disponibile la versione con la correzione. Ti spiega come aggiornare subito e se la tua Machine si aggiornerà automaticamente stanotte. Il messaggio sulla dashboard compare quando la correzione viene applicata.

Il messaggio ti chiede se ora funziona davvero. Tocca **Ora funziona** oppure **Non ancora a posto** per dirci cosa non va ancora, aggiungendo un’immagine se può essere utile. La segnalazione ci arriva come nuovo report, collegato a quello iniziale. Tocca **×** per chiudere il messaggio senza rispondere.

Se sei offline o invii più segnalazioni di seguito, non perdi il report. La tua Machine lo conserva e lo invia automaticamente più tardi. Nel frattempo, lo trovi in **In attesa di invio**.

## Accesso per il supporto

Il nostro team può controllare la tua Machine per te, ma solo se lo autorizzi. Quando segnali un bug con **Includi un report per il supporto** attivo, l’accesso si attiva quando tocchi **Invia**. Se usi il tuo computer, la tua Machine deve essere [associata al tuo account](friends.md).

- Sola lettura: log, impostazioni, versioni, modalità di sincronizzazione di ogni connessione ed errori recenti, ripuliti come nel report per il supporto. Mai i tuoi messaggi, le tue chiavi, le tue password o i nomi dei tuoi contatti.
- L’accesso si attiva solo dopo la conferma del tuo account e viene disattivato subito sulla tua Machine. Scade automaticamente dopo 24 ore. Mentre è attivo, lo trovi in **Impostazioni**, **Sicurezza**: tocca **Disattiva** per terminare subito l’accesso.
- Ogni accesso viene registrato in **Impostazioni**, **Movimenti**, con data e ora. Scopri di più in [Movimenti](activity.md).

## Dal tuo computer

Esegui `assistant support-bundle`. Verrà salvato un file con le versioni, i controlli di `assistant doctor`, i log recenti e le tue impostazioni, senza chiavi, token, password o indirizzi. Esaminalo, poi invialo a chi ti sta aiutando.

Per segnalare un bug nell’app open source, apri una segnalazione su [GitHub](https://github.com/Salesflare/TheMachine/issues) usando solo dati inventati.
