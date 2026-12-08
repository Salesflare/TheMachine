---
title: Gmail
area: connections
summary: Legge la tua posta e prepara bozze di risposta con il tuo stile. Invia un’email solo dopo la tua approvazione.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: e7ded62932a048af
---
## Cosa legge

Tutta la tua posta: gli ultimi 7 giorni al momento della connessione, poi tutti i nuovi messaggi, in entrata e in uscita. La nuova posta arriva alla tua Machine entro circa un minuto. Vengono conteggiati anche i messaggi che invii, così impara come scrivi e cosa hai promesso.

Prima dà una rapida occhiata a promozioni, newsletter, messaggi di Aggiornamenti e Forum: mittente, oggetto e qualche parola, molti messaggi alla volta. Se uno è importante, lo legge per intero e può trasformarlo in un’attività. Non viene saltato nulla senza averlo prima visto.

## Cosa può inviare

Un’email da un’attività, e solo dopo la tua approvazione. **Fallo** prepara una bozza; **Rivedi e invia** la apre pronta da modificare, e non viene inviato nulla finché non premi **Invia ora**. **Accedi con Google** chiede anche a Google l’autorizzazione a inviare. Se usi la tua app sul tuo computer, l’accesso è di sola lettura finché non configuri l’invio.

Nel riepilogo, **Da** è un piccolo selettore che compare quando Gmail consente a questa casella di inviare messaggi come uno dei tuoi alias, quello contrassegnato con **Miei** in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses). Le risposte ai messaggi ricevuti su quell’alias partono da lì; i nuovi messaggi partono dall’indirizzo della tua casella. Subito prima dell’invio, Gmail verifica di nuovo l’indirizzo: se non lo conferma, il messaggio non viene inviato.

Una risposta viene inserita nella conversazione dell’email a cui risponde. Se parte da una casella diversa da quella che ha ricevuto l’email, l’attività te lo segnala prima dell’invio. La risposta finisce comunque nella conversazione originale.

Dopo l’invio di una risposta, la conversazione scompare dalla posta in arrivo per alcuni giorni, con l’etichetta Posticipati (3 giorni, a meno che l’attività non indichi diversamente), poi ricompare; può tornare prima se qualcuno risponde. Non resta mai nascosta oltre la scadenza dell’attività: ricompare il giorno lavorativo precedente e, se l’attività scade oggi, resta nella posta in arrivo. Il riepilogo te lo segnala prima dell’invio. Questa è la tua casella di posta: una risposta che si limita a promettere che il lavoro verrà fatto lascia aperta l’attività.

## Collegala

Su una Machine ospitata:

1. Apri la pagina di configurazione su app.themachine.computer/setup.
2. In **Posta e Calendario**, premi **Collega Google** e accedi. Nella schermata di Google compare Salesflare, l’azienda che ha creato The Machine.
3. Gmail e Google Calendar si collegano entrambi.

Se ti sei registrato con Google e hai autorizzato Gmail e Calendar in quella schermata, si collegano automaticamente. I messaggi vengono inviati solo quando premi Invia.

In alternativa, dalla dashboard: **Connessioni**, **Email**, seleziona Gmail e premi **Accedi con Google**. Al termine, torni alla dashboard.

Sul tuo computer, dopo averlo [associato al tuo account](friends.md#a-machine-on-your-own-computer):

1. Nella dashboard, apri **Connessioni**, poi **Email** e seleziona Gmail.
2. Premi **Accedi con Google** e accedi nella scheda che si apre. Gmail e Google Calendar si collegano entrambi.

Se non è associata o usi il tuo client OAuth di Google, apri **Usa la tua app** oppure esegui `assistant connect gmail`. Premi **Apri Google**, accedi e incolla l’indirizzo a cui ti reindirizza Google. Si collega anche Google Calendar per lo stesso indirizzo.

Un amministratore di Google Workspace potrebbe dover autorizzare prima l’app nella Console di amministrazione.

## Rimuovila

- Su una Machine ospitata: premi **Disconnetti** accanto all’indirizzo nella pagina di configurazione. Gmail e Calendar vengono rimossi per quell’indirizzo e la tua Machine dimentica l’accesso. Le altre Machine conservano il proprio. Dalla dashboard, **Disconnetti ↗** in Connessioni ti porta alla pagina. **Riconnetti** da lì ti fa accedere di nuovo senza uscire dalla dashboard.
- Sul tuo computer: apri **Connessioni**, seleziona Gmail, poi **Dettagli** e **Disconnetti**. La lettura si interrompe. I dati già importati restano. Se nessun’altra integrazione usa quell’accesso Google, la tua Machine lo dimentica. Le altre Machine conservano il proprio.

## Rimuovila da Google

Nel tuo Account Google, apri Sicurezza, poi Le tue connessioni con app e servizi di terze parti e rimuovi Salesflare (Accedi con Google o la versione ospitata) oppure la tua app.
