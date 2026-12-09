---
title: LinkedIn
area: connections
summary: I tuoi messaggi LinkedIn, letti nel browser della tua Machine con il tuo account. Le risposte partono solo dopo la tua approvazione.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 39e672638573ec11
---
## Cosa legge

Legge i tuoi messaggi LinkedIn nel browser della tua Machine, con il tuo account, di tanto in tanto durante le ore di veglia. Non contrassegna nulla come letto. Riceve anche le risposte nelle conversazioni che hai archiviato e le richieste di messaggi; lo spam resta escluso.

## Ruoli e aziende

Inoltre, aggiorna i ruoli e le aziende dei tuoi contatti LinkedIn già presenti nel tuo Graph, usando l’elenco **Connessioni**. Non apre i loro profili né aggiunge nuove persone. Quando cambia il ruolo o l’azienda di una persona, la cronologia lo segnala, per esempio: "Ora Head of Sales presso Acme, prima Sales Lead presso Acme".

Il ruolo viene ricavato dal titolo del profilo, per esempio "Head of Sales presso Acme" o "VP Sales and Strategy", mai da uno slogan. La persona viene individuata tramite il link al profilo oppure usando nome e azienda. Se non c’è un’azienda con cui fare il confronto, basta che nel tuo Graph ci sia una sola persona con quel nome completo. Nella pagina della persona trovi anche da quanto tempo siete collegati.

La lettura è molto lenta: una pagina alla volta, a distanza di alcuni minuti, qualche decina di pagine al giorno e solo di giorno. Per circa 3.000 contatti servono all’incirca quattro giorni. Se LinkedIn oppone resistenza, la lettura si interrompe fino al giorno successivo.

## Cosa può inviare

Può rispondere a un messaggio o inviare un nuovo messaggio a un profilo che indichi, ma solo dopo che approvi l’attività da fare. Fino ad allora prepara solo le bozze. L’unica eccezione è il messaggio di benvenuto su LinkedIn qui sotto, che viene inviato dopo che ne approvi i testi.

LinkedIn non offre un modo ufficiale per farlo. Leggere e inviare ogni tanto un messaggio che hai approvato difficilmente crea problemi; l’invio massivo o automatico può far bloccare un account.

## Messaggio di benvenuto su LinkedIn

Non è ancora disponibile su tutte le Machine. Dà il benvenuto alle persone che uno dei tuoi contatti aggiunge, come una procedura di registrazione in Zapier: invia una richiesta di collegamento con una nota, poi un messaggio 2 ore dopo l’accettazione e un altro 3 giorni dopo.

1. Sulla scheda LinkedIn in **Connessioni**, premi **Configura**.
2. Scrivi la nota e i due messaggi. Inserisci first_name tra parentesi graffe dove vuoi che compaia il nome. Il resto resta invariato.
3. Scegli quanti inviti inviare al giorno e la chiave che aggiunge persone (**Impostazioni**, **App**, **Aggiungi una chiave**, con accesso in lettura e modifica).
4. Premi **Approva e attiva**.

Da quel momento invia i messaggi automaticamente durante il tuo orario di lavoro. Salta le persone con cui sei già collegato o a cui hai già inviato un invito. Inoltre, si ferma per una persona se ti scrive o se il suo profilo ha un altro nome. Ogni invito e messaggio compare in Attività.

Se modifichi un testo, l’invio viene messo in pausa finché non lo approvi di nuovo. Anche Careful lo mette in pausa. Succede lo stesso se LinkedIn disconnette la tua Machine o chiede una verifica di sicurezza: la scheda indica il motivo. Sulla scheda trovi **Metti in pausa** e **Ferma**.

La chiave avvia la procedura per una persona con lo strumento `start_linkedin_welcome`, fornendo `name` e `linkedin_url`.

## Collega LinkedIn

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli LinkedIn.
2. Scegli **Lavoro** (con la relativa azienda) o **Personale**, poi premi **Collega**.
3. Premi **Accedi a LinkedIn** e accedi dal browser della tua Machine. La connessione si attiva automaticamente una volta effettuato l’accesso.

Se hai una Machine ospitata, puoi usare anche la pagina di configurazione all’indirizzo app.themachine.computer/setup: vai su **Altre fonti**, apri LinkedIn, accedi quando richiesto e poi premi **Collega**. Sul tuo computer, `assistant connect linkedin` fa la stessa cosa da un terminale.

Un secondo account LinkedIn ha un browser dedicato. Se LinkedIn disconnette la tua Machine, consulta [Disconnessione da un sito](signed-out.md).

## Se LinkedIn chiede un codice

La prima volta che la tua Machine accede, LinkedIn spesso invia un codice via email. Inseriscilo nella finestra di accesso, sotto **Codice**, e premi **Accedi**. La pagina resta aperta mentre inserisci il codice.

Se LinkedIn torna alla schermata iniziale o non succede nulla per due minuti, aspetta un minuto e premi **Riprova**. Se LinkedIn mostra una verifica antirobot, completala nel browser della tua Machine.

## Rimuovi LinkedIn

- Nella dashboard: apri **Connessioni**, scegli LinkedIn, poi **Dettagli** e **Disconnetti**. La lettura si interrompe. I contenuti già importati restano.
- Se hai una Machine ospitata, puoi anche premere **Rimuovi** accanto a LinkedIn nella pagina di configurazione.

## Disconnetti la sessione da LinkedIn

In LinkedIn, apri Settings, Sign in and security, Where you're signed in e disconnetti la sessione del browser della tua Machine.
