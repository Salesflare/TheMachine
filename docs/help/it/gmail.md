---
title: Gmail
area: connections
summary: Legge le tue email e prepara risposte nella tua voce. Invia un’email solo dopo la tua approvazione.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 267a128db9a7acef
---
## Cosa legge

Tutte le tue email: quelle degli ultimi 7 giorni quando colleghi Gmail, poi tutte quelle nuove, in entrata e in uscita. Le nuove email arrivano alla tua Machine in circa un minuto. Vengono conteggiate anche quelle che invii, così impara come scrivi e quali promesse fai.

Le email che ricevi da un alias di invio mostrano l’alias come mittente. Quando Gmail segna come inviate quelle provenienti dall’alias, le mostra come tue.

Le email di promozioni, newsletter, aggiornamenti e forum vengono prima esaminate rapidamente: mittente, oggetto e qualche parola, spesso più email alla volta. Se una è importante, viene letta per intero e può diventare un’attività. Nessuna viene ignorata senza essere prima esaminata.

Una reazione con emoji da Gmail appare come una piccola emoji sotto l’email a cui reagisce, non come un’email a sé. Non richiede mai una risposta e non diventa mai un’attività.

## Cosa può inviare

Un’email da un’attività, e solo dopo la tua approvazione. **Fallo** prepara una bozza; **Rivedi e invia** la apre, pronta per essere modificata, e non parte nulla finché non premi **Invia ora**. **Accedi con Google** chiede a Google anche l’autorizzazione per inviare. Se usi la tua app sul tuo computer, l’accesso è di sola lettura finché non abiliti tu l’invio.

Nel riepilogo, **Da** è un selettore che compare quando Gmail consente a questa casella di inviare email usando un tuo alias, contrassegnato come **Miei** nelle Impostazioni, [I tuoi indirizzi](settings.md#your-addresses). Una risposta a un’email ricevuta tramite quell’alias parte da lì; le nuove email partono dall’indirizzo della tua casella. Subito prima dell’invio, Gmail verifica di nuovo l’indirizzo: se non lo conferma, l’email non viene inviata.

Una risposta viene inserita nella conversazione dell’email a cui risponde. Se parte da una tua casella diversa da quella che ha ricevuto l’email, l’attività te lo segnala prima dell’invio. La risposta finisce comunque nella conversazione originale.

Dopo l’invio di una risposta, la sua conversazione sparisce dalla posta in arrivo e viene contrassegnata come posticipata per alcuni giorni (3, salvo diversa indicazione nell’attività). Poi ricompare, oppure prima se qualcuno risponde. Non resta mai nascosta oltre la scadenza dell’attività: ricompare il giorno lavorativo precedente e, se la scadenza è oggi, resta nella posta in arrivo. La schermata di revisione te lo segnala prima dell’invio. Questa è la tua casella: una risposta che si limita a promettere di svolgere il lavoro lascia aperta l’attività.

Da qui puoi aggiungere una reazione una sola volta a un’email diretta, inviata da un indirizzo Gmail personale al tuo, se la connessione consente l’invio. Gmail la consegna come risposta e, una volta consegnata, non può essere ritirata. Le email di gruppo, quelle con destinatari in copia nascosta e quelle protette non hanno un selettore.

## Collega Gmail

Su una Machine ospitata:

1. Apri la pagina di configurazione su app.themachine.computer/setup.
2. In **Posta e calendario**, premi **Collega Google** e accedi. Nella schermata di Google compare Salesflare, l’azienda che sviluppa The Machine.
3. Gmail e Google Calendar si collegano insieme.

Se ti sei registrato con Google e hai autorizzato Gmail e Calendar in quella schermata, si collegano automaticamente. L’invio avviene solo quando premi Invia.

Oppure, nella dashboard: **Connessioni**, **Email**, scegli Gmail e premi **Accedi con Google**. Al termine, torni alla dashboard.

Sul tuo computer, dopo averlo [abbinato al tuo account](friends.md#a-machine-on-your-own-computer):

1. Nella dashboard, apri **Connessioni**, poi **Email** e scegli Gmail.
2. Premi **Accedi con Google** e accedi nella scheda che si apre. Gmail e Google Calendar si collegano insieme.

Se non hai abbinato la Machine o usi il tuo client OAuth di Google, apri **Usa la tua app** oppure esegui `assistant connect gmail`. Premi **Apri Google**, accedi e poi incolla l’indirizzo a cui Google ti reindirizza. Si collega anche Google Calendar per lo stesso indirizzo.

L’amministratore di Google Workspace potrebbe dover prima autorizzare l’app dalla Console di amministrazione.

## Rimuovi l’accesso

- Su una Machine ospitata: premi **Disconnetti** accanto all’indirizzo nella pagina di configurazione. Gmail e Calendar verranno scollegati per quell’indirizzo e la tua Machine dimenticherà l’accesso. Le altre Machine manterranno il proprio. Nella dashboard, **Disconnetti ↗** in Connessioni ti porta a quella pagina. Da lì, **Riconnetti** ti permette di accedere di nuovo senza uscire dalla dashboard.
- Sul tuo computer: apri **Connessioni**, seleziona Gmail, poi **Dettagli** e **Disconnetti**. La Machine smetterà di leggere le email. Quelle già importate resteranno. Se nessun’altra funzione usa quell’accesso Google, la Machine lo dimenticherà. Le altre Machine manterranno il proprio.

## Rimuovi l’app da Google

Nel tuo Account Google, apri Sicurezza, poi Le tue connessioni ad app e servizi di terze parti e rimuovi Salesflare (Accedi con Google o Machine ospitata) oppure la tua app.
