---
title: LinkedIn
area: connections
summary: I tuoi messaggi LinkedIn, letti nel browser della tua Machine con la sessione aperta a tuo nome. Le risposte partono solo dopo la tua approvazione.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 85753d5501fe6ba0
---
## Cosa legge

I tuoi messaggi LinkedIn. Li legge ogni tanto, durante le ore di veglia, nel browser della tua Machine con la sessione aperta a tuo nome. Non segna nulla come letto. Legge anche le risposte nelle conversazioni archiviate e le richieste di messaggi, ma non lo spam.

Nella [Posta in arrivo](inbox.md), **Visualizzato** indica l’ultimo messaggio che LinkedIn segnala come letto. La Machine usa solo le conferme di lettura che LinkedIn le fornisce durante la normale sincronizzazione. Se LinkedIn non invia una conferma, non compare **Visualizzato**.

## Ruoli e aziende

La Machine aggiorna anche i ruoli e le aziende delle tue connessioni LinkedIn già presenti nel tuo Graph, partendo dall’elenco Connessioni. Non apre i loro profili e non aggiunge nuove persone. Quando cambia il ruolo o l’azienda di una persona, lo trovi nella sua cronologia, per esempio: «Ora Head of Sales presso Acme, prima Sales Lead presso Acme».

Il ruolo viene ricavato dal titolo del profilo, per esempio «Head of Sales presso Acme» o «VP Sales and Strategy», mai da uno slogan. La Machine identifica le persone tramite il link al profilo oppure nome e azienda. Se non c’è un’azienda con cui confrontare i dati, basta che una sola persona nel tuo Graph abbia quel nome e cognome. Nella pagina della persona trovi anche da quando siete connessi.

La lettura è molto lenta: una pagina alla volta, a distanza di alcuni minuti, poche decine di pagine al giorno e solo di giorno. Per circa 3.000 connessioni ci vogliono più o meno quattro giorni. Se LinkedIn oppone resistenza, la Machine si ferma fino al giorno dopo.

## Cosa può inviare

Una risposta nella [Posta in arrivo](inbox.md) quando premi **Invia**, oppure un messaggio che approvi in un’attività. Le risposte dalla Posta in arrivo vengono inviate in ordine tramite il browser della tua Machine con la sessione aperta. Per rispondere, la Machine può riutilizzare una scheda in background mentre legge i messaggi meno recenti. Se LinkedIn non conferma l’invio, la tua Machine verifica che il messaggio sia stato inviato senza mandarlo di nuovo.

Se una bozza è indirizzata a un profilo, l’anteprima di invio include un link al nome utente pubblico del destinatario oppure mostra **Profilo LinkedIn** se il nome utente non è noto.

Il messaggio di benvenuto su LinkedIn qui sotto segue la sua programmazione dopo che ne approvi i testi.

LinkedIn non offre un modo ufficiale per farlo. Leggere i messaggi e inviarne qualcuno dopo la tua approvazione difficilmente crea problemi. L’invio massivo o automatico può causare il blocco dell’account.

Per reagire a un messaggio, usa LinkedIn. Questa connessione non può inviare reazioni.

## Messaggio di benvenuto su LinkedIn

La funzione non è ancora disponibile su tutte le Machine. Dà il benvenuto alle persone aggiunte da una tua connessione, come una procedura di iscrizione su Zapier: prima invia una richiesta di connessione con una nota, poi un messaggio 2 ore dopo l’accettazione e un altro 3 giorni dopo.

1. Nella scheda LinkedIn in **Connessioni**, premi **Configura**.
2. Scrivi la nota e i due messaggi. Inserisci `first_name` tra parentesi graffe in uno qualsiasi dei tre campi per aggiungere il nome della persona. Il contatore della nota ne stima la lunghezza usando un nome lungo.
3. Imposta il limite giornaliero di inviti. In **Aggiunge persone**, seleziona la chiave che aggiunge persone. Se non hai una chiave con autorizzazione di lettura e modifica, segui le istruzioni per **Aggiungi una chiave** in **Impostazioni**, **App**.
4. Premi **Approva e attiva**.

Da quel momento, la Machine invia i messaggi da sola durante il tuo orario di lavoro. Salta le persone con cui sei già connesso o a cui hai già inviato un invito, e si ferma per una persona se ti scrive o se il suo profilo mostra un altro nome. Ogni invito e messaggio compare in Attività.

Se modifichi un testo, la funzione si mette in pausa finché non lo approvi di nuovo. Anche l’opzione Careful la mette in pausa. Lo stesso succede se LinkedIn scollega la tua Machine o richiede un controllo di sicurezza: la scheda spiega il motivo. Nella scheda trovi **Metti in pausa** e **Ferma**.

La chiave avvia la funzione per una persona con lo strumento `start_linkedin_welcome`, fornendo i relativi `name` e `linkedin_url`.

## Collegare LinkedIn

1. Nella dashboard, apri **Connessioni**, poi **Chat**, e seleziona LinkedIn.
2. Seleziona **Lavoro** (con la relativa azienda) o **Personale**, poi premi **Collega**.
3. Premi **Accedi a LinkedIn** e accedi dal browser della tua Machine. La connessione si attiva automaticamente dopo l’accesso.

Se hai una Machine ospitata, puoi usare anche la pagina di configurazione su app.themachine.computer/setup: vai su **Altre fonti**, apri LinkedIn, accedi quando richiesto, poi premi **Collega**. Sul tuo computer, `assistant connect linkedin` fa la stessa cosa da terminale.

Un secondo account LinkedIn avrà un browser dedicato. Se LinkedIn scollega la tua Machine, consulta [Disconnessione da un sito](signed-out.md).

## Se LinkedIn chiede un codice

La prima volta che la tua Machine accede, spesso LinkedIn invia un codice via email. Inseriscilo nella finestra di accesso, sotto **Codice**, poi premi **Accedi**. La pagina resta aperta mentre digiti.

Se LinkedIn torna alla schermata iniziale o non succede nulla per due minuti, aspetta un minuto e premi **Riprova**. Se LinkedIn mostra un controllo anti-robot, completalo nel browser della tua Machine.

## Rimuovere la connessione

- Nella dashboard: apri **Connessioni**, seleziona LinkedIn, poi **Dettagli** e **Disconnetti**. La Machine smette di leggere i messaggi. Quelli già importati restano.
- Se hai una Machine ospitata, puoi anche premere **Rimuovi** accanto a LinkedIn nella pagina di configurazione.

## Scollegare la Machine da LinkedIn

Su LinkedIn, apri Impostazioni, Accesso e sicurezza, Dove hai effettuato l’accesso, poi termina la sessione del browser della tua Machine.
