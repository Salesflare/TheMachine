---
title: Gmail
area: connections
summary: Legge le tue email e prepara risposte con il tuo stile. Invia un’email solo dopo la tua approvazione.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 4ed5381c46e23c62
---
## Cosa legge

Tutte le tue email: quelle degli ultimi 7 giorni al momento della connessione, poi tutte le nuove, in entrata e in uscita. Le nuove email arrivano alla tua Machine entro circa un minuto. Sono incluse anche quelle che invii, così impara come scrivi e quali promesse fai.

Le email che ricevi tramite un alias di invio mostrano l’alias come mittente. Quando Gmail segna come inviata un’email proveniente da quell’alias, la mostra come tua.

Le email di promozioni, newsletter, aggiornamenti e forum vengono prima controllate velocemente: mittente, oggetto e poche parole, molte alla volta. Se una è importante, viene letta per intero e può diventare un’attività. Non viene ignorato nulla senza averlo visto.

Una reazione con emoji di Gmail appare come una piccola emoji sotto l’email a cui reagisce, non come un’email a sé. Non richiede mai una risposta e non diventa mai un’attività.

## Cosa può inviare

Un’email da un’attività, e solo dopo la tua approvazione. **Fallo** prepara una bozza; **Rivedi e invia** la apre, pronta per essere modificata, e non viene inviata finché non premi **Invia ora**. **Accedi con Google** chiede a Google anche l’autorizzazione per inviare. Se usi la tua app sul tuo computer, l’accesso è di sola lettura finché non aggiungi tu l’invio.

Nel controllo, **Da** è un piccolo menu che compare quando Gmail permette a questa casella di inviare come un tuo alias, contrassegnato come **Miei** in **Impostazioni**, [I tuoi indirizzi](settings.md#your-addresses). Se rispondi a un’email ricevuta tramite quell’alias, la risposta parte da lì; le nuove email partono dall’indirizzo della tua casella. Subito prima dell’invio, Gmail verifica di nuovo l’indirizzo: se non lo conferma, l’email non viene inviata.

La risposta viene inserita nella conversazione dell’email a cui risponde. Se viene inviata da una casella diversa da quella che ha ricevuto l’email, l’attività te lo segnala prima dell’invio. La risposta finisce comunque nella conversazione originale.

Dopo l’invio di una risposta, la relativa conversazione scompare dalla posta in arrivo e viene spostata sotto l’etichetta Posticipata per alcuni giorni (3, salvo diversa indicazione nell’attività). Poi ricompare, o torna prima se qualcuno risponde. Non resta mai nascosta oltre la scadenza dell’attività: ricompare il giorno lavorativo precedente; se la scadenza è oggi, resta nella posta in arrivo. La schermata di controllo te lo segnala prima dell’invio. La casella è tua: se una risposta si limita a promettere che svolgerai l’attività, questa resta aperta.

## Collegala

Su una Machine ospitata:

1. Apri la pagina di configurazione all’indirizzo app.themachine.computer/setup.
2. In **Email e Calendario**, premi **Collega Google** e accedi. Nella schermata di Google compare Salesflare, l’azienda che ha creato The Machine.
3. Gmail e Google Calendar si collegano insieme.

Se ti sei registrato con Google e hai autorizzato Gmail e Calendar in quella schermata, si collegano automaticamente. Le email vengono inviate solo quando premi Invia.

Oppure, nella dashboard, apri **Connessioni**, seleziona **Email**, scegli Gmail e premi **Accedi con Google**. Al termine, torni alla dashboard.

Sul tuo computer, dopo averlo [associato al tuo account](friends.md#a-machine-on-your-own-computer):

1. Nella dashboard, apri **Connessioni**, poi **Email**, e scegli Gmail.
2. Premi **Accedi con Google** e accedi nella scheda che si apre. Gmail e Google Calendar si collegano insieme.

Se non hai associato la Machine o usi un tuo client OAuth di Google, apri **Usa la tua app** lì, oppure esegui `assistant connect gmail`. Premi **Apri Google**, accedi e poi incolla l’indirizzo a cui ti reindirizza Google. Si collega anche Google Calendar per lo stesso indirizzo.

Un amministratore di Google Workspace potrebbe dover prima autorizzare l’app nella Console di amministrazione.

## Rimuovila

- Su una Machine ospitata: premi **Disconnetti** accanto all’indirizzo nella pagina di configurazione. In questo modo rimuovi Gmail e Calendar per quell’indirizzo e la tua Machine dimentica l’accesso. Le altre tue Machine mantengono il proprio accesso. Nella dashboard, **Disconnetti ↗** in Connessioni ti porta a quella pagina. Da lì, **Riconnetti** ti permette di accedere di nuovo senza uscire dalla dashboard.
- Sul tuo computer: apri Gmail in **Connessioni**, seleziona **Dettagli** e poi **Disconnetti**. Smette di leggere le email, ma quelle già importate restano. Se nessun altro elemento usa quell’accesso Google, la Machine lo dimentica. Le altre tue Machine mantengono il proprio accesso.

## Disinstallala da Google

Nel tuo Account Google, apri Sicurezza, poi Le tue connessioni ad app e servizi di terze parti, e rimuovi Salesflare (Accedi con Google o Machine ospitata) oppure la tua app.
