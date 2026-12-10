---
title: Fleet
area: fleet
summary: Una Fleet di lavoro per il tuo team, una Fleet di famiglia per la casa. Le Machine si aiutano a vicenda, secondo le tue regole di condivisione.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: b61213d6b571b27d
---
Una Fleet permette alla tua Machine di collaborare con le Machine del tuo team, della tua famiglia o dei tuoi amici tramite The Machine Network. Quello che si comunicano è crittografato end-to-end e la tua Machine risponde solo secondo le tue regole.

Con la versione 2 del formato dei messaggi di Network, le Machine usano uno scambio di chiavi post-quantistico ibrido (X25519 + ML-KEM-768) per proteggere i nuovi messaggi nel caso qualcuno li salvi per decifrarli in seguito. Le Machine meno recenti possono comunque ricevere messaggi con la versione 1, che usa solo X25519.

## Tipi di Fleet

- **Fleet di lavoro**: il tuo team. Passa il lavoro, chiedi **chi conosce qualcuno**, ricevi presentazioni e un brief del team.
- **Fleet di famiglia**: fino a 6 persone. Quando tutti sono disponibili, attività e programmi condivisi, oltre alla possibilità di fare domande alla Machine degli altri. È gratuita; le Machine ospitate al suo interno hanno un prezzo famiglia. Scopri di più su [Famiglia](family.md).
- **Amici**: chiunque usi The Machine, una persona alla volta. Gratis. Scopri di più su [Amici](friends.md).

## La scheda Fleet

La scheda appare quando entri in una Fleet. Include un riquadro per ogni Fleet, poi Amici, Network, Condivisione e Movimenti. I proprietari e gli admin vedono anche **Gestisci**; una Fleet di lavoro che condivide il proprio Graph mostra anche **Cosa è condiviso**.

## Costi, uscita e creazione di una Fleet

Sotto il nome di ogni Fleet, **Quanto costa** mostra i posti, chi paga la tua Machine e, per il proprietario, la carta e le fatture della Fleet. Con **Lascia questa Fleet** esci dalla Fleet; il proprietario deve prima passare il ruolo a qualcun altro. Con **Crea un’altra Fleet** ne avvii una nuova.

Ognuna di queste opzioni apre la sezione corrispondente del tuo account. Se il prezzo cambia, prima ti viene mostrato l’importo da confermare. Su una Machine ospitata da te, si apre il tuo account in una nuova scheda, dove puoi accedere.

Quando lasci una Fleet di lavoro, la tua Machine rimuove i dati di lavoro dell’azienda e ciò che ha imparato da essi. Le informazioni che riguardano solo il tuo modo di lavorare, senza citare l’azienda, restano per 7 giorni in **Dal lavoro che hai lasciato**, nella sezione Apprendimento: puoi conservarle o rimuoverle. Quelle incerte vengono eliminate insieme al resto.

## Chiedi alla tua Fleet

Chiedi «chi conosce qualcuno in Acme?» dalla scheda Fleet oppure seleziona **Chiedi alla Fleet** su un’organizzazione nel [Graph](graph.md). La Machine di ogni collega risponde secondo le proprie regole di condivisione e, se previsto, prima chiede il suo consenso.

Per qualsiasi altra cosa, usa **Chiedi qualsiasi cosa** nel riquadro della Fleet di lavoro. Ogni collega riceve una bozza di risposta basata sui propri account di lavoro e non ricevi nulla finché non la invia. La bozza tiene conto solo di ciò che ha scritto o delle riunioni a cui ha partecipato. Le email solo ricevute, come una newsletter o un messaggio in copia, risultano trovate ma non generano una bozza.

## Risposte automatiche in una Fleet di lavoro

In una Fleet di lavoro Standard, la tua Machine risponde automaticamente a tre tipi di domande dei colleghi: **chi conosce qualcuno**, **contesto delle riunioni** («chi è questo ospite?») e **chi gestisce le email condivise**. Usa solo le informazioni che il [Graph del team](team-graph.md) condivide già con il team, mai conversazioni private, personali o sensibili. Ogni risposta appare nella scheda Fleet, sotto **Movimenti**.

Per disattivare una risposta, imposta **Mai** in **Condivisione**. Una regola impostata su **Chiedimi prima** funziona come **Sempre**, tranne dopo un ripristino che hai scelto di eseguire senza un registro di cui la Machine possa fidarsi: in quel caso resta su **Chiedimi prima** finché non selezioni **Tieni** o **Rimetti** in **Backup**. Quando la condivisione del Graph del team è disattivata, la Machine ti chiede prima di rispondere a domande su chi conosce qualcuno e sul contesto delle riunioni.

Le Fleet di lavoro prudenti, le Fleet di amici e quelle di famiglia chiedono comunque prima a te. Le presentazioni, i passaggi di lavoro e le domande gratuite seguono le proprie regole.

## Apprendimenti del team

La tua Machine annota come lavora il team, usando le conversazioni con i clienti che il Graph del team condivide già, al massimo una volta al giorno. Per esempio: «Le richieste di rimborso ricevono risposta dalla casella dell’assistenza con il modello per i rimborsi». Gli apprendimenti appaiono nel riquadro della Fleet di lavoro, sotto **Apprendimenti del team**, visibili a tutti i membri della Fleet, e vengono registrati in **Movimenti**. Non viene chiesto il consenso a nessuno.

- Solo conversazioni a cui ha partecipato qualcuno del team. Mai quelle private, personali o sensibili.
- Solo informazioni valide per più clienti: un processo, uno strumento, uno stile di scrittura o chi si occupa di cosa. Mai informazioni su un singolo cliente, feedback sul tuo prodotto, nomi, indirizzi, numeri o citazioni.
- Le informazioni incerte vengono scartate.

La tua Machine usa gli apprendimenti pertinenti quando prepara un’attività di lavoro per questa azienda. I tuoi fatti, le tue regole e le tue skill hanno la precedenza, e le attività personali non usano gli apprendimenti. Se un’attività ne usa uno, lo indica, per esempio: «Usato un apprendimento del team: i rimborsi vengono inviati dalla casella dell’assistenza». Seleziona **Rimuovi** per eliminarlo dall’intera Fleet.

Chiunque faccia parte della Fleet può selezionare **Rimuovi** per eliminare un apprendimento: non sarà più visibile a nessuno e non verrà creato di nuovo. Per impedirne la creazione, disattiva **Proponi di condividere apprendimenti** in Impostazioni, Sicurezza. Le Fleet di lavoro prudenti non ricevono apprendimenti.

## Brief del team

Seleziona **Giornaliero** o **Settimanale** per il **Brief del team** nella scheda Fleet, sotto **Condivisione**. La tua Machine chiede quindi alle Machine dei colleghi conteggi e date. Le cose che richiedono il tuo intervento finiscono in Attività, sotto Lavoro: un cliente in attesa di un collega, un’azienda senza novità da almeno due settimane, due persone del team che scrivono agli stessi contatti o una riunione condivisa.

- Un’attività indica chi è in attesa, da quando, cosa è stato chiesto e cosa c’è in gioco, per esempio un progetto aperto. Se non ci sono informazioni specifiche, resta nel brief come voce e non diventa un’attività.
- L’azienda e i colleghi rimandano alle rispettive pagine. **Dettagli** mostra cosa hanno scritto (selezionalo per leggerlo), cosa c’è in gioco, chi del team è in contatto e le conversazioni più recenti, limitandosi a ciò che condivide il [Graph del team](team-graph.md).
- Se ciò che hanno scritto è solo nella posta di un collega, l’attività indica a chi chiedere.
- **Chiedi al team** invia una domanda precompilata. Le risposte dei colleghi appaiono nell’attività.
- **Non serve** chiude l’attività e aggiorna il brief. Ricompare solo se ci sono novità.
- Quando qualcuno risponde o se ne occupa, l’attività si chiude automaticamente. Se riguarda un’azienda per cui hai già un’attività, si aggiunge a quella.

## Richieste di brief

Ogni mattina, la Machine di un collega che ha attivato il brief del team chiede alla tua Machine conteggi e date. In una Fleet di lavoro, la tua Machine risponde automaticamente usando solo le informazioni che il [Graph del team](team-graph.md) condivide già. Non risponde quando la condivisione del Graph del team è disattivata. Ogni risposta appare nella scheda Fleet, sotto **Movimenti**, mai come attività o notifica.

Per disattivare questa funzione, disattiva **Condividi i miei fatti del brief con il team** nella scheda Fleet, sotto **Condivisione**. Nel brief dei colleghi risulterai come persona che non ha risposto.

In una Fleet prudente, le richieste restano nella scheda Fleet, sotto **Richieste di brief**. Puoi selezionare **Condividi una volta**, **Condividi sempre**, **Rifiuta** o **Mai**. Non viene condiviso nulla finché non scegli un’opzione e le richieste senza risposta scadono.

## Graph del team

In una Fleet di lavoro, il lavoro con i clienti viene condiviso con il team dopo che lo hai controllato. Scopri di più nel [Graph del team](team-graph.md).

## Connessioni condivise

I proprietari e gli admin della Fleet configurano e gestiscono Stripe e Intercom dalla sezione **Connessioni condivise** nella scheda Fleet. Chi le riceve ha accesso in sola lettura e può vedere chi lo ha concesso. Per configurarle e rimuoverle, consulta [Stripe](stripe.md) e [Intercom](intercom.md).

Controlla le email degli account quando scegli i destinatari. I badge **Admin** e **Proprietario** corrispondono a quelli dell’elenco Persone.

## A cosa risponde la tua Machine

Puoi impostarlo per ogni Fleet, nel riquadro Condivisione. Scopri di più in [Regole di condivisione](sharing-rules.md). In **Impostazioni** trovi una scorciatoia: **Regole Fleet**.

## Accesso con account aziendale

Consenti ai colleghi di entrare con il proprio account aziendale. In una Fleet di lavoro ospitata, un proprietario o un admin che ha effettuato l’accesso con Google Workspace o Microsoft 365 può attivare **Accesso con account aziendale** nella pagina Account.

I colleghi che accedono con il dominio aziendale vedono **Chiedi di entrare**; il proprietario o un admin deve **Approva** ciascuna richiesta. Gli account Gmail personali e Outlook.com non sono mai validi.

Quando rimuovi una persona dalla Fleet, la disconnetti ovunque.

Per entrare in una Fleet, crearne una o associare una Machine sul tuo computer, consulta [Piani e fatturazione](plans-and-billing.md) e [Amici e Network](friends.md).

## Per proprietari e admin

**Gestisci** nella scheda Fleet elenca ogni Fleet che gestisci, con i membri, i ruoli e gli inviti. Su una Machine ospitata, puoi invitare persone, cambiare i ruoli, rimuovere membri e rispondere alle richieste di accesso direttamente da lì. Se una modifica incide sul prezzo, si apre il tuo account per confermarla. Su una Machine ospitata da te, puoi vedere chi ne fa parte e trovi un link alle impostazioni della Fleet nel tuo account, dove puoi gestire membri e inviti.

**Impostazioni della Fleet**, sotto il nome di ogni Fleet nel relativo riquadro e in Gestisci, apre le impostazioni della Fleet nel tuo account: connessioni condivise, sicurezza, accesso con account aziendale, quali Machine rispondono e queste due sezioni:

- **Rimosse di recente**: ogni persona rimossa o che ha lasciato la Fleet. «Rimozione confermata» significa che la sua Machine ha eliminato i dati di lavoro e che è stata disconnessa ovunque. Fino ad allora appare **In attesa**, con il motivo.
- **Movimenti**: chi ha fatto cosa e quando, per esempio inviti, ingressi, rimozioni, ruoli, Machine ospitate, fatturazione, connessioni condivise e approvazioni. Mostra anche ogni volta che il team di assistenza ha letto il report della Machine di un membro o i relativi registri. Non mostra mai il contenuto dei messaggi. **Scarica CSV** lo esporta. I dati vengono conservati per 12 mesi.

**Chiedimi prima di avviare la Machine di un membro**, per il proprietario: se attivata, la Machine di un nuovo membro aspetta la tua approvazione, anche in una Fleet gratuita. Se disattivata, in una Fleet gratuita la Machine si avvia subito e ti viene inviata una notifica. Se la Machine ha un costo, attende sempre che tu confermi l’importo.

Dopo aver selezionato **Interrompi condivisione**, una connessione condivisa mostra «Rimozione confermata» quando tutte le Machine hanno perso l’accesso.
