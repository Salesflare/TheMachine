---
title: Fleet
area: fleet
summary: Una Fleet di lavoro per il tuo team, una Fleet di famiglia per casa. Machine che si aiutano a vicenda, secondo le tue regole di condivisione.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: 95072f762532d382
---
Una Fleet permette alla tua Machine di collaborare con le Machine del tuo team, della tua famiglia o dei tuoi amici tramite The Machine Network. Ciò che si comunicano è crittografato end-to-end e la tua Machine risponde solo secondo le tue regole.

Con la versione 2 del formato dei messaggi di Network, le Machine usano uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768) per proteggere i nuovi messaggi nel caso in cui qualcuno li salvi per decifrarli in futuro. Le Machine meno recenti possono comunque ricevere messaggi con la versione 1, che usa solo X25519.

## Tipi di Fleet

- **Fleet di lavoro**: il tuo team. Passa il lavoro, chiedi **chi conosce qualcuno**, ricevi presentazioni e un brief del team.
- **Fleet di famiglia**: fino a 6 persone. Quando tutti sono liberi, attività e programmi condivisi, e domande alla Machine degli altri. Gratis; le Machine ospitate al suo interno hanno un prezzo famiglia. Scopri di più in [Famiglia](family.md).
- **Amici**: chiunque usi The Machine, una persona alla volta. Gratis. Scopri di più in [Amici](friends.md).

## La scheda Fleet

Su una Machine ospitata è sempre disponibile. Sul tuo computer compare quando entri in una Fleet. Ha un riquadro per ogni Fleet, poi Amici, Network, Condivisione e Movimenti. I proprietari e gli admin hanno anche **Gestisci**; una Fleet di lavoro che condivide il proprio Graph ha **Cosa è condiviso**.

## Costi, uscita e creazione di una Fleet

Sotto il nome di ogni Fleet, **Quanto costa** mostra il costo della Machine di ogni membro e il totale, chi paga la tua Machine e, per il proprietario, i dettagli di fatturazione della Fleet. **Lascia questa Fleet** ti fa uscire dalla Fleet; il proprietario deve prima cederla a qualcun altro. **Crea un’altra Fleet** ne crea una nuova. Non fai ancora parte di una Fleet? **Crea una Fleet** si trova sotto **Amici**.

Su una Machine ospitata si aprono direttamente nell’app e, quando crei una Fleet, puoi subito invitare le persone.

Qualsiasi modifica che cambia quanto paga qualcuno, come iniziare a pagare, pagare di tasca tua la tua Machine, modificare la carta o le fatture, annullare o lasciare una Fleet che paga la tua Machine, apre la sezione corrispondente del tuo account. Qui puoi prima vedere e confermare l’importo. Su una Machine ospitata autonomamente, si apre il tuo account in una nuova scheda, dove puoi accedere.

Quando esci da una Fleet di lavoro, la tua Machine rimuove i dati di lavoro dell’azienda e ciò che ha imparato da quei dati. Gli account delle altre aziende restano, così come quelli di cui non è sicura: l’email che ricevi li elenca.

Vengono rimossi anche i dati provenienti dagli account di quell’azienda che avevi scollegato in precedenza, ma solo se la tua Machine è sicura che provengano interamente da quell’account. Per gli account collegati prima della fine di dicembre 2026, non può esserne sicura, quindi i dati che hanno fornito restano. L’email non li elenca.

Gli apprendimenti che riguardano solo il tuo modo di lavorare e non nominano l’azienda restano per 7 giorni in **Dal lavoro che hai lasciato**, nella sezione Apprendimento. Puoi tenerli o rimuoverli. Quelli incerti vengono eliminati insieme agli altri.

## Chiedi alla tua Fleet

Fai una domanda come «chi conosce qualcuno in Acme?» dalla scheda Fleet, oppure seleziona **Chiedi alla Fleet** su un’organizzazione nel [Graph](graph.md). La Machine di ogni teammate risponde secondo le proprie regole di condivisione e, se le regole lo prevedono, chiede prima a chi la usa.

Per qualsiasi altra domanda, usa **Chiedi qualsiasi cosa** nel riquadro della tua Fleet di lavoro. Ogni teammate riceve una bozza di risposta basata sui propri account di lavoro, che non viene inviata finché non la manda. La bozza tiene conto solo di ciò che ha scritto o di cui ha parlato in riunione. Le email solo ricevute, come una newsletter o un messaggio in copia, risultano trovate, ma non generano una bozza.

## Risposte automatiche in una Fleet di lavoro

In una Fleet di lavoro Standard, la tua Machine risponde automaticamente a tre tipi di domande del team: **chi conosce qualcuno**, **contesto delle riunioni** («chi è questa persona invitata?») e **chi gestisce le email condivise**. Usa solo ciò che il [Graph del team](team-graph.md) condivide già con il tuo team, mai conversazioni private, personali o sensibili. Ogni risposta appare nella scheda Fleet, sotto **Movimenti**.

Per disattivare una risposta, impostala su **Mai** in **Condivisione**. Una regola impostata su **Chiedimi prima** funziona come **Sempre**, tranne dopo un ripristino che hai scelto di eseguire senza un registro di cui la Machine possa fidarsi: in quel caso resta su **Chiedimi prima** finché non selezioni **Tieni** o **Rimetti** in **Backup**. Quando la condivisione del Graph del team è disattivata, le domande su chi conosce qualcuno e sul contesto delle riunioni chiedono prima a te.

Le Fleet di lavoro con sicurezza Prudente, le Fleet di amici e quelle di famiglia chiedono sempre prima a te. Le presentazioni, i passaggi di lavoro e le domande gratuite seguono le proprie regole.

## Apprendimenti del team

La tua Machine annota il modo in cui lavora il tuo team, basandosi sulle conversazioni con i clienti già condivise dal Graph del team, al massimo una volta al giorno. Per esempio: «Le richieste di rimborso ricevono risposta dalla casella dell’assistenza con il modello per i rimborsi». Gli apprendimenti appaiono nel riquadro della tua Fleet di lavoro, sotto **Apprendimenti del team**, e sono visibili a tutti nella Fleet. Ognuno viene registrato in **Movimenti**. Non viene chiesto prima a nessuno.

- Solo conversazioni a cui ha partecipato qualcuno del tuo team. Mai conversazioni private, personali o sensibili.
- Solo informazioni valide per più clienti: un processo, uno strumento, uno stile di scrittura o chi si occupa di cosa. Mai informazioni su un singolo cliente, feedback sul tuo prodotto o nomi, indirizzi, numeri e citazioni.
- Gli apprendimenti incerti vengono scartati.

La tua Machine usa gli apprendimenti pertinenti quando prepara un’attività di lavoro per questa azienda. I tuoi fatti, le tue regole e le tue skill hanno la precedenza, e le attività personali non li usano mai. Un’attività che usa un apprendimento lo segnala, per esempio: «Usato un apprendimento del team: i rimborsi partono dalla casella dell’assistenza». Seleziona **Rimuovi** per eliminarlo da tutta la Fleet.

Chiunque faccia parte della Fleet può selezionare **Rimuovi** per eliminare un apprendimento: scompare per tutti e non viene ricreato. Per impedirlo, disattiva **Aiuta a migliorare The Machine** in **Impostazioni**, **Sicurezza**. Nelle Fleet di lavoro con sicurezza Prudente non vengono creati apprendimenti.

## Brief del team

Seleziona **Giornaliero** o **Settimanale** per **Brief del team** nella scheda Fleet, sotto **Condivisione**. La tua Machine chiede quindi alle Machine dei tuoi teammate conteggi e date. Ciò che richiede il tuo intervento appare in Attività, sotto Lavoro: un cliente in attesa di un teammate, un’azienda senza attività da almeno due settimane, due persone del team che scrivono agli stessi contatti o una riunione condivisa.

- Un’attività indica chi è in attesa, da quando, cosa è stato chiesto e cosa c’è in gioco, per esempio un progetto in corso. Se non c’è niente di specifico da segnalare, resta una voce nel brief e non diventa un’attività.
- L’azienda e i teammate rimandano alle rispettive pagine. **Dettagli** mostra cosa hanno scritto, che puoi leggere selezionandolo, cosa c’è in gioco, chi del team è in contatto e le conversazioni più recenti, limitatamente a ciò che condivide il [Graph del team](team-graph.md).
- Se ciò che hanno scritto si trova solo nella posta di un teammate, l’attività indica a chi chiedere.
- **Chiedi al team** invia una domanda precompilata. Le risposte appaiono nell’attività.
- **Non serve** chiude l’attività e aiuta il brief ad apprendere. Riappare solo se c’è qualcosa di nuovo.
- Quando qualcuno risponde o se ne occupa, l’attività si chiude automaticamente. Un’attività relativa a un’azienda per cui ne hai già una viene aggiunta a quella esistente.

## Richieste di brief

Ogni mattina, un teammate che ha attivato il brief del team chiede alla tua Machine conteggi e date. In una Fleet di lavoro, la tua Machine risponde automaticamente usando solo ciò che il [Graph del team](team-graph.md) condivide già. Non risponde se la condivisione del Graph del team è disattivata. Ogni risposta appare nella scheda Fleet, sotto **Movimenti**, mai come attività o notifica.

Per disattivare questa funzione, disattiva **Condividi i miei fatti del brief con il team** nella scheda Fleet, sotto **Condivisione**. Da quel momento, nel brief dei teammate risulti come persona che non ha risposto.

In una Fleet con sicurezza Prudente, le richieste restano nella scheda Fleet, sotto **Richieste di brief**. Puoi scegliere **Condividi una volta**, **Condividi sempre**, **Rifiuta** o **Mai**. Non viene condiviso nulla finché non scegli un’opzione, e le richieste senza risposta scadono.

## Graph del team

In una Fleet di lavoro, il lavoro con i clienti viene condiviso con il team dopo che lo hai verificato. Scopri di più in [Graph del team](team-graph.md).

## Connessioni condivise

I proprietari e gli admin della Fleet configurano e gestiscono Stripe e Intercom in **Connessioni condivise**, nella scheda Fleet. Chi le riceve ha accesso in sola lettura e può vedere chi l’ha concesso. Per configurarle e rimuoverle, consulta [Stripe](stripe.md) e [Intercom](intercom.md).

Controlla gli indirizzi email degli account quando scegli chi li riceve. I badge **Admin** e **Proprietario** corrispondono a quelli nell’elenco Persone.

## A cosa risponde la tua Machine

Puoi impostare le risposte per ogni Fleet, nel riquadro Condivisione. Scopri di più in [Regole di condivisione](sharing-rules.md). In **Impostazioni** trovi anche una scorciatoia: **Regole Fleet**.

## Accesso con account aziendale

Consenti ai teammate di entrare con il loro account aziendale. In una Fleet di lavoro ospitata, il proprietario o un admin che ha effettuato l’accesso con Google Workspace o Microsoft 365 può attivare **Accesso con account aziendale** in **Gestisci**, nella scheda Fleet, oppure nella pagina Account.

I teammate che accedono con il dominio aziendale vedono **Chiedi di entrare** in cima alla scheda Fleet. Il proprietario o un admin deve **Approva** ogni richiesta. **Non ora** nasconde l’opzione per un po’. Gli account personali Gmail e Outlook.com non vengono mai considerati.

Quando rimuovi una persona dalla Fleet, la disconnetti da tutti i dispositivi.

Per entrare in una Fleet, crearne una o associare una Machine sul tuo computer, consulta [Piani e fatturazione](plans-and-billing.md) e [Amici e Network](friends.md).

## Per proprietari e admin

**Gestisci** nella scheda Fleet elenca tutte le Fleet che gestisci, con le persone, i rispettivi ruoli e gli inviti. Su una Machine ospitata puoi invitare persone, cambiare ruoli, rimuovere persone e rispondere alle richieste di accesso direttamente da lì. Se una modifica incide sul prezzo, si apre il tuo account per confermarla. Su una Machine ospitata autonomamente, vedi chi ne fa parte e trovi un link alle impostazioni della Fleet nel tuo account, dove puoi gestire le persone e gli inviti.

Su una Machine ospitata, Gestisci include anche le impostazioni di ogni Fleet, con un interruttore per ciascuna:

- **Sicurezza Prudente**: scopri di più in [Livelli di sicurezza](security-levels.md). Se la attivi, viene chiesta prima la tua conferma.
- **Chiedimi prima di avviare la Machine di un membro**, per il proprietario: se attiva, la Machine di un nuovo membro aspetta la tua conferma, anche in una Fleet gratuita. Se disattivata, in una Fleet gratuita si avvia subito e ricevi una notifica. Una Machine a pagamento aspetta sempre che tu ne confermi il costo.
- **Accesso con account aziendale**: vedi sopra.

Più sotto:

- **Rimosse di recente**: ogni persona rimossa o che ha lasciato la Fleet. «Confermato» significa che la sua Machine ha eliminato i dati di lavoro e che è stata disconnessa da tutti i dispositivi. Fino a quel momento, lo stato è **In attesa** e viene indicato il motivo.
- **Movimenti**: chi ha fatto cosa e quando: inviti, ingressi, rimozioni, cambi di ruolo, Machine ospitate, fatturazione, connessioni condivise e approvazioni. Include anche ogni volta che il team di assistenza legge il rapporto della Machine di un membro o i suoi log. Non include mai il contenuto dei messaggi. **Scarica CSV** esporta i dati. Sono conservati per 12 mesi.

Se usi una Machine ospitata e una ospitata autonomamente, **La tua Machine qui**, nel riquadro di ogni Fleet, ti permette di scegliere quale risponde per te in quella Fleet. Se la scelta comporta un costo Network per una Machine ospitata autonomamente, si apre prima il tuo account per confermare l’importo.

In Gestisci, **Proprietario successivo** chiede una volta al proprietario chi dovrà prendere in carico la Fleet se elimina il proprio account.

**Impostazioni della Fleet**, sotto il nome di ogni Fleet nel relativo riquadro e in **Gestisci**, apre le impostazioni descritte sopra se sei proprietario o admin e usi una Machine ospitata. Per i membri e se usi il tuo computer, apre le impostazioni di quella Fleet nel tuo account.

Dopo **Interrompi condivisione**, una connessione condivisa mostra «Rimossa, confermato» quando tutte le Machine non vi hanno più accesso.
