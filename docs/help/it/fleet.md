---
title: Fleet
area: fleet
summary: Una Fleet di lavoro per il tuo team, una Fleet di famiglia per casa. Machine che si aiutano a vicenda, secondo le tue regole di condivisione.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: 9c916795c9e6286d
---
Una Fleet permette alla tua Machine di collaborare con le Machine del tuo team, della tua famiglia o dei tuoi amici tramite The Machine Network. Quello che si comunicano è crittografato end-to-end e la tua Machine risponde solo secondo le tue regole.

Con la versione 2 del formato dei messaggi del Network, le Machine usano uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768) per proteggere i nuovi messaggi nel caso qualcuno li salvi per decifrarli in seguito. Le Machine meno recenti possono ancora ricevere messaggi con la versione 1, che usa solo X25519.

## Tipi di Fleet

- **Fleet di lavoro**: il tuo team. Passa il lavoro, chiedi chi conosce qualcuno, ricevi presentazioni e un brief del team.
- **Fleet di famiglia**: fino a 6 persone. Quando tutti sono liberi, attività e programmi condivisi, e domande alla Machine degli altri. Gratis; le Machine ospitate al suo interno hanno un prezzo famiglia. Vedi [Famiglia](family.md).
- **Amici**: chiunque usi The Machine, una persona alla volta. Gratis. Vedi [Amici](friends.md).

## La scheda Fleet

Viene mostrata quando entri in una Fleet. Include un riquadro per ogni Fleet, poi Amici, Network, Condivisione e Movimenti. Proprietari e admin vedono anche **Gestisci**; una Fleet di lavoro che condivide il suo Graph mostra anche **Cosa è condiviso**.

## Costi, uscita e creazione di una Fleet

Sotto il nome di ogni Fleet, **Quanto costa** mostra il costo della Machine di ogni membro e il totale, chi paga la tua Machine e, per il proprietario, i dettagli di fatturazione della Fleet. **Lascia questa Fleet** ti fa uscire dalla Fleet; prima, il proprietario deve passare la Fleet a qualcun altro. **Crea un’altra Fleet** ne crea una nuova.

Su una Machine ospitata, le pagine si aprono direttamente nell’app. Qualsiasi modifica che cambia quanto paga una persona (iniziare a pagare, pagare di tasca tua la tua Machine, modificare la carta, le fatture, annullare o lasciare una Fleet che paga la tua Machine) apre la relativa sezione del tuo account, dove puoi controllare l’importo prima di confermare. Su una Machine autogestita, si apre il tuo account in una nuova scheda, dove puoi accedere.

Quando lasci una Fleet di lavoro, la tua Machine rimuove i dati di lavoro di quell’azienda e ciò che ha imparato da essi. Gli account delle altre aziende restano, così come quelli di cui non è sicura: l’email che ricevi li elenca. Gli apprendimenti che riguardano solo il tuo modo di lavorare e non rivelano nulla sull’azienda restano per 7 giorni in **Dal lavoro che hai lasciato**, nella sezione Apprendimento. Puoi tenerli o rimuoverli. Quelli incerti vengono eliminati insieme al resto.

## Fai domande alla Fleet

Chiedi «chi conosce qualcuno in Acme?» dalla scheda Fleet, oppure seleziona **Chiedi alla Fleet** su un’organizzazione nel [Graph](graph.md). La Machine di ogni collega risponde secondo le sue regole di condivisione e, se le regole lo richiedono, prima chiede conferma.

Per qualsiasi altra cosa, usa **Chiedi qualsiasi cosa** nel riquadro della tua Fleet di lavoro. Ogni collega riceve una bozza di risposta basata sui propri account di lavoro, ma non ricevi nulla finché non la invia. La bozza tiene conto solo di ciò che ha scritto o delle riunioni a cui ha partecipato. Le email solo ricevute, come una newsletter o un messaggio in CC, risultano trovate ma non generano bozze.

## Risposte automatiche in una Fleet di lavoro

In una Fleet di lavoro Standard, la tua Machine risponde automaticamente a tre tipi di domande dei colleghi: **chi conosce qualcuno**, **contesto delle riunioni** («chi è questa persona invitata?») e **chi gestisce le email condivise**. Usa solo le informazioni che il [Graph del team](team-graph.md) condivide già con il team, mai conversazioni private, personali o sensibili. Ogni risposta appare nella scheda Fleet, in **Movimenti**.

Per disattivare una risposta, impostala su **Mai** in **Condivisione**. Una regola impostata su **Chiedimi prima** funziona come **Sempre**, tranne dopo un ripristino che hai scelto di eseguire senza un registro di cui la Machine possa fidarsi: in quel caso, resta su **Chiedimi prima** finché non selezioni **Tieni** o **Rimetti** in **Backup**. Quando la condivisione del Graph del team è disattivata, le domande su chi conosce qualcuno e sul contesto delle riunioni richiedono la tua conferma.

Le Fleet di lavoro con Sicurezza Prudente, le Fleet di amici e quelle di famiglia chiedono sempre prima a te. Le presentazioni, i passaggi di lavoro e le domande gratuite seguono le proprie regole.

## Apprendimenti del team

La tua Machine annota come lavora il team, basandosi sulle conversazioni con i clienti già condivise tramite il Graph del team, al massimo una volta al giorno. Per esempio: «Le richieste di rimborso ricevono risposta dalla casella dell’assistenza usando il modello per i rimborsi». Gli apprendimenti compaiono nel riquadro della tua Fleet di lavoro, in **Apprendimenti del team**, e sono visibili a tutti i membri della Fleet. Ognuno viene registrato in **Movimenti**. Non viene chiesta conferma.

- Solo conversazioni a cui qualcuno del team ha partecipato. Mai conversazioni private, personali o sensibili.
- Solo informazioni valide per più clienti: un processo, uno strumento, uno stile di scrittura o chi si occupa di cosa. Mai informazioni su un singolo cliente, feedback sul tuo prodotto o nomi, indirizzi, numeri e citazioni.
- Gli apprendimenti su cui non è sicura vengono scartati.

Quando prepara un’attività di lavoro per questa azienda, la tua Machine usa gli apprendimenti pertinenti. I tuoi fatti, le tue regole e le tue skill hanno la precedenza, e le attività personali non li usano. Un’attività che ne usa uno lo indica, per esempio: «Usato un apprendimento del team: i rimborsi partono dalla casella dell’assistenza». Seleziona **Rimuovi** lì per eliminarlo da tutta la Fleet.

Chiunque nella Fleet può **Rimuovi** un apprendimento: scompare per tutti e non viene creato di nuovo. Per impedirlo, disattiva **Proponi di condividere apprendimenti** in Impostazioni, Sicurezza. Le Fleet di lavoro con Sicurezza Prudente non ricevono apprendimenti.

## Brief del team

Seleziona **Giornaliero** o **Settimanale** per **Brief del team** nella scheda Fleet, in **Condivisione**. La tua Machine chiede quindi alle Machine dei colleghi conteggi e date. Le cose che richiedono il tuo intervento compaiono in Attività, in Lavoro: un cliente in attesa di un collega, un’azienda senza novità da almeno due settimane, due persone del team che scrivono agli stessi contatti o una riunione condivisa.

- Un’attività indica chi deve occuparsene, da quando, cosa è stato chiesto e cosa c’è in gioco, per esempio un progetto aperto. Se non ci sono dettagli specifici, resta una riga nel brief e non diventa un’attività.
- L’azienda e i colleghi rimandano alle rispettive pagine. **Dettagli** mostra cosa hanno scritto (selezionalo per leggerlo), cosa c’è in gioco, chi del team è in contatto e le conversazioni più recenti. Mostra solo ciò che condivide il [Graph del team](team-graph.md).
- Se quello che hanno scritto si trova solo nella posta di un collega, l’attività indica a chi chiedere.
- **Chiedi al team** invia loro una domanda al riguardo, già compilata. Le risposte compaiono nell’attività.
- **Non serve** chiude l’attività e il brief ne tiene conto. Ricompare solo se ci sono novità.
- Quando qualcuno risponde o se ne occupa, l’attività si chiude da sola. Un’attività relativa a un’azienda per cui ne hai già una si aggiunge a quella esistente.

## Richieste di brief

Ogni mattina, un collega che ha attivato il brief del team chiede alla tua Machine conteggi e date. In una Fleet di lavoro, la tua Machine risponde automaticamente, usando solo ciò che il [Graph del team](team-graph.md) condivide già, e non risponde quando la condivisione del Graph del team è disattivata. Ogni risposta compare nella scheda Fleet, in **Movimenti**, mai come attività o notifica.

Per disattivare questa funzione, disattiva **Condividi i miei fatti del brief con il team** nella scheda Fleet, in **Condivisione**. Nel loro brief risulterai come persona che non ha risposto.

In una Fleet con Sicurezza Prudente, le richieste aspettano nella scheda Fleet, in **Richieste di brief**: **Condividi una volta**, **Condividi sempre**, **Rifiuta** o **Mai**. Non viene condiviso nulla finché non scegli un’opzione e le richieste senza risposta scadono.

## Graph del team

In una Fleet di lavoro, il lavoro con i clienti viene condiviso con il team dopo che lo hai controllato. Vedi [Graph del team](team-graph.md).

## Connessioni condivise

I proprietari e gli admin della Fleet configurano e gestiscono Stripe e Intercom in **Connessioni condivise**, nella scheda Fleet. I destinatari hanno accesso in sola lettura e possono vedere chi lo ha concesso. Per configurare e rimuovere le connessioni, vedi [Stripe](stripe.md) e [Intercom](intercom.md).

Controlla le email degli account quando scegli i destinatari. I badge **Admin** e **Proprietario** corrispondono a quelli nell’elenco Persone.

## A cosa risponde la tua Machine

Imposta le risposte per ogni Fleet, nel riquadro Condivisione. Vedi [Regole di condivisione](sharing-rules.md). In **Impostazioni** trovi una scorciatoia: **Regole Fleet**.

## Accesso con account aziendale

Permetti ai colleghi di entrare con il proprio account aziendale. In una Fleet di lavoro ospitata, il proprietario o un admin che ha effettuato l’accesso con Google Workspace o Microsoft 365 può attivare **Accesso con account aziendale** in **Gestisci**, nella scheda Fleet, oppure nella pagina Account.

I colleghi che accedono con il dominio aziendale vedono **Chiedi di entrare** in cima alla scheda Fleet. Il proprietario o un admin deve **Approva** ogni richiesta. **Non ora** lo nasconde per un po’. Gli account Gmail personali e Outlook.com non vengono mai considerati.

Se rimuovi una persona dalla Fleet, la disconnetti ovunque.

Per entrare in una Fleet, crearne una o associare una Machine sul tuo computer, vedi [Piani e fatturazione](plans-and-billing.md) e [Amici e Network](friends.md).

## Per proprietari e admin

**Gestisci**, nella scheda Fleet, mostra ogni Fleet che gestisci, con i membri, i loro ruoli e gli inviti. Su una Machine ospitata, puoi invitare persone, modificare i ruoli, rimuovere membri e rispondere alle richieste di accesso direttamente da qui. Se una modifica incide sul prezzo, si apre il tuo account per confermarla. Su una Machine autogestita, puoi vedere chi ne fa parte e trovare un link alle impostazioni della Fleet nel tuo account, dove puoi gestire membri e inviti.

Su una Machine ospitata, Gestisci mostra anche le impostazioni di ogni Fleet, con un interruttore per ciascuna:

- **Sicurezza Prudente**: vedi [Livelli di sicurezza](security-levels.md). Se la attivi, ti verrà chiesta conferma.
- **Chiedimi prima di avviare la Machine di un membro**, per il proprietario: se attiva, la Machine di un nuovo membro aspetta la tua conferma, anche in una Fleet gratuita. Se disattivata, in una Fleet gratuita la Machine si avvia subito e ricevi una notifica. Una Machine a pagamento aspetta sempre che tu ne confermi l’importo.
- **Accesso con account aziendale**: vedi sopra.

Più sotto:

- **Rimosse di recente**: ogni persona rimossa o uscita dalla Fleet. «Confermato» significa che la sua Machine ha eliminato i dati di lavoro e la persona è stata disconnessa ovunque. Fino ad allora, viene indicato **In attesa** e il motivo.
- **Movimenti**: chi ha fatto cosa e quando, per esempio inviti, accessi, rimozioni, ruoli, Machine ospitate, fatturazione, connessioni condivise e approvazioni. Include anche ogni volta che il nostro team di assistenza legge il resoconto della Machine di un membro o i suoi log. Mai il contenuto dei messaggi. **Scarica CSV** lo esporta. I dati vengono conservati per 12 mesi.

Se usi una Machine ospitata e una autogestita, **La tua Machine qui**, nel riquadro di ogni Fleet, ti permette di scegliere quale risponde per te. Se aggiungi una Machine autogestita, che comporta un costo Network, si apre il tuo account per confermare l’importo.

**Proprietario successivo**, in Gestisci, chiede una volta al proprietario chi dovrà occuparsi della Fleet se elimina il proprio account.

**Impostazioni della Fleet**, sotto il nome della Fleet nel relativo riquadro e in Gestisci, apre le impostazioni della Fleet nel tuo account: le connessioni condivise e, su una Machine autogestita, anche le impostazioni descritte sopra.

Dopo aver selezionato **Interrompi condivisione**, una connessione condivisa mostra «Rimossa, confermato» quando tutte le Machine non vi hanno più accesso.
