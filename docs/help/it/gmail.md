---
title: Gmail
area: connections
summary: Legge le tue email e prepara bozze di risposta con il tuo stile. Invia un’email solo dopo la tua approvazione.
covers: connector:gmail
code: onboarding.py, machine/sources/google_api.py, next_actions.py, machine/search/attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: c7d1546a0af4a304
---
## Cosa legge

Tutte le tue email: quelle degli ultimi 7 giorni quando colleghi Gmail, poi tutte le nuove, in entrata e in uscita. Le nuove email arrivano sulla tua Machine nel giro di un minuto. Conta anche la posta che invii, così impara come scrivi e quali promesse fai.

Le email che ricevi da un alias di invio mostrano l’alias come mittente. Quando Gmail le contrassegna come inviate da quell’alias, risultano inviate da te.

Le email di promozioni, newsletter, aggiornamenti e forum vengono prima esaminate rapidamente: mittente, oggetto e qualche parola, molte alla volta. Se una è importante, viene letta per intero e può diventare un’attività. Nessuna viene ignorata senza essere esaminata.

Una reazione con emoji di Gmail appare come una piccola emoji sotto l’email a cui reagisce, non come un’email a sé. Non richiede mai una risposta e non diventa mai un’attività.

## File nelle tue email

La tua Machine conserva anche il testo dei file PDF, Word, Excel e PowerPoint allegati alle tue email, suddiviso in parti e con l’indicazione della posizione di ciascuna: una pagina, un titolo, le celle di un foglio o una diapositiva. Il lavoro di un’attività, Chiedi e un’IA collegata con **Messaggi** attivi ricevono la parte pertinente, insieme al nome del file e all’email a cui era allegato.

- Un file è una fonte di informazioni, non diventa mai un’attività da solo.
- Segue la sua email: mantiene la stessa categoria Lavoro o Personale (una conversazione personale in una casella di lavoro resta Personale), le stesse regole e viene eliminato insieme all’email. È crittografato quando è attiva la protezione dei messaggi.
- Se lo stesso file è presente in più email, viene letto una sola volta. I file più grandi di 10 MB, i PDF scansionati e gli altri tipi di file non vengono conservati.
- Da Outlook e dagli altri servizi email (IMAP) vengono letti solo i file allegati alle email degli ultimi 30 giorni: queste caselle non indicano quando elimini le email più vecchie.
- I file delle nuove email vengono elaborati in background, pochi alla volta, poi tocca a quelli delle email più vecchie, dopo la prima occhiata. L’elaborazione si interrompe come [Storico](history.md). Nessuna IA li legge.

## Cosa può inviare

Un’email da un’attività, solo dopo la tua approvazione. **Fallo** prepara una bozza; **Rivedi e invia** la apre, pronta per essere modificata, e non viene inviata finché non premi **Invia ora**. **Accedi con Google** chiede a Google anche il permesso di inviare email. Se usi la tua app sul tuo computer, l’accesso consente solo la lettura finché non aggiungi tu la funzione di invio.

Durante la revisione, **Da** mostra un piccolo selettore se Gmail consente a questa casella di inviare email come un tuo alias, contrassegnato come **Miei** in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses). Se rispondi a un’email ricevuta a quell’alias, la risposta parte da lì; le nuove email partono dall’indirizzo della tua casella. Subito prima dell’invio, Gmail verifica di nuovo l’indirizzo: se non lo conferma, l’email non viene inviata.

La risposta viene aggiunta alla conversazione dell’email a cui rispondi. Se la invii da una tua casella diversa da quella che ha ricevuto l’email, l’attività te lo segnala prima dell’invio. La risposta viene comunque aggiunta alla loro conversazione.

Dopo l’invio di una risposta, la conversazione lascia la posta in arrivo e viene spostata per qualche giorno sotto l’etichetta Posticipati (3 giorni, a meno che l’attività non indichi diversamente). Poi torna nella posta in arrivo, o prima se qualcuno risponde. Non resta mai fuori oltre la scadenza dell’attività: torna il giorno lavorativo precedente; se la scadenza è oggi, resta nella posta in arrivo. La revisione te lo segnala prima dell’invio. È la tua casella: una risposta che si limita a fare una promessa non chiude l’attività.

Puoi inviare una reazione da qui una sola volta, a un’email diretta da un indirizzo Gmail personale a cui puoi rispondere dalla tua connessione. Gmail la invia come risposta e non è possibile annullarla dopo la consegna. Le email di gruppo, quelle in copia nascosta e quelle protette non hanno un selettore.

## Collegalo

Su una Machine ospitata:

1. Apri la pagina di configurazione all’indirizzo app.themachine.computer/setup.
2. In **Posta e calendario**, premi **Collega Google** e accedi. Nella schermata di Google compare Salesflare, l’azienda che crea The Machine.
3. Gmail e Google Calendar si collegano insieme.

Se ti sei registrato con Google e in quella schermata hai autorizzato Gmail e Calendar, si collegano automaticamente. L’invio avviene solo con la tua approvazione.

Oppure, nella dashboard: **Connessioni**, **Email**, scegli Gmail e premi **Accedi con Google**. Al termine torni alla dashboard.

Sul tuo computer, dopo averlo [abbinato al tuo account](friends.md#a-machine-on-your-own-computer):

1. Nella dashboard, apri **Connessioni**, poi **Email** e scegli Gmail.
2. Premi **Accedi con Google** ed effettua l’accesso nella scheda che si apre. Gmail e Google Calendar si collegano insieme.

L’abbinamento collega la Machine al tuo account. Gmail richiede comunque un accesso Google separato. Se una connessione a Gmail mostra **Configurazione non ancora completata**, premi **Collega Gmail** per autorizzarla. Fino ad allora resta in attesa e non viene conteggiata come sincronizzazione non riuscita.

Preferisci non abbinarla? Usa il tuo client OAuth di Google: apri **Usa la tua app** lì oppure esegui `assistant connect gmail`. Premi **Apri Google** e accedi. Si collega anche Google Calendar per lo stesso indirizzo.

Nell’app di The Machine, sul telefono o sul computer, e in un browser sul computer della Machine, la configurazione prosegue automaticamente dopo che hai autorizzato l’accesso.

In un altro browser, premi **Apri nell’app di The Machine**: la configurazione continua lì e la pagina che hai lasciato si aggiorna da sola. Non hai l’app su questo dispositivo? Premi **Scarica l’app** oppure **Incolla un indirizzo invece**: autorizza l’accesso, poi copia l’indirizzo della pagina che non si apre e incollalo nella dashboard.

Hai chiuso la pagina di Google o hai ripreso più tardi? La configurazione è ancora aperta: premi **Apri di nuovo Google**.

Un amministratore di Google Workspace potrebbe dover autorizzare prima l’app dalla Console di amministrazione.

## Rimuovilo

- Su una Machine ospitata: premi **Disconnetti** accanto all’indirizzo nella pagina di configurazione. Gmail e Calendar vengono rimossi per quell’indirizzo e la tua Machine dimentica l’accesso. Le altre tue Machine mantengono il proprio. Nella dashboard, **Disconnetti ↗** in Connessioni ti porta a quella pagina. **Riconnetti** da lì ti fa accedere di nuovo senza uscire dalla dashboard.
- Sul tuo computer: apri **Connessioni**, seleziona Gmail, poi **Dettagli** e **Disconnetti**. La lettura si interrompe. I contenuti già importati restano. La Machine dimentica l’accesso Google quando nessun altro servizio lo usa. Le altre tue Machine mantengono il proprio.

## Rimuovi l’app da Google

Nel tuo Account Google, apri Sicurezza, poi Le tue connessioni ad app e servizi di terze parti, e rimuovi Salesflare (Accedi con Google o una Machine ospitata) oppure la tua app.
