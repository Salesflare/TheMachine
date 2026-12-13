---
title: Gmail
area: connections
summary: Legge le tue email e prepara risposte con il tuo stile. Invia un’email solo dopo la tua approvazione.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py, attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: e75b65d19ce3d8ac
---
## Cosa legge

Tutte le tue email: quelle degli ultimi 7 giorni quando colleghi Gmail, poi tutte le nuove, in entrata e in uscita. Le nuove email arrivano sulla tua Machine in circa un minuto. Vengono considerate anche le email che invii, così impara come scrivi e quali promesse hai fatto.

Le email che ricevi da un alias per l’invio mostrano l’alias come mittente. Quando Gmail le contrassegna come inviate da quell’alias, risultano inviate da te.

Le email di promozioni, newsletter, aggiornamenti e forum vengono prima controllate rapidamente: mittente, oggetto e qualche parola, anche per molte email alla volta. Se una è importante, viene letta per intero e può diventare un’attività. Non ne viene ignorata nessuna senza averla vista.

Una reazione emoji di Gmail appare come una piccola emoji sotto l’email a cui risponde, non come un’email a sé. Non richiede mai una risposta e non diventa mai un’attività.

## File nelle tue email

La tua Machine conserva anche il testo dei file PDF, Word, Excel e PowerPoint allegati alle tue email, suddiviso in parti e con l’indicazione di dove si trova ogni parte: una pagina, un titolo, le celle di un foglio o una diapositiva. Il lavoro di un’attività, Chiedi e un’IA collegata con **Messaggi** attivi ricevono poi la parte utile, insieme al nome del file e all’email a cui era allegato.

- Un file è una fonte di informazioni, non diventa mai un’attività da solo.
- Segue la sua email: mantiene la stessa categoria Lavoro o Personale (una conversazione personale in una casella di lavoro resta Personale), le stesse regole e viene eliminato insieme all’email. È crittografato quando è attiva la protezione dei messaggi.
- Se lo stesso file è presente in più email, viene letto una sola volta. I file più grandi di 10 MB, i PDF scansionati e gli altri tipi di file non vengono conservati.
- Da Outlook e dagli altri servizi email (IMAP) vengono letti solo i file allegati alle email degli ultimi 30 giorni: quelle caselle non indicano quando elimini le email più vecchie.
- I file delle nuove email vengono acquisiti in background, pochi alla volta, poi tocca alle email più vecchie, dopo il primo controllo. La procedura si interrompe come per la [Storico](history.md). Nessuna IA li legge.

## Cosa può inviare

Un’email da un’attività, e solo dopo la tua approvazione. **Fallo** prepara una bozza; **Rivedi e invia** la apre, pronta per essere modificata, e non viene inviata finché non premi **Invia ora**. **Accedi con Google** richiede a Google anche l’autorizzazione per inviare. Se usi la tua app sul tuo computer, l’accesso è di sola lettura finché non aggiungi tu la possibilità di inviare.

Nel riepilogo, **Da** è un piccolo menu che appare quando Gmail consente a questa casella di inviare come un tuo alias (uno contrassegnato come **Miei** in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses)). Una risposta a un’email arrivata a quell’alias parte da lì; le nuove email partono dall’indirizzo della tua casella. Subito prima dell’invio, Gmail verifica di nuovo: se non conferma l’indirizzo, l’email non viene inviata.

Una risposta viene aggiunta alla conversazione dell’email a cui risponde. Se viene inviata da una tua casella diversa da quella che ha ricevuto l’email, l’attività te lo segnala prima dell’invio. La risposta finisce comunque nella loro conversazione.

Dopo l’invio di una risposta, la conversazione scompare dalla posta in arrivo e riceve l’etichetta Posticipata per alcuni giorni (3, a meno che l’attività non indichi diversamente). Poi ricompare, o torna prima se qualcuno risponde. Non resta mai nascosta oltre la scadenza dell’attività: ricompare il giorno lavorativo precedente. Se la scadenza è oggi, resta nella posta in arrivo. La schermata di revisione te lo segnala prima dell’invio. Questa è la tua casella: una risposta che si limita a promettere di svolgere il lavoro non chiude l’attività.

Da qui puoi reagire una sola volta a un’email diretta da un indirizzo Gmail personale al tuo, se la connessione può inviare. Gmail la consegna come risposta e, una volta recapitata, non è possibile ritirarla. Le email di gruppo, quelle in copia nascosta e quelle protette non hanno il menu delle reazioni.

## Collegare Gmail

Su una Machine ospitata:

1. Apri la pagina di configurazione all’indirizzo app.themachine.computer/setup.
2. In **Posta e calendario**, premi **Collega Google** e accedi. Nella schermata di Google compare Salesflare, l’azienda che ha creato The Machine.
3. Gmail e Google Calendar si collegano insieme.

Se ti sei registrato con Google e hai autorizzato Gmail e Calendar in quella schermata, si collegano automaticamente. Le email vengono inviate solo quando premi Invia.

In alternativa, dalla dashboard: **Connessioni**, **Email**, seleziona Gmail e premi **Accedi con Google**. Al termine torni alla dashboard.

Sul tuo computer, dopo averlo [associato al tuo account](friends.md#a-machine-on-your-own-computer):

1. Nella dashboard, apri **Connessioni**, poi **Email**, e seleziona Gmail.
2. Premi **Accedi con Google** e accedi nella scheda che si apre. Gmail e Google Calendar si collegano insieme.

Se non hai associato il computer o usi il tuo client OAuth Google: apri **Usa la tua app** lì, oppure esegui `assistant connect gmail`. Premi **Apri Google**, accedi e incolla l’indirizzo a cui Google ti reindirizza. Si collega anche Google Calendar per lo stesso indirizzo.

L’amministratore di Google Workspace potrebbe dover autorizzare prima l’app nella Console di amministrazione.

## Rimuovere Gmail

- Su una Machine ospitata: premi **Disconnetti** accanto all’indirizzo nella pagina di configurazione. Gmail e Calendar vengono scollegati per quell’indirizzo e la tua Machine dimentica i dati di accesso. Le altre tue Machine mantengono i propri. Nella dashboard, **Disconnetti ↗** in Connessioni ti porta a quella pagina. Da lì, **Riconnetti** ti permette di accedere di nuovo senza uscire dalla dashboard.
- Sul tuo computer: apri **Connessioni**, seleziona Gmail, poi **Dettagli** e **Disconnetti**. La lettura si interrompe. I dati già importati restano. La Machine dimentica i dati di accesso quando nessun altro servizio li usa. Le altre tue Machine mantengono i propri.

## Disinstallare da Google

Nel tuo Account Google, apri Sicurezza, poi Le tue connessioni ad app e servizi di terze parti, e rimuovi Salesflare (Accedi con Google o Machine ospitata) oppure la tua app.
