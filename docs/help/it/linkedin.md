---
title: LinkedIn
area: connections
summary: I tuoi messaggi LinkedIn, letti nel browser della tua Machine con la sessione aperta. Le risposte partono solo dopo la tua approvazione.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: f8232df6843b2bc8
---
## Cosa legge

I tuoi messaggi LinkedIn. Li legge di tanto in tanto nel browser della tua Machine, con la sessione aperta a tuo nome, durante le ore in cui sei normalmente attivo. Non segna nulla come letto. Riceve anche le risposte nelle conversazioni archiviate e le richieste di messaggio; lo spam resta escluso.

In [Posta in arrivo](inbox.md), **Visualizzato** indica l’ultimo messaggio che LinkedIn segnala come letto. La Machine usa solo le conferme che LinkedIn le fornisce durante la normale sincronizzazione. Se LinkedIn non condivide una conferma, non appare l’indicatore **Visualizzato**.

## Ruoli e aziende

Mantiene aggiornati anche i ruoli e le aziende dei tuoi contatti LinkedIn già presenti nel tuo Graph, usando la tua lista Connessioni. Non apre i loro profili né aggiunge nuove persone. Quando cambia il ruolo o l’azienda di una persona, lo segnala nella sua cronologia, per esempio: «Ora Head of Sales presso Acme, prima Sales Lead presso Acme».

Il ruolo viene ricavato dal titolo del profilo, per esempio «Head of Sales presso Acme» o «VP Sales and Strategy», mai da uno slogan. La persona viene individuata tramite il link al suo profilo oppure in base al nome e all’azienda. Se non c’è un’azienda da confrontare, basta che nel tuo Graph ci sia una sola persona con quel nome completo. Nella sua pagina trovi anche da quando siete in contatto.

La lettura è molto lenta: una pagina alla volta, a distanza di alcuni minuti, qualche decina di pagine al giorno e solo durante il giorno. Per circa 3.000 contatti servono all’incirca quattro giorni. Se LinkedIn si oppone, la lettura si interrompe fino al giorno successivo.

## Cosa può inviare

Una risposta da [Posta in arrivo](inbox.md) quando premi **Invia**, oppure un messaggio che approvi in un’attività. Le risposte da Posta in arrivo vengono inviate in ordine usando il browser della tua Machine con la sessione aperta. Se LinkedIn non conferma l’invio, la tua Machine verifica che la risposta sia stata inviata senza inviarla di nuovo.

Il messaggio di benvenuto LinkedIn qui sotto segue il suo programma dopo che ne hai approvato i testi.

LinkedIn non offre un modo ufficiale per farlo. La lettura e l’invio occasionale di un messaggio che hai approvato difficilmente causeranno problemi; l’invio massivo o automatico può comportare il blocco dell’account.

## Messaggio di benvenuto LinkedIn

Non è ancora disponibile su tutte le Machine. Dà il benvenuto alle persone aggiunte da un tuo contatto, come una procedura di iscrizione in Zapier: prima invia una richiesta di collegamento con una nota, poi un messaggio 2 ore dopo l’accettazione e un altro 3 giorni dopo.

1. Nella scheda LinkedIn in **Connessioni**, premi **Configura**.
2. Scrivi la nota e i due messaggi. Inserisci `first_name` tra parentesi graffe in uno qualsiasi dei tre campi per aggiungere il nome della persona. Il contatore della nota ne stima la lunghezza usando un nome lungo.
3. Imposta il limite giornaliero di inviti. In **Aggiunge persone**, scegli la chiave che aggiunge persone. Se non hai una chiave Read & edit, segui **Aggiungi una chiave** in **Impostazioni**, **App**.
4. Premi **Approva e attiva**.

Da quel momento invia questi messaggi automaticamente, durante il tuo orario di lavoro. Salta le persone con cui sei già in contatto o a cui hai già inviato un invito e interrompe l’invio a una persona se ti scrive o se il nome sul suo profilo è cambiato. Ogni invito e messaggio appare in Attività.

Se modifichi un testo, l’invio viene messo in pausa finché non lo approvi di nuovo. Si mette in pausa anche se fai attenzione, se LinkedIn disconnette la tua Machine o se chiede una verifica di sicurezza: la scheda spiega il motivo. Nella scheda trovi **Metti in pausa** e **Ferma**.

La chiave avvia la procedura per una persona con lo strumento `start_linkedin_welcome`, fornendole `name` e `linkedin_url`.

## Collegalo

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli LinkedIn.
2. Scegli **Lavoro** (con la relativa azienda) o **Personale**, poi premi **Collega**.
3. Premi **Accedi a LinkedIn** e accedi dal browser della tua Machine. La connessione si attiva automaticamente dopo l’accesso.

Anche su una Machine ospitata puoi usare la pagina di configurazione all’indirizzo app.themachine.computer/setup: vai su **Altre fonti**, apri LinkedIn, accedi quando richiesto e poi premi **Collega**. Sul tuo computer, `assistant connect linkedin` esegue la stessa operazione da un terminale.

Un secondo account LinkedIn avrà un browser dedicato. Se LinkedIn disconnette la tua Machine, consulta [Disconnessione da un sito](signed-out.md).

## Se LinkedIn chiede un codice

La prima volta che la tua Machine accede, LinkedIn spesso invia un codice via email. Inseriscilo nella finestra di accesso, sotto **Codice**, e premi **Accedi**. La pagina resta aperta mentre digiti.

Se LinkedIn torna all’inizio o non succede nulla per due minuti, aspetta un minuto e premi **Riprova**. Se LinkedIn mostra un controllo anti-robot, completalo nel browser della tua Machine.

## Rimuovilo

- Nella dashboard: apri **Connessioni**, seleziona LinkedIn, poi **Dettagli** e **Disconnetti**. La lettura si interrompe. I contenuti già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a LinkedIn nella pagina di configurazione.

## Disconnettiti da LinkedIn

In LinkedIn, apri Impostazioni, Accesso e sicurezza, Dove hai effettuato l’accesso, poi disconnetti la sessione del browser della tua Machine.
