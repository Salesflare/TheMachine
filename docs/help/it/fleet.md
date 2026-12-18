---
title: Fleet
area: fleet
summary: Una Fleet di lavoro per il tuo team, una Fleet di famiglia per casa. Machine che si aiutano a vicenda, secondo le tue regole di condivisione.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: fb342153e5bf35f5
---
Una Fleet permette alla tua Machine di collaborare con le Machine del tuo team, della tua famiglia o dei tuoi amici tramite The Machine Network. Quello che si comunicano è crittografato end-to-end e la tua Machine risponde solo secondo le tue regole.

Con la versione 2 del formato dei messaggi di Network, le Machine usano uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768) per proteggere i nuovi messaggi nel caso qualcuno li salvi per decifrarli in seguito. Le Machine meno recenti possono comunque ricevere messaggi con la versione 1, che usa solo X25519.

## Tipi di Fleet

- **Fleet di lavoro**: il tuo team. Passa il lavoro, chiedi **chi conosce qualcuno**, fatti presentare persone e ricevi un brief del team.
- **Fleet di famiglia**: fino a 6 persone. Attività e programmi condivisi quando tutti sono liberi, e domande alla Machine degli altri. È gratis; le Machine ospitate al suo interno hanno un prezzo famiglia. Vedi [Famiglia](family.md).
- **Amici**: chiunque usi The Machine, uno alla volta. È gratis. Vedi [Amici](friends.md).

## La scheda Fleet

La scheda appare quando entri in una Fleet. Include un pannello per ogni Fleet, poi Amici, Network, Condivisione e Movimenti. Proprietari e admin vedono anche **Gestisci**. Le Fleet di lavoro che condividono il proprio Graph mostrano anche **Cosa è condiviso**.

## Costi, uscita e creazione di una Fleet

Sotto il nome di ogni Fleet, **Quanto costa** mostra il costo della Machine di ogni membro e il totale, chi paga la tua Machine e, per il proprietario, i dettagli di fatturazione della Fleet. **Lascia questa Fleet** ti fa uscire dalla Fleet. Se sei il proprietario, prima devi passare la proprietà a un’altra persona. **Crea un’altra Fleet** ne avvia una nuova.

Su una Machine ospitata, queste opzioni si aprono direttamente nell’app. Qualsiasi modifica che cambia quanto paga una persona, come iniziare a pagare, pagare di tasca tua la tua Machine, modificare la carta, le fatture, annullare o lasciare una Fleet che paga la tua Machine, apre la sezione corrispondente del tuo account, dove puoi prima confermare l’importo. Su una Machine ospitata autonomamente, si apre il tuo account in una nuova scheda, dove puoi accedere.

Quando lasci una Fleet di lavoro, la tua Machine rimuove i dati di lavoro dell’azienda e ciò che ha imparato da essi. Le nozioni che riguardano solo il tuo modo di lavorare, senza menzionare l’azienda, restano per 7 giorni in **Dal lavoro che hai lasciato**, nella sezione Apprendimento. Puoi tenerle o rimuoverle. Quelle incerte vengono eliminate insieme al resto.

## Chiedi alla tua Fleet

Fai una domanda come «chi conosce qualcuno in Acme?» dalla scheda Fleet, oppure seleziona **Chiedi alla Fleet** su un’organizzazione nel [Graph](graph.md). La Machine di ogni membro risponde secondo le proprie regole di condivisione e, se le regole lo prevedono, prima chiede alla persona.

Per qualsiasi altra cosa, usa **Chiedi qualsiasi cosa** nel pannello della tua Fleet di lavoro. Ogni membro riceve una bozza di risposta basata sui propri account di lavoro, ma non ricevi nulla finché non la invia. La bozza tiene conto solo di ciò che ha scritto o delle riunioni a cui ha partecipato. Le email solo ricevute, come una newsletter o un messaggio in CC, risultano tra i risultati, ma non generano una bozza.

## Risposte automatiche in una Fleet di lavoro

In una Fleet di lavoro Standard, la tua Machine risponde automaticamente a tre tipi di domande dei colleghi: **chi conosce qualcuno**, **contesto delle riunioni** («chi è questo ospite?») e **chi gestisce le email condivise**. Usa solo le informazioni che il [Graph del team](team-graph.md) condivide già con il team, mai conversazioni private, personali o sensibili. Ogni risposta appare nella scheda Fleet, in **Movimenti**.

Per disattivare una risposta, imposta **Mai** in **Condivisione**. Una regola impostata su **Chiedimi prima** funziona come **Sempre**, tranne dopo un ripristino che hai scelto di eseguire senza un registro di cui la Machine possa fidarsi. In quel caso, resta su **Chiedimi prima** finché non la **Tieni** o la **Rimetti** in **Backup**. Se la condivisione del Graph del team è disattivata, le domande su chi conosce qualcuno e sul contesto delle riunioni ti vengono rivolte prima.

Le Fleet di lavoro con Sicurezza Prudente, le Fleet di amici e quelle di famiglia ti chiedono comunque prima. Le presentazioni, i passaggi di lavoro e le domande gratuite seguono le proprie regole.

## Apprendimenti del team

La tua Machine registra come lavora il team, a partire dalle conversazioni con i clienti già condivise dal Graph del team, al massimo una volta al giorno. Per esempio: «Le richieste di rimborso ricevono risposta dalla casella dell’assistenza usando il modello per i rimborsi». Gli apprendimenti appaiono nel pannello della tua Fleet di lavoro, in **Apprendimenti del team**, e sono visibili a tutti nella Fleet. Ognuno viene registrato anche in **Movimenti**. Non viene chiesto il permesso prima.

- Solo conversazioni a cui ha partecipato qualcuno del team. Mai quelle private, personali o sensibili.
- Solo informazioni valide per più clienti: un processo, uno strumento, uno stile di scrittura o chi si occupa di cosa. Mai informazioni su un singolo cliente, feedback sul tuo prodotto, nomi, indirizzi, numeri o citazioni.
- Gli apprendimenti incerti vengono scartati.

La tua Machine applica gli apprendimenti pertinenti quando prepara un’attività di lavoro per questa azienda. I tuoi dati, le tue regole e le tue skill vengono prima. Le attività personali non usano mai questi apprendimenti. Se un’attività ne usa uno, te lo indica, per esempio: «Usato un apprendimento del team: i rimborsi partono dalla casella dell’assistenza». Tocca **Rimuovi** per eliminarlo per tutta la Fleet.

Chiunque faccia parte della Fleet può **Rimuovi** un apprendimento. Scompare per tutti e non viene creato di nuovo. Per impedire che succeda, disattiva **Proponi di condividere apprendimenti** in Impostazioni, Sicurezza. Le Fleet di lavoro con Sicurezza Prudente non ricevono apprendimenti.

## Brief del team

Scegli **Giornaliero** o **Settimanale** per **Brief del team** nella scheda Fleet, in **Condivisione**. La tua Machine chiede quindi alle Machine dei colleghi conteggi e date. Quello che richiede un tuo intervento appare nelle attività, in Lavoro: un cliente in attesa di un collega, un’azienda inattiva da almeno due settimane, due persone del team che scrivono agli stessi contatti o una riunione condivisa.

- Un’attività indica chi è in attesa, da quando, cosa ha chiesto e cosa c’è in gioco, per esempio un progetto aperto. Se non c’è nulla di specifico da segnalare, resta una voce nel brief e non diventa un’attività.
- L’azienda e i colleghi rimandano alle rispettive pagine. **Dettagli** mostra cosa hanno scritto, che puoi toccare per leggere, cosa c’è in gioco, chi del team è in contatto e le conversazioni più recenti, solo quelle condivise dal [Graph del team](team-graph.md).
- Se quello che hanno scritto si trova solo nella posta di un collega, l’attività indica a chi chiedere.
- **Chiedi al team** invia una domanda precompilata. Le risposte appaiono nell’attività.
- **Non serve** chiude l’attività e aiuta il brief a imparare. Ricompare solo se c’è qualcosa di nuovo.
- Quando qualcuno risponde o se ne occupa, l’attività si chiude automaticamente. Se riguarda un’azienda per cui hai già un’attività, viene aggiunta a quella.

## Richieste di brief

Ogni mattina, un collega con il brief del team attivo chiede alla tua Machine conteggi e date. In una Fleet di lavoro, la tua Machine risponde automaticamente usando solo le informazioni già condivise dal [Graph del team](team-graph.md), e non risponde se la condivisione del Graph del team è disattivata. Ogni risposta appare nella scheda Fleet, in **Movimenti**, mai come attività o notifica.

Per disattivare questa funzione, disattiva **Condividi i miei fatti del brief con il team** nella scheda Fleet, in **Condivisione**. Nel brief dei colleghi, risulterai come persona che non ha risposto.

In una Fleet con Sicurezza Prudente, le richieste restano nella scheda Fleet, in **Richieste di brief**. Puoi scegliere **Condividi una volta**, **Condividi sempre**, **Rifiuta** o **Mai**. Non viene condiviso nulla finché non scegli un’opzione e le richieste senza risposta scadono.

## Graph del team

In una Fleet di lavoro, il lavoro con i clienti viene condiviso con il team dopo che l’hai controllato. Vedi [Graph del team](team-graph.md).

## Connessioni condivise

I proprietari e gli admin della Fleet configurano e gestiscono Stripe e Intercom in **Connessioni condivise**, nella scheda Fleet. Chi le riceve può solo visualizzarle e vedere chi ha concesso l’accesso. Per configurarle o rimuoverle, vedi [Stripe](stripe.md) e [Intercom](intercom.md).

Controlla le email degli account quando scegli i destinatari. I badge **Admin** e **Proprietario** corrispondono a quelli nell’elenco delle persone.

## A cosa risponde la tua Machine

Imposta questa opzione per ogni Fleet, nel pannello Condivisione. Vedi [Regole di condivisione](sharing-rules.md). In **Impostazioni** trovi una scorciatoia: **Regole Fleet**.

## Accesso con account aziendale

Consenti ai colleghi di entrare con il proprio account aziendale. In una Fleet di lavoro ospitata, un proprietario o un admin che ha effettuato l’accesso con Google Workspace o Microsoft 365 può attivare **Accesso con account aziendale** da **Gestisci**, nella scheda Fleet, oppure dalla pagina Account.

I colleghi che accedono con il dominio aziendale vedono **Chiedi di entrare** in cima alla scheda Fleet. Un proprietario o un admin deve **Approva** ogni richiesta. **Non ora** nasconde l’opzione per un po’. Gli account personali Gmail e Outlook.com non vengono mai considerati.

Se rimuovi una persona dalla Fleet, viene disconnessa ovunque.

Per entrare in una Fleet, crearne una o associare una Machine sul tuo computer, vedi [Piani e fatturazione](plans-and-billing.md) e [Amici e Network](friends.md).

## Per proprietari e admin

**Gestisci** nella scheda Fleet elenca tutte le Fleet che gestisci, con i membri, i ruoli e gli inviti. Su una Machine ospitata puoi invitare persone, modificare i ruoli, rimuovere membri e rispondere alle richieste di accesso direttamente da lì. Se una modifica influisce sul prezzo, si apre il tuo account per confermarla. Su una Machine ospitata autonomamente puoi vedere chi ne fa parte e un link alle impostazioni della Fleet nel tuo account, dove puoi gestire membri e inviti.

Su una Machine ospitata, Gestisci include anche le impostazioni di ogni Fleet, con un interruttore per ciascuna opzione:

- **Sicurezza Prudente**: vedi [Livelli di sicurezza](security-levels.md). Se la attivi, la Machine ti chiede prima.
- **Chiedimi prima di avviare la Machine di un membro**, per il proprietario: se attiva, la Machine di un nuovo membro aspetta la tua conferma, anche in una Fleet gratuita. Se disattivata, in una Fleet gratuita la Machine si avvia subito e ricevi una notifica. Una Machine a pagamento aspetta sempre che tu confermi l’importo.
- **Accesso con account aziendale**: vedi sopra.

Più sotto trovi:

- **Rimosse di recente**: ogni persona rimossa o uscita dalla Fleet. «Confermato» significa che la Machine ha eliminato i dati di lavoro e la persona è stata disconnessa ovunque. Fino ad allora, la voce mostra **In sospeso** e il motivo.
- **Movimenti**: chi ha fatto cosa e quando, per esempio inviti, accessi, rimozioni, ruoli, Machine ospitate, fatturazione, connessioni condivise e approvazioni. Include anche ogni volta che il team di assistenza legge il resoconto o i log della Machine di un membro. Non include mai il contenuto dei messaggi. **Scarica CSV** esporta i dati. Vengono conservati per 12 mesi.

Se usi una Machine ospitata e una ospitata autonomamente, **La tua Machine qui** nel pannello di ogni Fleet ti permette di scegliere quale risponde per te in quella Fleet. Se la scelta aggiunge il costo di Network di una Machine ospitata autonomamente, si apre il tuo account per confermare l’importo.

**Impostazioni della Fleet**, sotto il nome di ogni Fleet nel relativo pannello e in Gestisci, apre le impostazioni della Fleet nel tuo account: le connessioni condivise e, su una Machine ospitata autonomamente, anche le impostazioni indicate sopra.

Dopo aver selezionato **Interrompi condivisione**, una connessione condivisa mostra «Rimossa, confermato» quando tutte le Machine non vi hanno più accesso.
