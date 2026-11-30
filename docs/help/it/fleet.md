---
title: Fleet
area: fleet
summary: Una Fleet di lavoro per il tuo team, una Fleet di famiglia per casa. Le Machine collaborano secondo le tue regole di condivisione.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: c8c567c70df23b40
---
Una Fleet permette alla tua Machine di collaborare con le Machine del tuo team, della tua famiglia o dei tuoi amici tramite The Machine Network. Quello che si comunicano è crittografato end-to-end e la tua Machine risponde solo secondo le tue regole.

## Tipi di Fleet

- **Fleet di lavoro**: il tuo team. Passa il lavoro, chiedi **chi conosce qualcuno**, ricevi presentazioni e un brief del team.
- **Fleet di famiglia**: fino a 6 persone. Quando tutti sono liberi, attività e programmi condivisi e domande alle Machine degli altri. È gratuita; le Machine ospitate al suo interno hanno una tariffa famiglia. Vedi [Famiglia](family.md).
- **Amici**: chiunque usi The Machine, una persona alla volta. È gratis. Vedi [Amici](friends.md).

## La scheda Fleet

La scheda appare quando entri in una Fleet. Mostra un riquadro per ogni Fleet, poi Amici, Network, Condivisione e Movimenti. I proprietari e gli amministratori vedono anche **Gestisci**; una Fleet di lavoro che condivide il proprio Graph mostra anche **Cosa è condiviso**.

## Costi, uscita e creazione di una Fleet

Sotto il nome di ogni Fleet, **Quanto costa** mostra i posti, chi paga la tua Machine e, per il proprietario, la carta e le fatture della Fleet. **Lascia questa Fleet** ti fa uscire dalla Fleet; il proprietario deve prima passare il ruolo a qualcun altro. **Crea un’altra Fleet** ne crea una nuova.

Ogni voce apre la sezione corrispondente del tuo account. Se il prezzo cambia, prima ti mostra l’importo da confermare. Su una Machine ospitata da te, si apre il tuo account in una nuova scheda, dove devi accedere.

Quando esci da una Fleet di lavoro, la tua Machine elimina i dati di lavoro dell’azienda e ciò che ha imparato da essi. Le informazioni che riguardano solo il tuo modo di lavorare, senza fare riferimento all’azienda, restano per 7 giorni in **Dal lavoro che hai lasciato**, nella sezione Apprendimento: puoi tenerle o rimuoverle. Quelle incerte vengono eliminate insieme al resto.

## Chiedi alla tua Fleet

Fai una domanda come «chi conosce qualcuno in Acme?» dalla scheda Fleet oppure seleziona **Chiedi alla Fleet** su un’organizzazione nel [Graph](graph.md). La Machine di ogni collega risponde secondo le proprie regole di condivisione e, se previsto, prima chiede il permesso.

Per tutto il resto, usa **Chiedi qualsiasi cosa** nel riquadro della tua Fleet di lavoro. Ogni collega riceve una bozza di risposta basata sui propri account di lavoro, ma non viene condivisa finché non la invia. La bozza tiene conto solo di ciò che ha scritto o delle riunioni a cui ha partecipato. Le email solo ricevute, come una newsletter o un messaggio in CC, risultano tra i contenuti trovati, ma non generano bozze.

## Risposte automatiche in una Fleet di lavoro

In una Fleet di lavoro Standard, la tua Machine risponde automaticamente a tre tipi di domande dei colleghi: **chi conosce qualcuno**, **contesto delle riunioni** («chi è questa persona invitata?») e **chi gestisce le email condivise**. Usa solo le informazioni già condivise con il team nel [Graph del team](team-graph.md), mai conversazioni private, personali o sensibili. Ogni risposta appare nella scheda Fleet, sotto **Movimenti**.

Per disattivare una risposta, imposta **Mai** in **Condivisione**. Una regola impostata su **Chiedimi prima** funziona come **Sempre**, tranne dopo un ripristino senza un registro di cui la Machine possa fidarsi: in quel caso resta su **Chiedimi prima** finché non selezioni **Tieni** o **Rimetti** in **Backup**. Quando la condivisione del Graph del team è disattivata, le domande su chi conosce qualcuno e sul contesto delle riunioni ti vengono rivolte prima.

Le Fleet di lavoro prudenti, Amici e Fleet di famiglia continuano a chiederti prima. Le presentazioni, i passaggi di lavoro e le domande gratuite seguono le proprie regole.

## Apprendimenti del team

La tua Machine annota come lavora il team, basandosi sulle conversazioni con i clienti già condivise nel Graph del team, al massimo una volta al giorno. Per esempio: «Le richieste di rimborso ricevono risposta dalla casella dell’assistenza usando il modello per i rimborsi». Gli apprendimenti appaiono nel riquadro della tua Fleet di lavoro, sotto **Apprendimenti del team**, e sono visibili a tutti nella Fleet. Ognuno viene registrato sotto **Movimenti**. Non viene chiesto il permesso a nessuno.

- Solo conversazioni a cui ha partecipato qualcuno del team. Mai conversazioni private, personali o sensibili.
- Solo informazioni valide per più clienti: un processo, uno strumento, uno stile di scrittura o chi si occupa di cosa. Mai informazioni su un singolo cliente, feedback sul tuo prodotto o nomi, indirizzi, numeri e citazioni.
- Gli apprendimenti incerti vengono scartati.

Quando prepara un’attività di lavoro per questa azienda, la tua Machine usa gli apprendimenti pertinenti. I tuoi fatti, le tue regole e le tue skill hanno la precedenza, e le attività personali non li usano mai. Se un’attività usa un apprendimento, lo indica, per esempio: «Usato un apprendimento del team: i rimborsi partono dalla casella dell’assistenza». Seleziona **Rimuovi** per eliminarlo per tutta la Fleet.

Chiunque faccia parte della Fleet può **Rimuovi** un apprendimento: scompare per tutti e non viene creato di nuovo. Per impedirlo, disattiva **Proponi di condividere apprendimenti** in Impostazioni, Sicurezza. Le Fleet di lavoro prudenti non ricevono apprendimenti.

## Brief del team

Seleziona **Giornaliero** o **Settimanale** per **Brief del team** nella scheda Fleet, sotto **Condivisione**. La tua Machine chiede quindi alle Machine dei colleghi conteggi e date. Ciò che richiede la tua attenzione compare in Attività, sotto Lavoro: un cliente in attesa di un collega, un’azienda inattiva da almeno due settimane, due persone del team che scrivono agli stessi contatti o una riunione condivisa.

- Un’attività indica chi è in attesa, da quando, cosa ha chiesto e cosa è in gioco, per esempio un progetto ancora aperto. Se non c’è nulla di specifico da segnalare, resta una voce nel brief e non diventa un’attività.
- L’azienda e i colleghi rimandano alle rispettive pagine. **Dettagli** mostra cosa hanno scritto (selezionalo per leggerlo), cosa è in gioco, chi del team è in contatto e le conversazioni più recenti, solo quelle condivise dal [Graph del team](team-graph.md).
- Se ciò che hanno scritto si trova solo nelle email di un collega, l’attività indica a chi chiedere.
- **Chiedi al team** invia ai colleghi una domanda precompilata sull’argomento. Le risposte compaiono nell’attività.
- **Non serve** chiude l’attività e il brief ne tiene conto. Ricompare solo se ci sono novità.
- Quando qualcuno risponde o se ne occupa, l’attività si chiude automaticamente. Se riguarda un’azienda per cui hai già un’attività, viene aggiunta a quella.

## Richieste di brief

Ogni mattina, un collega che ha attivato il brief del team chiede alla tua Machine conteggi e date. In una Fleet di lavoro, la tua Machine risponde automaticamente usando solo le informazioni già condivise nel [Graph del team](team-graph.md), e non risponde quando la condivisione del Graph del team è disattivata. Ogni risposta appare nella scheda Fleet, sotto **Movimenti**, mai come attività o notifica.

Per interrompere la condivisione, disattiva **Condividi i miei fatti del brief con il team** nella scheda Fleet, sotto **Condivisione**. Nel brief dei colleghi apparirai come persona che non ha risposto.

In una Fleet prudente, le richieste restano nella scheda Fleet, sotto **Richieste di brief**. Puoi scegliere **Condividi una volta**, **Condividi sempre**, **Rifiuta** o **Mai**. Non viene condiviso nulla finché non scegli. Le richieste senza risposta scadono.

## Graph del team

In una Fleet di lavoro, il lavoro con i clienti viene condiviso con il team dopo che l’hai controllato. Vedi [Graph del team](team-graph.md).

## Connessioni condivise

Il proprietario o un amministratore può collegare Stripe o Intercom una volta e condividerlo con il team da **Connessioni condivise** nella scheda Fleet. I colleghi possono consultarlo, ma non modificarlo, e vedono chi l’ha condiviso. Solo gli amministratori possono modificarlo o interromperne la condivisione. Vedi [Stripe](stripe.md) e [Intercom](intercom.md).

## A cosa risponde la tua Machine

Imposta le regole per ogni Fleet nel riquadro Condivisione. Vedi [Regole di condivisione](sharing-rules.md). In **Impostazioni** trovi una scorciatoia: **Regole Fleet**.

## Accesso aziendale

Consenti ai colleghi di entrare con il proprio account aziendale. In una Fleet di lavoro ospitata, il proprietario o un amministratore che ha effettuato l’accesso con Google Workspace o Microsoft 365 può attivare **Accesso aziendale** nella pagina Account.

I colleghi che accedono con il dominio aziendale vedono **Chiedi di entrare**. Il proprietario o un amministratore deve **Approva** ogni richiesta. Gli account Gmail e Outlook.com personali non sono validi.

Quando rimuovi qualcuno dalla Fleet, la persona viene disconnessa ovunque.

Per entrare in una Fleet, crearne una o associare una Machine sul tuo computer, vedi [Piani e fatturazione](plans-and-billing.md) e [Amici e Network](friends.md).

## Per proprietari e amministratori

**Gestisci** nella scheda Fleet mostra tutte le Fleet che gestisci, con le persone, i ruoli e gli inviti. Su una Machine ospitata puoi invitare persone, modificare i ruoli, rimuovere persone e rispondere alle richieste di accesso direttamente da qui. Se una modifica influisce sul prezzo, si apre il tuo account per consentirti di confermarla. Su una Machine ospitata da te, puoi vedere chi ne fa parte e aprire le impostazioni della Fleet nel tuo account, dove gestisci le persone e gli inviti.

**Impostazioni della Fleet**, sotto il nome di ogni Fleet nel relativo riquadro e in Gestisci, apre le impostazioni della Fleet nel tuo account: connessioni condivise, sicurezza, accesso aziendale, quali Machine rispondono e queste due sezioni:

- **Rimossi di recente**: tutte le persone rimosse o che hanno lasciato la Fleet. «Rimozione confermata» significa che la loro Machine ha eliminato i dati di lavoro e che sono state disconnesse ovunque. Fino a quel momento, compare **In attesa** e il motivo.
- **Movimenti**: chi ha fatto cosa e quando, inclusi inviti, ingressi, rimozioni, ruoli, Machine ospitate, fatturazione, connessioni condivise e approvazioni. Mostra anche ogni volta che il team di assistenza ha letto il report della Machine di un membro o i relativi log. Non mostra mai il contenuto dei messaggi. **Scarica CSV** esporta i dati, conservati per 12 mesi.

**Chiedimi prima di avviare la Machine di un membro**, per il proprietario: se attiva, la Machine di un nuovo membro attende la tua approvazione, anche in una Fleet gratuita. Se disattiva, in una Fleet gratuita la Machine si avvia subito e ricevi una notifica. Una Machine a pagamento attende sempre che tu ne confermi l’importo.

Dopo **Interrompi condivisione**, la connessione condivisa mostra «Rimozione confermata» quando tutte le Machine ne hanno perso l’accesso.
