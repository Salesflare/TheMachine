---
title: Gmail
area: connections
summary: Legge la tua posta e prepara risposte con il tuo tono. Invia un’email solo dopo la tua approvazione.
covers: connector:gmail
code: onboarding.py, machine/sources/google_api.py, next_actions.py, machine/search/attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: bb09c7c8220a3648
---
## Cosa legge

Tutta la tua posta: gli ultimi 7 giorni al momento della connessione, poi tutti i nuovi messaggi, in entrata e in uscita. I nuovi messaggi arrivano sulla tua Machine in circa un minuto. Conta anche la posta che invii, così impara come scrivi e quali promesse hai fatto.

I messaggi che ricevi tramite un alias «Invia come» mostrano l’alias come mittente. Quando Gmail li contrassegna come inviati da quell’alias, risultano inviati da te.

Per prima cosa dà un’occhiata veloce ai messaggi di promozioni, newsletter, aggiornamenti e forum: mittente, oggetto e qualche parola, molti messaggi alla volta. Se uno è importante, lo legge per intero e può trasformarlo in un’attività. Non ne salta nessuno senza averlo visto.

Una reazione emoji di Gmail compare come una piccola emoji sotto l’email a cui risponde, non come un’email a sé. Non richiede mai una risposta e non diventa mai un’attività.

## File nelle email

La tua Machine conserva anche il testo dei file PDF, Word, Excel e PowerPoint allegati alle email, suddiviso in parti e con l’indicazione della posizione di ciascuna: una pagina, un titolo, le celle di un foglio o una diapositiva. Il lavoro di un’attività, Chiedi e un’IA collegata con **Messaggi** attivi ricevono la parte utile per trovare una risposta, insieme al nome del file e all’email a cui era allegato.

- Un file è una fonte di informazioni, non diventa mai un’attività da solo.
- Segue la sua email: mantiene la stessa categoria Lavoro o Personale (una conversazione personale in una casella di lavoro resta Personale), le stesse regole e viene eliminato quando viene eliminata l’email. È protetto con crittografia quando è attiva la protezione dei messaggi.
- Se lo stesso file è presente in più email, viene letto una sola volta. I file più grandi di 10 MB, i PDF scansionati e gli altri tipi di file non vengono conservati.
- Da Outlook e dagli altri servizi di posta (IMAP) vengono letti solo i file allegati ai messaggi degli ultimi 30 giorni: queste caselle non indicano quando elimini i messaggi più vecchi.
- I file dei nuovi messaggi vengono acquisiti gradualmente in background, poi tocca ai messaggi più vecchi, dopo la prima scansione. La procedura si interrompe come [Storico](history.md). Nessuna IA li legge.

## Cosa può inviare

Un’email collegata a un’attività, solo dopo la tua approvazione. **Fallo** prepara una bozza; **Rivedi e invia** la apre, pronta per essere modificata, e non viene inviata finché non premi **Invia ora**. **Accedi con Google** chiede a Google anche l’autorizzazione per inviare. Se usi la tua app sul tuo computer, l’accesso è di sola lettura finché non configuri tu l’invio.

Nella schermata di revisione, **Da** è un selettore che compare quando Gmail consente a questa casella di inviare come un tuo alias, contrassegnato come **Miei** in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses). Una risposta a un’email ricevuta tramite quell’alias parte da lì; un nuovo messaggio parte dall’indirizzo della tua casella. Subito prima dell’invio, Gmail verifica di nuovo l’indirizzo: se non lo conferma, il messaggio non viene inviato.

La risposta viene inserita nella conversazione a cui risponde. Se viene inviata da una tua casella diversa da quella che ha ricevuto l’email, l’attività te lo segnala prima dell’invio. La risposta finisce comunque nella stessa conversazione.

Dopo l’invio di una risposta, la conversazione viene spostata dalla posta in arrivo sotto l’etichetta Posticipata per alcuni giorni (3, salvo diversa indicazione nell’attività) e poi torna nella posta in arrivo, oppure prima se qualcuno risponde. Non resta mai fuori oltre la scadenza dell’attività: torna il giorno lavorativo precedente. Se scade oggi, resta nella posta in arrivo. La schermata di revisione te lo segnala prima dell’invio. È la tua casella di posta: un’attività resta aperta anche se la risposta si limita a promettere che il lavoro verrà fatto.

Da qui puoi inviare una reazione una sola volta a un’email diretta da un indirizzo Gmail personale al tuo, se la connessione consente l’invio. Gmail la invia come risposta e non è possibile annullarla dopo la consegna. Le email di gruppo, quelle in copia nascosta e quelle protette non hanno un selettore.

## Collega Gmail

Su una Machine ospitata:

1. Apri la pagina di configurazione su app.themachine.computer/setup.
2. In **Posta e calendario**, premi **Collega Google** e accedi. Nella schermata di Google compare il nome Salesflare, l’azienda che crea The Machine.
3. Gmail e Google Calendar si collegano insieme.

Se hai creato l’account con Google e hai autorizzato Gmail e Calendar in quella schermata, si collegano automaticamente. L’invio richiede comunque la tua approvazione.

In alternativa, nella dashboard: apri **Connessioni**, poi **Email**, scegli Gmail e premi **Accedi con Google**. Al termine torni alla dashboard.

Sul tuo computer, dopo averlo [associato al tuo account](friends.md#a-machine-on-your-own-computer):

1. Nella dashboard, apri **Connessioni**, poi **Email**, e scegli Gmail.
2. Premi **Accedi con Google** e accedi nella scheda che si apre. Gmail e Google Calendar si collegano insieme.

L’associazione collega la Machine al tuo account. Per Gmail serve comunque accedere anche a Google. Se una connessione Gmail mostra **Configurazione non ancora completata**, premi **Collega Gmail** per autorizzare l’accesso. Fino ad allora resta in attesa e non viene considerata una sincronizzazione non riuscita.

Se la Machine non è associata o usi il tuo client OAuth di Google, apri **Usa la tua app** lì, oppure esegui `assistant connect gmail`. Premi **Apri Google**, accedi e incolla l’indirizzo a cui Google ti reindirizza. Si collega anche Google Calendar per lo stesso indirizzo.

Un amministratore di Google Workspace potrebbe dover autorizzare prima l’app dalla Console di amministrazione.

## Rimuovi Gmail

- Su una Machine ospitata: premi **Disconnetti** accanto all’indirizzo nella pagina di configurazione. Questo rimuove Gmail e Calendar per quell’indirizzo e la tua Machine dimentica l’accesso. Le altre tue Machine mantengono il proprio accesso. Nella dashboard, **Disconnetti ↗** in Connessioni ti porta a quella pagina. Da lì, **Riconnetti** ti permette di accedere di nuovo senza uscire dalla dashboard.
- Sul tuo computer: apri **Connessioni**, seleziona Gmail, poi **Dettagli** e **Disconnetti**. La lettura si interrompe, ma i dati già importati restano. La Machine dimentica l’accesso quando nessun altro servizio lo usa. Le altre tue Machine mantengono il proprio accesso.

## Disinstalla da Google

Nel tuo Account Google, apri Sicurezza, poi Le tue connessioni ad app e servizi di terze parti, e rimuovi Salesflare (Accedi con Google o versione ospitata) oppure la tua app.
