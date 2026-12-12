---
title: LinkedIn
area: connections
summary: I tuoi messaggi LinkedIn, letti nel browser della tua Machine, con il tuo account. Le risposte partono solo dopo la tua approvazione.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 53b043f7998fb2b5
---
## Cosa legge

I tuoi messaggi LinkedIn. Li legge di tanto in tanto, durante le ore di veglia, nel browser della tua Machine, dove hai effettuato l’accesso con il tuo account. Non segna nulla come letto. Riceve anche le risposte nelle conversazioni che hai archiviato e le richieste di messaggio. Lo spam resta escluso.

Nella [Posta in arrivo](inbox.md), **Visualizzato** indica che LinkedIn segnala come letto l’ultimo messaggio. La Machine usa solo le conferme che riceve da LinkedIn durante la normale sincronizzazione. Se LinkedIn non invia una conferma, non compare l’indicatore **Visualizzato**.

## Titoli e aziende

Aggiorna anche i titoli e le aziende delle tue connessioni LinkedIn già presenti nel tuo Graph, usando l’elenco Connessioni. Non apre i loro profili e non aggiunge nuove persone. Quando cambia il titolo o l’azienda di una persona, la modifica appare nella sua cronologia, per esempio: «Ora responsabile vendite presso Acme, prima responsabile commerciale presso Acme».

Il titolo viene ricavato dal sommario del profilo, per esempio «Responsabile vendite presso Acme» o «Vicepresidente vendite e strategia», mai da uno slogan. Trova le persone tramite il link al profilo oppure in base al nome e all’azienda. Se non c’è un’azienda da confrontare, basta che una sola persona nel tuo Graph abbia quel nome completo. La pagina mostra anche da quando siete collegati.

Legge molto lentamente: una pagina alla volta, a distanza di alcuni minuti, qualche decina di pagine al giorno, solo di giorno. Per circa 3.000 connessioni servono più o meno quattro giorni. Se LinkedIn oppone resistenza, si ferma fino al giorno dopo.

## Cosa può inviare

Una risposta nella [Posta in arrivo](inbox.md) quando premi **Invia**, oppure un messaggio che approvi in un’attività. Le risposte dalla Posta in arrivo vengono inviate in ordine, usando il browser della tua Machine con il tuo account. Per le risposte può riutilizzare una scheda in background mentre la tua Machine legge i messaggi meno recenti. Se LinkedIn non conferma una risposta, la tua Machine verifica se è stata inviata senza inviarla di nuovo.

Quando una bozza è indirizzata a un profilo, l’anteprima dell’invio include un link all’handle pubblico del destinatario, oppure mostra **Profilo LinkedIn** se l’handle non è noto.

Dopo la tua approvazione, il messaggio di benvenuto su LinkedIn riportato qui sotto segue il programma previsto.

LinkedIn non offre un modo ufficiale per farlo. Leggere i messaggi e inviare ogni tanto un messaggio che hai approvato difficilmente causerà problemi; gli invii massivi o automatici possono portare al blocco dell’account.

## Messaggio di benvenuto su LinkedIn

Non è ancora disponibile su tutte le Machine. Dà il benvenuto alle persone aggiunte da una tua connessione, come una procedura di registrazione su Zapier: prima una richiesta di connessione con una nota, poi un messaggio 2 ore dopo l’accettazione e un altro 3 giorni dopo.

1. Nella scheda LinkedIn di **Connessioni**, premi **Configura**.
2. Scrivi la nota e i due messaggi. Inserisci `first_name` tra parentesi graffe in una qualsiasi delle tre caselle per aggiungere il nome della persona. Il contatore della nota ne stima la lunghezza considerando un nome molto lungo.
3. Imposta il limite giornaliero di inviti. In **Aggiunge persone**, scegli la chiave che aggiunge persone. Se non hai una chiave di lettura e modifica, segui **Aggiungi una chiave** in **Impostazioni**, **App**.
4. Premi **Approva e attiva**.

Da quel momento, invia questi messaggi in automatico durante il tuo orario di lavoro. Salta le persone con cui sei già collegato o a cui hai già inviato un invito. Si ferma per una persona se ti scrive o se sul suo profilo compare un altro nome. Ogni invito e messaggio appare in Attività.

Se modifichi un testo, il flusso viene messo in pausa finché non lo approvi di nuovo. Anche la modalità prudente lo mette in pausa, così come la disconnessione della tua Machine da LinkedIn o una richiesta di controllo di sicurezza. La scheda ne indica il motivo. Sulla scheda trovi **Metti in pausa** e **Ferma**.

La chiave lo avvia per una persona che usa lo strumento `start_linkedin_welcome`, fornendo il suo `name` e il suo `linkedin_url`.

## Collega LinkedIn

1. Nella dashboard, apri **Connessioni**, poi **Chat**, e scegli LinkedIn.
2. Scegli **Lavoro** (con la relativa azienda) o **Personale**, poi premi **Collega**.
3. Premi **Accedi a LinkedIn** ed effettua l’accesso nel browser della tua Machine. La connessione viene stabilita automaticamente dopo l’accesso.

Se usi una Machine ospitata, puoi anche aprire la pagina di configurazione su app.themachine.computer/setup: vai su **Altre fonti**, apri LinkedIn, accedi quando richiesto, poi premi **Collega**. Sul tuo computer, `assistant connect linkedin` fa la stessa cosa da un terminale.

Un secondo account LinkedIn usa un browser separato. Se LinkedIn disconnette la tua Machine, consulta [Disconnessione da un sito](signed-out.md).

## Se LinkedIn chiede un codice

La prima volta che la tua Machine accede, LinkedIn spesso invia un codice via email. Inseriscilo nella finestra di accesso, sotto **Codice**, poi premi **Accedi**. La pagina resta aperta mentre inserisci il codice.

Se LinkedIn torna all’inizio o non succede nulla per due minuti, aspetta un minuto e premi **Riprova**. Se LinkedIn mostra un controllo per verificare che non sei un robot, completalo nel browser della tua Machine.

## Rimuovi LinkedIn

- Nella dashboard: apri **Connessioni**, poi LinkedIn e **Dettagli**, quindi premi **Disconnetti**. La lettura si interrompe. I dati già importati restano.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto a LinkedIn nella pagina di configurazione.

## Disconnetti la sessione da LinkedIn

In LinkedIn, apri Impostazioni, Accesso e sicurezza, Dove hai effettuato l’accesso, quindi disconnetti la sessione del browser della tua Machine.
