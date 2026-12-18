---
title: Gmail
area: connections
summary: Legge le tue email e prepara bozze di risposta con il tuo stile. Invia un’email solo dopo la tua approvazione.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py, attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: e1941700fbd0e372
---
## Cosa legge

Tutte le tue email: quelle degli ultimi 7 giorni quando colleghi Gmail, poi tutte le nuove, in entrata e in uscita. Le nuove email arrivano sulla tua Machine in circa un minuto. Vengono considerate anche le email che invii, così impara come scrivi e quali promesse hai fatto.

Le email che ricevi da un alias di invio mostrano l’alias come mittente. Quando Gmail contrassegna come inviata un’email da quell’alias, la considera tua.

Le email promozionali, le newsletter e quelle delle categorie Aggiornamenti e Forum vengono prima esaminate rapidamente: mittente, oggetto e qualche parola, molte alla volta. Quando una è importante, viene letta per intero e può diventare un’attività. Nulla viene ignorato senza essere visto.

Una reazione emoji da Gmail appare come una piccola emoji sotto l’email a cui reagisce, non come un’email a sé. Non richiede mai una risposta e non diventa mai un’attività.

## File nelle tue email

La tua Machine conserva anche il testo dei file PDF, Word, Excel e PowerPoint allegati alle tue email, suddiviso in parti e con l’indicazione della posizione di ogni parte: una pagina, un’intestazione, le celle di un foglio o una diapositiva. L’attività, Chiedi e un’IA collegata con **Messaggi** attivo ricevono la parte che contiene la risposta, insieme al nome del file e all’email a cui era allegato.

- Un file è una fonte di informazioni, non un’attività di per sé.
- Segue la sua email: mantiene lo stesso ambito Lavoro o Personale (una conversazione personale in una casella di lavoro resta Personale), le stesse regole e viene eliminato insieme all’email. È criptato quando è attiva la protezione dei messaggi.
- Lo stesso file allegato a più email viene letto una sola volta. I file più grandi di 10 MB, i PDF scansionati e gli altri tipi di file non vengono conservati.
- Da Outlook e dagli altri servizi email (IMAP) vengono letti solo i file allegati alle email degli ultimi 30 giorni: quelle caselle non indicano quando elimini le email più vecchie.
- I file delle nuove email vengono importati gradualmente in background, poi tocca a quelli delle email più vecchie, dopo il primo controllo. L’importazione si interrompe come [Storico](history.md). Nessuna IA li legge.

## Cosa può inviare

Un’email da un’attività, e solo dopo la tua approvazione. **Fallo** prepara una bozza; **Rivedi e invia** la apre, pronta per essere modificata, e non viene inviata finché non premi **Invia ora**. **Accedi con Google** chiede a Google anche l’autorizzazione per inviare email. Se usi la tua app sul tuo computer, l’accesso è di sola lettura finché non aggiungi tu la possibilità di inviare.

In fase di revisione, **Da** è un piccolo selettore se Gmail permette a questa casella di inviare email da un tuo alias, contrassegnato come **Miei** nelle Impostazioni, in [I tuoi indirizzi](settings.md#your-addresses). Una risposta a un’email ricevuta a quell’alias parte da lì; una nuova email parte dall’indirizzo della tua casella. Subito prima dell’invio, Gmail verifica di nuovo l’indirizzo: se non lo conferma, l’email non viene inviata.

Una risposta viene inserita nella conversazione dell’email a cui risponde. Se viene inviata da una casella diversa da quella che ha ricevuto l’email, l’attività te lo segnala prima dell’invio. La risposta finirà comunque nella conversazione originale.

Dopo l’invio di una risposta, la relativa conversazione scompare dalla posta in arrivo e viene contrassegnata come Posticipata per alcuni giorni (3, a meno che l’attività non indichi diversamente). Poi ricompare, o torna prima se qualcuno risponde. Non resta mai nascosta oltre la scadenza dell’attività: ricompare il giorno lavorativo precedente e, se scade oggi, resta nella posta in arrivo. La revisione te lo segnala prima dell’invio. Questa è la tua casella: una risposta che si limita a promettere che il lavoro verrà svolto non chiude l’attività.

Da qui puoi reagire una sola volta a un’email diretta da un indirizzo Gmail personale al tuo, se la connessione può inviare email. Gmail la invia come risposta e non è possibile annullarla dopo la consegna. Le email di gruppo, quelle in copia nascosta e quelle protette non hanno un selettore.

## Collegalo

Su una Machine ospitata:

1. Apri la pagina di configurazione all’indirizzo app.themachine.computer/setup.
2. In **Posta e calendario**, premi **Collega Google** e accedi. Nella schermata di Google compare il nome Salesflare, l’azienda che ha creato The Machine.
3. Gmail e Google Calendar si collegano insieme.

Hai creato l’account con Google e hai autorizzato Gmail e Calendar in quella schermata? Si collegano automaticamente. L’invio avviene solo con la tua approvazione.

Oppure, nella dashboard: **Connessioni**, **Email**, seleziona Gmail e premi **Accedi con Google**. Al termine tornerai alla dashboard.

Sul tuo computer, dopo averlo [abbinato al tuo account](friends.md#a-machine-on-your-own-computer):

1. Nella dashboard, apri **Connessioni**, poi **Email** e seleziona Gmail.
2. Premi **Accedi con Google** e accedi nella scheda che si apre. Gmail e Google Calendar si collegano insieme.

L’abbinamento collega la Machine al tuo account. Per Gmail serve comunque un accesso Google separato. Se una connessione Gmail indica **Configurazione non ancora completata**, premi **Collega Gmail** per autorizzare l’accesso. Fino ad allora resta in attesa e non viene conteggiata come sincronizzazione non riuscita.

Se la Machine non è abbinata o usi il tuo client OAuth Google: apri **Usa la tua app** oppure esegui `assistant connect gmail`. Premi **Apri Google**, accedi e poi incolla l’indirizzo a cui ti reindirizza Google. Verrà collegato anche Google Calendar per lo stesso indirizzo.

Un amministratore di Google Workspace potrebbe dover autorizzare prima l’app dalla Console di amministrazione.

## Rimuovilo

- Su una Machine ospitata: premi **Disconnetti** accanto all’indirizzo nella pagina di configurazione. In questo modo Gmail e Calendar vengono scollegati per quell’indirizzo e la tua Machine dimentica l’accesso. Le altre Machine mantengono il loro accesso. Nella dashboard, **Disconnetti ↗** in Connessioni ti porta alla pagina. Da lì, **Riconnetti** ti permette di accedere di nuovo senza uscire dalla dashboard.
- Sul tuo computer: apri **Connessioni**, seleziona Gmail, poi **Dettagli** e **Disconnetti**. La lettura si interrompe, ma i dati già importati restano. La Machine dimentica l’accesso Google quando nessun’altra connessione lo usa. Le altre Machine mantengono il loro accesso.

## Disinstallalo da Google

Nel tuo Account Google, apri Sicurezza, poi Le tue connessioni con app e servizi di terze parti e rimuovi Salesflare (Accedi con Google o Machine ospitata) oppure la tua app.
