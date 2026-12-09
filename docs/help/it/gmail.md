---
title: Gmail
area: connections
summary: Legge le tue email e prepara risposte con il tuo stile. Invia un’email solo dopo la tua approvazione.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 49def3a68bd6bd92
---
## Cosa legge

Tutte le tue email: quelle degli ultimi 7 giorni quando colleghi l’account, poi tutte le nuove, in entrata e in uscita. Le nuove email arrivano sulla tua Machine in circa un minuto. Vengono conteggiate anche quelle che invii, così impara come scrivi e quali promesse hai fatto.

Per prima cosa dà una rapida occhiata alle email di Promozioni, newsletter, Aggiornamenti e Forum: mittente, oggetto e qualche parola, anche a molte email alla volta. Se una è importante, la legge per intero e può trasformarla in un’attività. Non ne salta nessuna senza averla vista.

Una reazione emoji di Gmail compare come una piccola emoji sotto l’email a cui reagisce, non come un’email a sé. Non richiede mai una risposta e non diventa mai un’attività.

## Cosa può inviare

Un’email a partire da un’attività, e solo dopo la tua approvazione. **Fallo** prepara una bozza; **Rivedi e invia** la apre, pronta per essere modificata, e non viene inviata finché non premi **Invia ora**. **Accedi con Google** chiede a Google anche l’autorizzazione per inviare. Se usi la tua app sul tuo computer, l’accesso è di sola lettura finché non configuri tu l’invio.

**Da** nella schermata di revisione è un selettore che compare quando Gmail consente a questa casella di inviare email usando un tuo alias, uno contrassegnato **Miei** nelle **Impostazioni**, [I tuoi indirizzi](settings.md#your-addresses). Se rispondi a un’email ricevuta a quell’alias, la risposta parte da lì; le nuove email partono dall’indirizzo della tua casella. Subito prima dell’invio, Gmail verifica di nuovo l’indirizzo: se non lo conferma, l’email non viene inviata.

La risposta viene inserita nella conversazione dell’email a cui risponde. Se la invii da una casella diversa da quella che ha ricevuto l’email, l’attività te lo segnala prima dell’invio. La risposta finirà comunque nella loro conversazione.

Dopo l’invio di una risposta, la conversazione scompare dalla posta in arrivo e viene spostata sotto l’etichetta Posticipati per alcuni giorni (3, a meno che l’attività non indichi diversamente). Poi ricompare, oppure torna prima se qualcuno risponde. Non resta mai nascosta oltre la scadenza dell’attività: ricompare il giorno lavorativo precedente. Se la scadenza è oggi, resta nella posta in arrivo. La schermata di revisione te lo segnala prima dell’invio. È così che funziona la tua casella: una risposta che si limita a promettere di svolgere il lavoro lascia aperta l’attività.

## Collegala

Su una Machine ospitata:

1. Apri la pagina di configurazione su app.themachine.computer/setup.
2. In **Posta e calendario**, premi **Collega Google** e accedi. Nella schermata di Google compare Salesflare, l’azienda che ha creato The Machine.
3. Gmail e Google Calendar si collegano insieme.

Se ti sei registrato con Google e hai autorizzato Gmail e Calendar in quella schermata, si collegano automaticamente. Le email vengono inviate solo quando premi **Invia**.

Oppure, dalla dashboard: **Connessioni**, **Email**, scegli Gmail e premi **Accedi con Google**. Al termine, torni alla dashboard.

Sul tuo computer, dopo averlo [associato al tuo account](friends.md#a-machine-on-your-own-computer):

1. Nella dashboard, apri **Connessioni**, poi **Email** e scegli Gmail.
2. Premi **Accedi con Google** e accedi nella scheda che si apre. Gmail e Google Calendar si collegano insieme.

Se non hai associato la Machine o usi il tuo client OAuth Google, apri **Usa la tua app** oppure esegui `assistant connect gmail`. Premi **Apri Google**, accedi e incolla l’indirizzo a cui ti reindirizza Google. Si collega anche Google Calendar per lo stesso indirizzo.

L’amministratore di Google Workspace potrebbe dover autorizzare prima l’app dalla Console di amministrazione.

## Rimuovila

- Su una Machine ospitata: premi **Disconnetti** accanto all’indirizzo nella pagina di configurazione. Gmail e Calendar vengono rimossi per quell’indirizzo e la tua Machine dimentica l’accesso. Le altre tue Machine mantengono il proprio accesso. Nella dashboard, **Disconnetti ↗** in Connessioni ti porta a quella pagina. Da lì, **Riconnetti** ti permette di accedere di nuovo senza uscire dalla dashboard.
- Sul tuo computer: apri **Connessioni**, seleziona Gmail, poi **Dettagli** e **Disconnetti**. La Machine smette di leggere le email. I contenuti già importati restano. Se nessun’altra app usa quell’accesso Google, la Machine lo dimentica. Le altre tue Machine mantengono il proprio accesso.

## Disinstallala da Google

Nel tuo Account Google, apri Sicurezza, poi Le tue connessioni ad app e servizi di terze parti, e rimuovi Salesflare (Accedi con Google o Machine ospitata) oppure la tua app.
