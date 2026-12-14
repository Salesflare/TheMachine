---
title: Gmail
area: connections
summary: Legge le tue email e prepara risposte con il tuo tono. Invia un’email solo dopo la tua approvazione.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py, attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 90401dd20d64c705
---
## Cosa legge

Tutte le tue email: quelle degli ultimi 7 giorni quando colleghi Gmail, poi tutte le nuove, in entrata e in uscita. Le nuove email arrivano sulla tua Machine entro circa un minuto. Vengono conteggiate anche quelle che invii, così impara come scrivi e quali promesse hai fatto.

Le email che ricevi da un alias configurato per l’invio mostrano l’alias come mittente. Quando Gmail contrassegna come inviata un’email proveniente da quell’alias, la mostra come tua.

Prima dà una rapida occhiata alle email di Promozioni, Newsletter, Aggiornamenti e Forum: mittente, oggetto e qualche parola, spesso a più email alla volta. Se una è importante, la legge per intero e può trasformarla in un’attività. Non ne tralascia nessuna senza averla vista.

Una reazione con emoji su Gmail appare come una piccola emoji sotto l’email a cui reagisce, non come un’email a sé. Non richiede mai una risposta e non diventa mai un’attività.

## File nelle tue email

La tua Machine conserva anche il testo dei file PDF, Word, Excel e PowerPoint allegati alle tue email, suddiviso in parti con l’indicazione della posizione di ciascuna: una pagina, un titolo, le celle di un foglio o una diapositiva. Quando serve, il lavoro di un’attività, Chiedi e un’IA collegata con **Messaggi** attivo ricevono la parte utile per rispondere, insieme al nome del file e all’email a cui era allegato.

- Un file è una fonte di informazioni, non diventa mai un’attività da solo.
- Segue la sua email: ha la stessa categoria Lavoro o Personale (una conversazione personale in una casella di lavoro resta Personale), segue le stesse regole e viene eliminato insieme all’email. È cifrato quando è attiva la protezione dei messaggi.
- Se lo stesso file è allegato a più email, viene letto una sola volta. I file più grandi di 10 MB, i PDF scansionati e gli altri tipi di file non vengono conservati.
- Da Outlook e dagli altri servizi email (IMAP) vengono letti solo i file delle email degli ultimi 30 giorni: queste caselle non indicano quando elimini le email più vecchie.
- I file delle nuove email arrivano gradualmente in background, poi vengono elaborati quelli delle email più vecchie, dopo il primo controllo. Il processo si interrompe come [Storico](history.md). Nessuna IA li legge.

## Cosa può inviare

Un’email generata da un’attività, e solo dopo la tua approvazione. **Fallo** prepara una bozza; **Rivedi e invia** la apre, pronta da modificare, e non viene inviata finché non premi **Invia ora**. **Accedi con Google** richiede a Google anche l’autorizzazione all’invio. Se usi la tua app sul tuo computer, l’accesso è di sola lettura finché non configuri tu l’invio.

Durante la revisione, **Da** mostra un selettore se Gmail consente a questa casella di inviare email da un tuo alias, contrassegnato come **Miei** nelle Impostazioni, in [I tuoi indirizzi](settings.md#your-addresses). Se rispondi a un’email ricevuta su quell’alias, la risposta parte da lì; le nuove email partono dall’indirizzo della tua casella. Subito prima dell’invio, Gmail verifica di nuovo: se non conferma l’indirizzo, l’email non viene inviata.

La risposta viene aggiunta alla conversazione dell’email a cui risponde. Se parte da una tua casella diversa da quella che ha ricevuto l’email, l’attività te lo segnala prima dell’invio. La risposta viene comunque aggiunta alla conversazione originale.

Dopo l’invio di una risposta, la conversazione scompare dalla posta in arrivo e resta con l’etichetta Posticipata per qualche giorno (3, salvo diversa indicazione nell’attività). Poi ricompare, oppure torna prima se qualcuno risponde. Non resta mai nascosta oltre la scadenza dell’attività: ricompare il giorno lavorativo precedente e, se la scadenza è oggi, resta nella posta in arrivo. La schermata di revisione te lo segnala prima dell’invio. Dipende dalla tua casella: una risposta che si limita a promettere di svolgere il lavoro lascia aperta l’attività.

Da qui puoi aggiungere una reazione, una sola volta, a un’email diretta da un tuo indirizzo Gmail personale al tuo, se la connessione consente l’invio. Gmail la invia come risposta e non è possibile annullarla dopo la consegna. Le email di gruppo, quelle in copia nascosta e quelle protette non mostrano il selettore.

## Collega Gmail

Su una Machine ospitata:

1. Apri la pagina di configurazione su app.themachine.computer/setup.
2. In **Posta e calendario**, premi **Collega Google** e accedi. Nella schermata di Google compare Salesflare, l’azienda che crea The Machine.
3. Gmail e Google Calendar vengono collegati insieme.

Se ti sei registrato con Google e hai autorizzato Gmail e Calendar in quella schermata, si collegano automaticamente. Le email vengono inviate solo quando premi Invia.

In alternativa, dalla dashboard: apri **Connessioni**, **Email**, seleziona Gmail e premi **Accedi con Google**. Al termine torni alla dashboard.

Sul tuo computer, dopo averla [collegata al tuo account](friends.md#a-machine-on-your-own-computer):

1. Nella dashboard, apri **Connessioni**, poi **Email**, e seleziona Gmail.
2. Premi **Accedi con Google** e accedi nella scheda che si apre. Gmail e Google Calendar vengono collegati insieme.

L’abbinamento collega la Machine al tuo account. Gmail richiede comunque un accesso Google separato. Se una connessione Gmail mostra **Configurazione non ancora completata**, premi **Collega Gmail** per autorizzarla. Fino ad allora resta in attesa e non viene considerata una sincronizzazione non riuscita.

Se la Machine non è abbinata o usi il tuo client OAuth Google, apri **Usa la tua app** lì oppure esegui `assistant connect gmail`. Premi **Apri Google**, accedi e incolla l’indirizzo a cui Google ti reindirizza. Verrà collegato anche Google Calendar per lo stesso indirizzo.

Un amministratore di Google Workspace potrebbe dover autorizzare prima l’app nella Console di amministrazione.

## Rimuovi Gmail

- Su una Machine ospitata: premi **Disconnetti** accanto all’indirizzo nella pagina di configurazione. Gmail e Calendar verranno rimossi per quell’indirizzo e la tua Machine dimenticherà l’accesso. Le altre tue Machine manterranno il proprio. Nella dashboard, **Disconnetti ↗** in Connessioni ti porta a quella pagina. Con **Riconnetti** puoi accedere di nuovo senza uscire dalla dashboard.
- Sul tuo computer: apri **Connessioni**, seleziona Gmail, apri **Dettagli** e poi premi **Disconnetti**. La lettura si interrompe. I contenuti già importati restano. La Machine dimentica l’accesso Google quando non ci sono più altre connessioni che lo usano. Le altre tue Machine manterranno il proprio.

## Disinstalla l’app da Google

Nel tuo Account Google, apri Sicurezza, poi Le tue connessioni ad app e servizi di terze parti, e rimuovi Salesflare (Accedi con Google o versione ospitata) oppure la tua app.
