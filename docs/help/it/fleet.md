---
title: Fleet
area: fleet
summary: Una Fleet di lavoro per il tuo team, una Fleet di famiglia per casa. Machine che si aiutano a vicenda, secondo le tue regole di condivisione.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: c3cd947b14b91a65
---
Una Fleet permette alla tua Machine di lavorare con le Machine del tuo team, della tua famiglia o dei tuoi amici tramite The Machine Network. Quello che si dicono è protetto con crittografia end-to-end e la tua Machine risponde solo secondo le tue regole.

Con la versione 2 del formato dei messaggi di Network, le Machine usano uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768) per proteggere i nuovi messaggi nel caso in cui qualcuno li salvi per decifrarli in seguito. Le Machine meno recenti possono ancora ricevere messaggi con la versione 1, che usa solo X25519.

## Tipi di Fleet

- **Fleet di lavoro**: il tuo team. Passa il lavoro, chiedi **chi conosce qualcuno**, ricevi presentazioni e un brief del team.
- **Fleet di famiglia**: fino a 6 persone. Quando tutti sono liberi, attività e programmi condivisi e domande alle Machine degli altri. È gratis; le Machine ospitate al suo interno hanno un prezzo famiglia. Vedi [Famiglia](family.md).
- **Amici**: una persona alla volta, tra chiunque usi The Machine. È gratis. Vedi [Amici](friends.md).

## La scheda Fleet

Viene mostrata quando entri in una Fleet. Ha una sezione per ogni Fleet, poi Amici, Network, Condivisione e Movimenti. I proprietari e gli admin vedono anche **Gestisci**. Nelle Fleet di lavoro che condividono il Graph è disponibile anche **Cosa è condiviso**.

## Costi, uscita e creazione di una Fleet

Sotto il nome di ogni Fleet, **Quanto costa** mostra il costo della Machine di ogni membro e il totale, chi paga la tua Machine e, per il proprietario, i dettagli di fatturazione della Fleet. **Lascia questa Fleet** ti fa uscire dalla Fleet; il proprietario deve prima passare la proprietà a qualcun altro. **Crea un’altra Fleet** ne crea una nuova.

Su una Machine ospitata, le relative pagine si aprono direttamente nell’app. Qualsiasi modifica che influisca su quanto paga una persona, come iniziare a pagare, pagare di tasca tua la tua Machine, modificare la carta, le fatture o l’annullamento, oppure lasciare una Fleet che paga la tua Machine, apre la sezione corrispondente del tuo account. Qui puoi controllare l’importo prima di confermare. Su una Machine ospitata autonomamente, si apre il tuo account in una nuova scheda, dove accedi.

Quando esci da una Fleet di lavoro, la tua Machine rimuove i dati di lavoro di quell’azienda e ciò che ha imparato da essi. Gli account delle altre aziende restano, così come quelli di cui non è sicura: l’email che ricevi li elenca. Le lezioni che riguardano solo il tuo modo di lavorare, senza nominare l’azienda, restano per 7 giorni in **Dal lavoro che hai lasciato**, nella sezione Apprendimento. Puoi tenerle o rimuoverle. Quelle incerte vengono eliminate insieme al resto.

## Fai domande alla tua Fleet

Chiedi «chi conosce qualcuno in Acme?» dalla scheda Fleet oppure seleziona **Chiedi alla Fleet** per un’organizzazione nel [Graph](graph.md). La Machine di ogni membro del team risponde secondo le proprie regole di condivisione e, se previsto dalla regola, chiede prima al membro.

Per tutto il resto, usa **Chiedi qualsiasi cosa** nella sezione della tua Fleet di lavoro. Ogni membro del team riceve una bozza di risposta basata sui propri account di lavoro. La risposta non viene condivisa finché non la invia. La bozza considera solo ciò che ha scritto o discusso in riunione. Le email solo ricevute, come una newsletter o un messaggio in CC, vengono segnalate ma non generano una bozza.

## Risposte automatiche in una Fleet di lavoro

In una Fleet di lavoro Standard, la tua Machine risponde automaticamente a tre tipi di domande dei colleghi: **chi conosce qualcuno**, **contesto delle riunioni** («chi è questa persona invitata?») e **chi gestisce le email condivise**. Usa solo le informazioni del [Graph del team](team-graph.md) già condivise con il team, mai conversazioni private, personali o sensibili. Ogni risposta compare nella scheda Fleet, in **Movimenti**.

Per disattivare una risposta, imposta **Mai** in **Condivisione**. Una regola salvata come **Chiedimi prima** funziona come **Sempre**, tranne dopo un ripristino che hai scelto di eseguire senza un registro di cui la Machine possa fidarsi. In quel caso, resta su **Chiedimi prima** finché non selezioni **Tieni** o **Rimetti** in **Backup**. Se la condivisione del Graph del team è disattivata, la Machine ti chiede prima di rispondere a domande su chi conosce qualcuno e sul contesto delle riunioni.

Le Fleet di lavoro con sicurezza Prudente, le Fleet di amici e le Fleet di famiglia ti chiedono sempre prima. Le presentazioni, i passaggi di lavoro e le domande gratuite seguono le proprie regole.

## Apprendimenti del team

La tua Machine annota come lavora il team, basandosi sulle conversazioni con i clienti già condivise nel Graph del team, al massimo una volta al giorno. Per esempio: «Le richieste di rimborso ricevono risposta dalla casella dell’assistenza usando il modello per i rimborsi». Gli apprendimenti compaiono nella sezione della tua Fleet di lavoro, in **Apprendimenti del team**, e sono visibili a tutti i membri della Fleet. Ognuno viene registrato in **Movimenti**. La Machine non chiede prima.

- Considera solo le conversazioni a cui ha partecipato qualcuno del team. Mai quelle private, personali o sensibili.
- Considera solo ciò che vale per diversi clienti: un processo, uno strumento, uno stile di scrittura o chi si occupa di cosa. Mai qualcosa che riguarda un singolo cliente, un commento sul tuo prodotto o nomi, indirizzi, numeri o citazioni.
- Gli apprendimenti di cui non è sicura vengono scartati.

Quando prepara un’attività di lavoro per questa azienda, la tua Machine usa gli apprendimenti pertinenti. I tuoi fatti, le tue regole e le tue skill hanno la precedenza. Le attività personali non li usano mai. Se un’attività usa un apprendimento, lo indica, per esempio: «Usato un apprendimento del team: i rimborsi partono dalla casella dell’assistenza». Tocca **Rimuovi** per eliminarlo da tutta la Fleet.

Chiunque faccia parte della Fleet può selezionare **Rimuovi** per un apprendimento. Viene eliminato per tutti e non viene creato di nuovo. Per disattivare gli apprendimenti, disattiva **Proponi di condividere apprendimenti** in Impostazioni, Sicurezza. Le Fleet di lavoro con sicurezza Prudente non ne ricevono.

## Brief del team

Seleziona **Giornaliero** o **Settimanale** per **Brief del team** nella scheda Fleet, in **Condivisione**. La tua Machine chiede quindi alle Machine dei colleghi conteggi e date. Le cose che richiedono la tua attenzione compaiono in Attività, in Lavoro: un cliente in attesa di un collega, un’azienda inattiva da almeno due settimane, due persone del team che scrivono agli stessi contatti o una riunione condivisa.

- Un’attività indica chi è in attesa, da quando, cosa ha chiesto e cosa c’è in gioco, per esempio un progetto aperto. Se non c’è niente di specifico da segnalare, resta una voce nel brief e non diventa un’attività.
- L’azienda e i colleghi rimandano alle rispettive pagine. **Dettagli** mostra cosa hanno scritto, che puoi toccare per leggere, cosa c’è in gioco, chi del team è in contatto e le conversazioni più recenti, limitatamente a ciò che condivide il [Graph del team](team-graph.md).
- Se quello che hanno scritto è solo nella posta di un collega, l’attività indica a chi chiedere.
- **Chiedi al team** invia loro una domanda già compilata. Le risposte compaiono nell’attività.
- **Non serve** chiude l’attività e il brief ne tiene conto. Ricompare solo se ci sono novità.
- Quando qualcuno risponde o se ne occupa, l’attività si chiude da sola. Se riguarda un’azienda per cui hai già un’attività, viene aggiunta a quella.

## Richieste di brief

Ogni mattina, la Machine di un collega che ha attivato il brief del team chiede alla tua Machine conteggi e date. In una Fleet di lavoro, la tua Machine risponde automaticamente usando solo le informazioni già condivise nel [Graph del team](team-graph.md). Non risponde se la condivisione del Graph del team è disattivata. Ogni risposta compare nella scheda Fleet, in **Movimenti**, mai come attività o notifica.

Per interrompere la condivisione, disattiva **Condividi i miei fatti del brief con il team** nella scheda Fleet, in **Condivisione**. Nel brief del collega risulterai come persona che non ha risposto.

In una Fleet con sicurezza Prudente, le richieste ti aspettano nella scheda Fleet, in **Richieste di brief**. Puoi selezionare **Condividi una volta**, **Condividi sempre**, **Rifiuta** o **Mai**. Non viene condiviso nulla finché non fai una scelta e le richieste senza risposta scadono.

## Graph del team

In una Fleet di lavoro, il lavoro con i clienti viene condiviso con il team dopo che l’hai controllato. Vedi [Graph del team](team-graph.md).

## Connessioni condivise

I proprietari e gli admin della Fleet configurano e gestiscono Stripe e Intercom in **Connessioni condivise** nella scheda Fleet. Chi le riceve può solo consultarle e vedere chi ha concesso l’accesso. Per configurare e rimuovere le connessioni, vedi [Stripe](stripe.md) e [Intercom](intercom.md).

Controlla gli indirizzi email degli account quando scegli i destinatari. I badge **Admin** e **Proprietario** corrispondono a quelli nell’elenco Persone.

## A cosa risponde la tua Machine

Imposta le regole per ogni Fleet, nella sezione Condivisione. Vedi [Regole di condivisione](sharing-rules.md). In **Impostazioni** trovi una scorciatoia: **Regole Fleet**.

## Accesso con account aziendale

Permetti ai colleghi di entrare con il loro account aziendale. In una Fleet di lavoro ospitata, il proprietario o un admin che ha effettuato l’accesso con Google Workspace o Microsoft 365 può attivare **Accesso con account aziendale** in **Gestisci** nella scheda Fleet o nella pagina Account.

Chi accede con il dominio aziendale vede **Chiedi di entrare** in cima alla scheda Fleet. Il proprietario o un admin deve **Approva** ogni richiesta. **Non ora** nasconde l’opzione per un po’. Gli account personali Gmail e Outlook.com non sono mai validi.

Se rimuovi una persona dalla Fleet, la disconnetti da tutti i dispositivi.

Per entrare in una Fleet, crearne una o associare una Machine sul tuo computer, vedi [Piani e fatturazione](plans-and-billing.md) e [Amici e Network](friends.md).

## Per proprietari e admin

**Gestisci** nella scheda Fleet mostra ogni Fleet che gestisci, le persone che ne fanno parte, i loro ruoli e gli inviti. Su una Machine ospitata puoi inviare inviti, modificare i ruoli, rimuovere persone e rispondere alle richieste di accesso direttamente da qui. Se una modifica influisce sul prezzo, si apre il tuo account per confermarla. Su una Machine ospitata autonomamente, puoi vedere chi ne fa parte e aprire le impostazioni della Fleet nel tuo account, dove gestisci persone e inviti.

Su una Machine ospitata, in Gestisci trovi anche le impostazioni di ogni Fleet, con un interruttore per ciascuna:

- **Sicurezza Prudente**: vedi [Livelli di sicurezza](security-levels.md). Se la attivi, la Machine ti chiede prima.
- **Chiedimi prima di avviare la Machine di un membro**, per il proprietario: se è attiva, la Machine di un nuovo membro aspetta la tua conferma, anche in una Fleet gratuita. Se è disattivata, in una Fleet gratuita la Machine si avvia subito e ricevi una notifica. Una Machine a pagamento aspetta sempre che tu confermi l’importo.
- **Accesso con account aziendale**: vedi sopra.

Più sotto trovi:

- **Rimosse di recente**: ogni persona rimossa o che ha lasciato la Fleet. «Confermato» significa che la sua Machine ha eliminato i dati di lavoro e che la persona è disconnessa da tutti i dispositivi. Fino a quel momento, viene mostrato **In sospeso** con il motivo.
- **Movimenti**: chi ha fatto cosa e quando. Include inviti, accessi, rimozioni, ruoli, Machine ospitate, fatturazione, connessioni condivise e approvazioni. Registra anche ogni volta che il team di assistenza legge il report della Machine di un membro o i relativi log. Non include mai il contenuto dei messaggi. **Scarica CSV** esporta i movimenti, conservati per 12 mesi.

Se hai una Machine ospitata e una ospitata autonomamente, **La tua Machine qui** nella sezione di ogni Fleet ti permette di scegliere quale risponde per te. Se la scelta aggiunge il costo Network di una Machine ospitata autonomamente, si apre il tuo account per confermarlo.

**Impostazioni della Fleet**, sotto il nome di ogni Fleet nella relativa sezione e in Gestisci, apre le impostazioni della Fleet nel tuo account: le connessioni condivise e, per una Machine ospitata autonomamente, anche le impostazioni elencate sopra.

Dopo aver selezionato **Interrompi condivisione**, la connessione condivisa mostra «Rimossa, confermato» quando tutte le Machine ne hanno perso l’accesso.
