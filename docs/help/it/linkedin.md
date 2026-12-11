---
title: LinkedIn
area: connections
summary: I tuoi messaggi LinkedIn, letti nel browser della tua Machine, dove hai effettuato l’accesso. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 3584d889370abf25
---
## Cosa legge

I tuoi messaggi LinkedIn. La tua Machine li legge nel proprio browser, dove hai effettuato l’accesso, ogni tanto durante le ore di veglia. Non segna nulla come letto. Sono incluse anche le conversazioni archiviate e le richieste di messaggi; lo spam viene escluso.

In [Posta in arrivo](inbox.md), **Visualizzato** indica l’ultimo messaggio che LinkedIn segnala come letto. La Machine usa solo le conferme che LinkedIn le fornisce durante la normale sincronizzazione. Se LinkedIn non condivide una conferma, l’indicatore **Visualizzato** non appare.

## Ruoli e aziende

La tua Machine aggiorna anche i ruoli e le aziende dei tuoi contatti LinkedIn già presenti nel tuo Graph, partendo dall’elenco Connessioni. Non apre i loro profili e non aggiunge nuove persone. Quando cambia il ruolo o l’azienda di una persona, lo trovi nella sua cronologia, per esempio: «Ora Head of Sales presso Acme, prima Sales Lead presso Acme».

Il ruolo viene ricavato dal titolo del profilo, per esempio «Head of Sales presso Acme» o «VP Sales and Strategy», mai da uno slogan. La persona viene individuata tramite il link al suo profilo oppure per nome e azienda. Se non c’è un’azienda con cui confrontare i dati, basta che nel tuo Graph ci sia una sola persona con quel nome completo. Nella cronologia è indicato anche da quando siete collegati.

La lettura è molto lenta: una pagina alla volta, a distanza di alcuni minuti, per qualche decina di pagine al giorno e solo di giorno. Per circa 3.000 contatti servono all’incirca quattro giorni. Se LinkedIn oppone resistenza, la lettura si interrompe fino al giorno successivo.

## Cosa può inviare

Una risposta in [Posta in arrivo](inbox.md) quando premi **Invia**, oppure un messaggio che approvi in un’attività. Le risposte dalla Posta in arrivo vengono inviate in ordine usando il browser della tua Machine, dove hai effettuato l’accesso. Se LinkedIn non conferma una risposta, la tua Machine controlla che sia stata inviata senza inviarla di nuovo.

Il messaggio di benvenuto LinkedIn qui sotto segue la propria programmazione dopo che ne approvi i testi.

LinkedIn non offre un modo ufficiale per farlo. Leggere i messaggi e inviare ogni tanto un messaggio che hai approvato difficilmente causerà problemi; l’invio in massa o automatico può far bloccare un account.

## Messaggio di benvenuto LinkedIn

Non è ancora disponibile su tutte le Machine. Invia un messaggio di benvenuto alle persone aggiunte da un tuo contatto, come una procedura di registrazione su Zapier: prima una richiesta di collegamento con una nota, poi un messaggio 2 ore dopo che viene accettata e un altro 3 giorni dopo.

1. Nella scheda LinkedIn in **Connessioni**, premi **Configura**.
2. Scrivi la nota e i due messaggi. Inserisci first_name tra parentesi graffe nel punto in cui va il nome della persona. Non viene modificato nient’altro.
3. Scegli quanti inviti inviare al giorno e la chiave che aggiunge persone (**Impostazioni**, **App**, **Aggiungi una chiave**, con Read & edit).
4. Premi **Approva e attiva**.

Da quel momento, la tua Machine invia i messaggi automaticamente durante il tuo orario di lavoro. Salta le persone con cui sei già collegato o a cui hai già inviato un invito, e interrompe i messaggi a una persona se ti scrive o se il suo profilo mostra un altro nome. Ogni invito e messaggio compare in Attività.

Se modifichi un testo, l’invio viene messo in pausa finché non lo approvi di nuovo. Anche l’opzione Careful mette in pausa l’invio, così come la disconnessione della tua Machine da LinkedIn o una richiesta di controllo di sicurezza: nella scheda trovi il motivo. Nella scheda trovi anche **Metti in pausa** e **Ferma**.

La chiave avvia la procedura per una persona con lo strumento `start_linkedin_welcome`, fornendo il suo `name` e `linkedin_url`.

## Collega LinkedIn

1. Nella dashboard, apri **Connessioni**, poi **Chat**, e scegli LinkedIn.
2. Scegli **Lavoro** (con la relativa azienda) o **Personale**, poi premi **Collega**.
3. Premi **Accedi a LinkedIn** e accedi nel browser della tua Machine. La connessione viene stabilita automaticamente quando hai effettuato l’accesso.

Se usi una Machine ospitata, puoi anche andare alla pagina di configurazione su app.themachine.computer/setup: apri **Altre fonti**, scegli LinkedIn, accedi quando richiesto e poi premi **Collega**. Sul tuo computer, `assistant connect linkedin` fa la stessa cosa da terminale.

Un secondo account LinkedIn avrà un browser dedicato. Se LinkedIn disconnette la tua Machine, consulta [Disconnessione da un sito](signed-out.md).

## Se LinkedIn chiede un codice

La prima volta che la tua Machine accede, LinkedIn spesso invia un codice via email. Inseriscilo nella finestra di accesso, sotto **Codice**, e premi **Accedi**. La pagina resta aperta mentre inserisci il codice.

Se LinkedIn torna alla schermata iniziale o non succede nulla per due minuti, aspetta un minuto e premi **Riprova**. Se LinkedIn mostra un controllo per verificare che non sei un robot, completalo nel browser della tua Machine.

## Rimuovi LinkedIn

- Nella dashboard: apri **Connessioni**, seleziona LinkedIn, poi **Dettagli** e **Disconnetti**. La lettura si interrompe, ma i dati già importati restano.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto a LinkedIn nella pagina di configurazione.

## Disconnetti LinkedIn

In LinkedIn, apri Impostazioni, Accesso e sicurezza, Dove hai effettuato l’accesso, quindi disconnetti la sessione del browser della tua Machine.
