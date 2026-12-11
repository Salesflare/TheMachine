---
title: LinkedIn
area: connections
summary: I tuoi messaggi LinkedIn, letti nel browser della tua Machine con il tuo account. Le risposte partono solo dopo la tua approvazione.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: fadbdf30eeb5ae97
---
## Cosa legge

I tuoi messaggi LinkedIn. La tua Machine li legge di tanto in tanto nel proprio browser, con il tuo account, durante le ore di veglia. Non segna nulla come letto. Include anche i messaggi delle conversazioni archiviate e le richieste di messaggio; lo spam resta escluso.

## Ruoli e aziende

Aggiorna anche i ruoli e le aziende dei tuoi collegamenti LinkedIn già presenti nel tuo Graph, partendo dall’elenco **Connessioni**. Non apre i loro profili né aggiunge nuove persone. Quando cambia il ruolo o l’azienda di qualcuno, lo trovi nella cronologia, per esempio: «Ora responsabile vendite presso Acme, prima responsabile vendite presso Acme».

Il ruolo viene ricavato dal titolo del profilo, per esempio «Responsabile vendite presso Acme» o «VP Vendite e strategia», mai da uno slogan. La persona viene identificata tramite il link al profilo oppure tramite nome e azienda. Se non c’è un’azienda da confrontare, basta che il nome completo sia presente per una sola persona nel tuo Graph. La pagina mostra anche da quando siete collegati.

La lettura è molto lenta: una pagina alla volta, a distanza di alcuni minuti, poche decine di pagine al giorno e solo di giorno. Per circa 3.000 collegamenti servono all’incirca quattro giorni. Se LinkedIn blocca l’operazione, si ferma fino al giorno successivo.

## Cosa può inviare

Una risposta in [Posta in arrivo](inbox.md) quando premi **Invia**, oppure un messaggio che approvi per un’attività. Le risposte dalla Posta in arrivo vengono inviate in ordine dal browser della tua Machine con il tuo account. Se LinkedIn non conferma una risposta, la tua Machine controlla se è stata inviata senza spedirla di nuovo.

Dopo che approvi i messaggi, il messaggio di benvenuto LinkedIn qui sotto segue la propria pianificazione.

LinkedIn non offre un modo ufficiale per farlo. La lettura e l’invio occasionale di messaggi che hai approvato comportano pochissimi rischi; gli invii in massa o automatici possono far bloccare un account.

## Messaggio di benvenuto LinkedIn

La funzione non è ancora disponibile su tutte le Machine. Invia un messaggio di benvenuto alle persone aggiunte da un tuo collegamento, come una procedura di registrazione su Zapier: prima una richiesta di collegamento con una nota, poi un messaggio 2 ore dopo che la richiesta è stata accettata e un altro 3 giorni dopo.

1. Nella scheda LinkedIn in **Connessioni**, premi **Configura**.
2. Scrivi la nota e i due messaggi. Inserisci first_name tra parentesi graffe nel punto in cui va il nome. Non cambia nient’altro.
3. Scegli quanti inviti inviare al giorno e la chiave che aggiunge persone (**Impostazioni**, **App**, **Aggiungi una chiave**, con Lettura e modifica).
4. Premi **Approva e attiva**.

Da quel momento, i messaggi vengono inviati automaticamente durante il tuo orario di lavoro. La tua Machine salta chi è già collegato a te o ha già ricevuto un invito, e smette di scrivere a una persona se ti contatta o se il suo profilo mostra un altro nome. Ogni invito e messaggio compare in Attività.

Se modifichi un messaggio, l’invio viene messo in pausa finché non lo approvi di nuovo. Anche la modalità prudente lo mette in pausa, così come la disconnessione della tua Machine da LinkedIn o una richiesta di controllo di sicurezza: sulla scheda trovi il motivo. Sulla scheda trovi anche **Metti in pausa** e **Ferma**.

La chiave avvia la procedura per una persona con lo strumento `start_linkedin_welcome`, fornendo il suo `name` e `linkedin_url`.

## Collega LinkedIn

1. Nella dashboard, apri **Connessioni**, poi **Chat**, e scegli LinkedIn.
2. Scegli **Lavoro** (con la relativa azienda) oppure **Personale**, poi premi **Collega**.
3. Premi **Accedi a LinkedIn** ed effettua l’accesso nel browser della tua Machine. La connessione si attiva automaticamente dopo l’accesso.

Se usi una Machine ospitata, puoi anche andare alla pagina di configurazione su app.themachine.computer/setup: apri **Altre fonti**, scegli LinkedIn, accedi quando richiesto e premi **Collega**. Sul tuo computer, `assistant connect linkedin` esegue la stessa operazione da terminale.

Un secondo account LinkedIn ha un browser dedicato. Se LinkedIn disconnette la tua Machine, consulta [Disconnessione da un sito](signed-out.md).

## Se LinkedIn chiede un codice

La prima volta che la tua Machine accede, LinkedIn invia spesso un codice via email. Inseriscilo nella finestra di accesso sotto **Codice** e premi **Accedi**. La pagina resta ferma mentre inserisci il codice.

Se LinkedIn torna all’inizio oppure non succede nulla per due minuti, aspetta un minuto e premi **Riprova**. Se LinkedIn mostra un controllo per verificare che non sei un robot, completalo nel browser della tua Machine.

## Rimuovi LinkedIn

- Nella dashboard: apri **Connessioni**, scegli LinkedIn, premi **Dettagli** e poi **Disconnetti**. La lettura si interrompe. I dati già importati restano.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto a LinkedIn nella pagina di configurazione.

## Disconnetti la tua Machine da LinkedIn

In LinkedIn, apri Impostazioni, Accesso e sicurezza, Dove hai effettuato l’accesso, poi termina la sessione del browser della tua Machine.
