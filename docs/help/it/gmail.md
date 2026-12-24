---
title: Gmail
area: connections
summary: Legge le tue email e prepara risposte con il tuo stile. Invia un’email solo dopo la tua approvazione.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py, machine/search/attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 4c90de9b9bc34fd8
---
## Cosa legge

Tutte le tue email: quelle degli ultimi 7 giorni quando colleghi Gmail, poi tutte le nuove, in entrata e in uscita. Le nuove email arrivano sulla tua Machine in circa un minuto. Conta anche la posta che invii, così impara come scrivi e quali promesse hai fatto.

Le email che ricevi da un alias di invio mostrano l’alias come mittente. Quando Gmail segna come inviata un’email da quell’alias, la mostra come tua.

Prima dà una rapida occhiata alle email di Promozioni, newsletter, Aggiornamenti e Forum: mittente, oggetto e qualche parola, a molte email alla volta. Se una è importante, la legge per intero e può trasformarla in un’attività. Non salta nulla senza averlo visto.

Una reazione con emoji da Gmail appare come una piccola emoji sotto l’email a cui reagisce, non come un’email a sé. Non richiede mai una risposta e non diventa mai un’attività.

## File nelle tue email

La tua Machine conserva anche il testo dei file PDF, Word, Excel e PowerPoint allegati alle tue email, suddiviso in parti con l’indicazione della posizione di ciascuna: una pagina, un titolo, le celle di un foglio o una diapositiva. Quando serve per il lavoro di un’attività, Chiedi o un’IA collegata con **Messaggi** attivi, recupera la parte utile insieme al nome del file e all’email a cui era allegato.

- Un file contiene informazioni, ma non diventa mai un’attività da solo.
- Segue la sua email: mantiene lo stesso ambito Lavoro o Personale (una conversazione personale in una casella di lavoro resta Personale), le stesse regole e viene eliminato insieme all’email. È cifrato quando è attiva la protezione dei messaggi.
- Se lo stesso file compare in più email, viene letto una sola volta. I file oltre i 10 MB, i PDF scansionati e gli altri tipi di file non vengono conservati.
- Da Outlook e dagli altri servizi di posta (IMAP), vengono letti solo i file delle email degli ultimi 30 giorni: quelle caselle non indicano quando elimini le email più vecchie.
- I file delle nuove email vengono importati poco alla volta in background, poi tocca alle email più vecchie, dopo la prima lettura. L’importazione si mette in pausa come [Storico](history.md). Nessuna IA li legge.

## Cosa può inviare

Un’email associata a un’attività, solo dopo la tua approvazione. **Fallo** prepara una bozza; **Rivedi e invia** la apre pronta da modificare, ma non parte nulla finché non premi **Invia ora**. **Accedi con Google** richiede a Google anche l’autorizzazione all’invio. Se usi la tua app sul tuo computer, l’accesso è di sola lettura finché non attivi tu l’invio.

Nel riquadro di revisione, **Da** è un selettore che appare quando Gmail permette a questa casella di inviare email da un tuo alias (contrassegnato con **Miei** in **Impostazioni**, [I tuoi indirizzi](settings.md#your-addresses)). Una risposta a un’email ricevuta tramite quell’alias parte da lì; le nuove email partono dall’indirizzo della tua casella. Subito prima dell’invio, Gmail verifica di nuovo l’indirizzo: se non lo conferma, l’email non viene inviata.

La risposta viene inserita nella conversazione dell’email a cui risponde. Se la invii da una casella diversa da quella che ha ricevuto l’email, l’attività te lo segnala prima dell’invio. La risposta finisce comunque nella loro conversazione.

Dopo l’invio di una risposta, la conversazione esce dalla posta in arrivo e riceve l’etichetta Posticipata per qualche giorno (3, a meno che l’attività non indichi diversamente). Poi torna nella posta in arrivo, oppure prima se qualcuno risponde. Non resta mai fuori oltre la scadenza dell’attività: torna il giorno lavorativo precedente, mentre se scade oggi rimane nella posta in arrivo. La revisione te lo segnala prima dell’invio. È la tua casella: se una risposta promette soltanto di svolgere il lavoro, l’attività resta aperta.

Da qui puoi inviare una sola reazione a un’email diretta da un indirizzo Gmail personale al tuo, se la connessione permette l’invio. Gmail la invia come risposta e non è possibile annullarla dopo la consegna. Le email di gruppo, quelle in copia nascosta e quelle protette non hanno il selettore.

## Collega Gmail

Su una Machine ospitata:

1. Apri la pagina di configurazione su app.themachine.computer/setup.
2. In **Posta e calendario**, premi **Collega Google** e accedi. Nella schermata di Google compare Salesflare, l’azienda che crea The Machine.
3. Gmail e Google Calendar si collegano insieme.

Se ti sei registrato con Google e hai autorizzato Gmail e Calendar in quella schermata, si collegano automaticamente. L’invio avviene solo con la tua approvazione.

Oppure, nella dashboard: **Connessioni**, **Email**, scegli Gmail e premi **Accedi con Google**. Al termine, torni alla dashboard.

Sul tuo computer, dopo averlo [collegato al tuo account](friends.md#a-machine-on-your-own-computer):

1. Nella dashboard, apri **Connessioni**, poi **Email** e scegli Gmail.
2. Premi **Accedi con Google** e accedi nella scheda che si apre. Gmail e Google Calendar si collegano insieme.

Il collegamento associa la Machine al tuo account. Per Gmail serve comunque accedere a Google. Se una connessione Gmail mostra **Configurazione non ancora completata**, premi **Collega Gmail** per autorizzare l’accesso. Fino ad allora, resta in attesa e non viene conteggiata come sincronizzazione non riuscita.

Se la Machine non è collegata o usi il tuo client OAuth di Google, apri **Usa la tua app** in quella schermata oppure esegui `assistant connect gmail`. Premi **Apri Google**, accedi e incolla l’indirizzo a cui ti reindirizza Google. Si collega anche Google Calendar per lo stesso indirizzo.

L’amministratore di Google Workspace potrebbe dover prima autorizzare l’app nella Console di amministrazione.

## Scollega Gmail

- Su una Machine ospitata: premi **Disconnetti** accanto all’indirizzo nella pagina di configurazione. Gmail e Calendar vengono scollegati per quell’indirizzo e la tua Machine dimentica l’accesso. Le altre tue Machine mantengono il proprio accesso. Nella dashboard, **Disconnetti ↗** in Connessioni ti porta a quella pagina. Da lì, **Riconnetti** ti permette di accedere di nuovo senza uscire dalla dashboard.
- Sul tuo computer: apri **Connessioni**, scegli Gmail, poi **Dettagli** e **Disconnetti**. La lettura si interrompe, ma i contenuti già importati restano. La Machine dimentica l’accesso a Google quando nessun altro servizio lo usa. Le altre tue Machine mantengono il proprio accesso.

## Disinstalla da Google

Nel tuo Account Google, apri Sicurezza, poi Le tue connessioni ad app e servizi di terze parti, e rimuovi Salesflare (Accedi con Google o versione ospitata) oppure la tua app.
