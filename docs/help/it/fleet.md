---
title: Fleet
area: fleet
summary: Una Fleet di lavoro per il tuo team, una Fleet di famiglia per casa. Machine che si aiutano a vicenda, secondo le tue regole di condivisione.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: dac162cfc8cbd610
---
Una Fleet permette alla tua Machine di collaborare con le Machine del tuo team, della tua famiglia o dei tuoi amici attraverso The Machine Network. Ciò che si comunicano è protetto con crittografia end-to-end e la tua Machine risponde solo secondo le tue regole.

Con la versione 2 del formato dei messaggi di Network, le Machine usano uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768) per proteggere i nuovi messaggi se qualcuno li salva per decifrarli in seguito. Le Machine meno recenti possono comunque ricevere messaggi con la versione 1, che usa solo X25519.

## Tipi di Fleet

- **Fleet di lavoro**: il tuo team. Passa il lavoro, chiedi **chi conosce qualcuno**, ricevi presentazioni e un brief del team.
- **Fleet di famiglia**: fino a 6 persone. Quando tutti sono disponibili, attività e programmi condivisi, e domande alle Machine degli altri. È gratis; le Machine ospitate al suo interno hanno un prezzo per famiglie. Vedi [Famiglia](family.md).
- **Amici**: chiunque usi The Machine, uno alla volta. È gratis. Vedi [Amici](friends.md).

## La scheda Fleet

La scheda appare quando entri in una Fleet. Include un pannello per ogni Fleet, poi Amici, Network, Condivisione e Movimenti. Proprietari e admin vedono anche **Gestisci**. Una Fleet di lavoro che condivide il suo Graph mostra anche **Cosa è condiviso**.

## Costi, uscita e creazione di una Fleet

Sotto il nome di ogni Fleet, **Quanto costa** mostra i posti disponibili, chi paga la tua Machine e, per il proprietario, la carta e le fatture della Fleet. **Lascia questa Fleet** ti fa uscire dalla Fleet; prima, il proprietario deve passare la gestione a qualcun altro. **Crea un’altra Fleet** ne crea una nuova.

Ogni opzione apre la relativa sezione del tuo account. Se il prezzo cambia, prima ti viene mostrato l’importo da confermare. Su una Machine ospitata autonomamente, si apre il tuo account in una nuova scheda, dove puoi accedere.

Quando lasci una Fleet di lavoro, la tua Machine rimuove i dati di lavoro di quell’azienda e ciò che ha appreso da quei dati. Gli apprendimenti che riguardano solo il tuo modo di lavorare, senza nominare l’azienda, restano per 7 giorni in **Dal lavoro che hai lasciato**, nella sezione Apprendimento. Puoi tenerli o rimuoverli. Quelli incerti vengono eliminati insieme agli altri.

## Chiedi alla tua Fleet

Fai una domanda come «chi conosce qualcuno in Acme?» dalla scheda Fleet, oppure seleziona **Chiedi alla Fleet** su un’organizzazione nel [Graph](graph.md). La Machine di ogni compagno di team risponde secondo le proprie regole di condivisione e, se previsto dalle regole, chiede prima a quella persona.

Per tutto il resto, usa **Chiedi qualsiasi cosa** nel pannello della tua Fleet di lavoro. Ogni compagno di team riceve una bozza di risposta basata sui propri account di lavoro, che non viene condivisa finché non la invia. La bozza considera solo ciò che ha scritto o discusso in riunione. Le email ricevute ma a cui non ha risposto, come una newsletter o un messaggio in copia, risultano tra i contenuti trovati, ma non vengono incluse nella bozza.

## Risposte automatiche in una Fleet di lavoro

In una Fleet di lavoro standard, la tua Machine risponde automaticamente a tre tipi di domande dei compagni di team: **chi conosce qualcuno**, **contesto delle riunioni** («chi è questa persona invitata?») e **chi gestisce le email condivise**. Usa solo le informazioni già condivise con il team nel [Graph del team](team-graph.md), mai conversazioni private, personali o sensibili. Ogni risposta appare nella scheda Fleet, sotto **Movimenti**.

Per disattivare una risposta, impostala su **Mai** in **Condivisione**. Una regola impostata su **Chiedimi prima** vale come **Sempre**, tranne dopo un ripristino che hai scelto di eseguire senza un registro affidabile per la Machine: in quel caso resta su **Chiedimi prima** finché non la **Tieni** o la **Rimetti** in **Backup**. Se la condivisione del Graph del team è disattivata, le domande su chi conosce qualcuno e sul contesto delle riunioni ti vengono sottoposte prima.

Le Fleet di lavoro con Sicurezza Prudente, le Fleet di famiglia e le Fleet di amici chiedono comunque prima a te. Le presentazioni, i passaggi di lavoro e le domande gratuite seguono le proprie regole.

## Apprendimenti del team

La tua Machine annota come lavora il team, basandosi sulle conversazioni con i clienti già condivise nel Graph del team, al massimo una volta al giorno. Per esempio: «Le richieste di rimborso ricevono risposta dalla casella dell’assistenza usando il modello per i rimborsi». Gli apprendimenti appaiono nel pannello della tua Fleet di lavoro, sotto **Apprendimenti del team**, e sono visibili a tutti nella Fleet. Ognuno viene registrato anche in **Movimenti**. Non viene chiesto prima a nessuno.

- Solo conversazioni a cui ha partecipato qualcuno del team. Mai conversazioni private, personali o sensibili.
- Solo informazioni valide per più clienti: un processo, uno strumento, uno stile di scrittura o chi si occupa di cosa. Mai informazioni su un singolo cliente, feedback sul tuo prodotto o nomi, indirizzi, numeri e citazioni.
- Gli apprendimenti incerti vengono scartati.

La tua Machine usa gli apprendimenti pertinenti quando prepara un’attività di lavoro per questa azienda. I tuoi fatti, le tue regole e le tue skill hanno la precedenza, e le attività personali non li usano. Se un’attività ne usa uno, lo indica, per esempio: «È stato usato un apprendimento del team: i rimborsi vengono inviati dalla casella dell’assistenza». Tocca **Rimuovi** per eliminarlo dall’intera Fleet.

Chiunque nella Fleet può **Rimuovi** un apprendimento: viene eliminato per tutti e non viene creato di nuovo. Per disattivare questa funzione, vai in Impostazioni, Sicurezza e disattiva **Proponi di condividere apprendimenti**. Le Fleet di lavoro con Sicurezza Prudente non ricevono apprendimenti.

## Brief del team

Seleziona **Giornaliero** o **Settimanale** per **Brief del team** nella scheda Fleet, sotto **Condivisione**. La tua Machine chiede quindi alle Machine dei compagni di team conteggi e date. Ciò che richiede la tua attenzione appare in Attività, sotto Lavoro: un cliente in attesa di risposta da un compagno di team, un’azienda senza attività da almeno due settimane, due persone del team che scrivono agli stessi contatti o una riunione condivisa.

- Un’attività indica chi deve occuparsene, da quando, cosa ha chiesto e cosa c’è in gioco, per esempio un progetto aperto. Se non ci sono informazioni specifiche da aggiungere, resta una voce nel brief e non diventa un’attività.
- L’azienda e i compagni di team rimandano alle rispettive pagine. **Dettagli** mostra cosa hanno scritto (toccalo per leggerlo), cosa c’è in gioco, chi del team è in contatto e le conversazioni più recenti, solo quelle condivise nel [Graph del team](team-graph.md).
- Se ciò che hanno scritto si trova solo nella posta di un compagno di team, l’attività indica a chi chiedere.
- **Chiedi al team** invia una domanda precompilata sull’argomento. Le risposte appaiono nell’attività.
- **Non serve** chiude l’attività e aiuta il brief a imparare. Ricompare solo se ci sono novità.
- Quando qualcuno risponde o se ne occupa, l’attività si chiude automaticamente. Se riguarda un’azienda per cui hai già un’attività, viene aggiunta a quella esistente.

## Richieste di brief

Ogni mattina, un compagno di team con il brief attivo chiede alla tua Machine conteggi e date. In una Fleet di lavoro, la tua Machine risponde automaticamente usando solo le informazioni già condivise nel [Graph del team](team-graph.md). Non risponde se la condivisione del Graph del team è disattivata. Ogni risposta appare nella scheda Fleet, sotto **Movimenti**, mai come attività o notifica.

Per disattivare questa opzione, disattiva **Condividi i miei fatti del brief con il team** nella scheda Fleet, sotto **Condivisione**. Nel brief dei compagni di team risulterai senza risposta.

In una Fleet con Sicurezza Prudente, le richieste ti aspettano nella scheda Fleet, sotto **Richieste di brief**: puoi selezionare **Condividi una volta**, **Condividi sempre**, **Rifiuta** o **Mai**. Non viene condiviso nulla finché non scegli un’opzione. Le richieste senza risposta scadono.

## Graph del team

In una Fleet di lavoro, il lavoro con i clienti viene condiviso con il team dopo che lo hai controllato. Vedi [Graph del team](team-graph.md).

## Connessioni condivise

I proprietari e gli admin della Fleet configurano e gestiscono Stripe e Intercom in **Connessioni condivise** nella scheda Fleet. Chi le riceve ha accesso in sola lettura e può vedere chi l’ha concesso. Per configurare o rimuovere una connessione, vedi [Stripe](stripe.md) e [Intercom](intercom.md).

Controlla le email degli account quando scegli i destinatari. I badge **Admin** e **Proprietario** corrispondono all’elenco Persone.

## A cosa risponde la tua Machine

Imposta le regole per ogni Fleet nel pannello Condivisione. Vedi [Regole di condivisione](sharing-rules.md). In **Impostazioni** trovi una scorciatoia: **Regole Fleet**.

## Accesso con account aziendale

Consenti ai compagni di team di entrare con il proprio account aziendale. In una Fleet di lavoro ospitata, il proprietario o un admin che ha effettuato l’accesso con Google Workspace o Microsoft 365 può attivare **Accesso con account aziendale** in **Gestisci** nella scheda Fleet, oppure nella pagina Account.

Chi accede con il dominio aziendale vede **Chiedi di entrare** in cima alla scheda Fleet. Un proprietario o un admin deve **Approva** ogni richiesta. **Non ora** nasconde la richiesta per un po’. Gli account personali Gmail e Outlook.com non sono validi.

Se rimuovi una persona dalla Fleet, viene disconnessa ovunque.

Per entrare in una Fleet, crearne una o associare una Machine sul tuo computer, vedi [Piani e fatturazione](plans-and-billing.md) e [Amici e Network](friends.md).

## Per proprietari e admin

**Gestisci** nella scheda Fleet mostra ogni Fleet che gestisci, con le persone, i ruoli e gli inviti. Su una Machine ospitata puoi invitare persone, cambiare ruoli, rimuoverle e rispondere alle richieste di accesso direttamente da qui. Se una modifica incide sul prezzo, si apre prima il tuo account per confermarla. Su una Machine ospitata autonomamente, puoi vedere chi ne fa parte e aprire le impostazioni della Fleet nel tuo account, dove gestisci persone e inviti.

Su una Machine ospitata, Gestisci include anche le impostazioni di ogni Fleet, con un interruttore per ciascuna opzione:

- **Sicurezza Prudente**: vedi [Livelli di sicurezza](security-levels.md). Se la attivi, viene chiesta una conferma.
- **Chiedimi prima di avviare la Machine di un membro**, per il proprietario: se attiva, la Machine di un nuovo membro aspetta la tua approvazione, anche in una Fleet gratuita. Se disattivata, in una Fleet gratuita la Machine si avvia subito e ricevi una notifica. Una Machine a pagamento aspetta sempre che tu confermi l’importo.
- **Accesso con account aziendale**: vedi sopra.

Più sotto trovi:

- **Rimosse di recente**: ogni persona rimossa o che ha lasciato la Fleet. «Confermata» significa che la sua Machine ha eliminato i dati di lavoro e che la persona è stata disconnessa ovunque. Fino ad allora, viene mostrato **In attesa** e il motivo.
- **Movimenti**: chi ha fatto cosa e quando: inviti, accessi, rimozioni, ruoli, Machine ospitate, fatturazione, connessioni condivise e approvazioni. Viene registrato anche ogni accesso del team dell’assistenza al report o ai registri della Machine di un membro. Mai il contenuto dei messaggi. **Scarica CSV** esporta i dati. Conservati per 12 mesi.

Se usi una Machine ospitata e una ospitata autonomamente, **La tua Machine qui** nel pannello di ogni Fleet ti permette di scegliere quale risponde per te. Se la scelta aggiunge il costo di Network di una Machine ospitata autonomamente, si apre prima il tuo account per confermarlo.

**Impostazioni della Fleet**, sotto il nome di ogni Fleet nel relativo pannello e in Gestisci, apre le impostazioni della Fleet nel tuo account: connessioni condivise e, su una Machine ospitata autonomamente, anche le impostazioni descritte sopra.

Dopo aver selezionato **Interrompi condivisione**, la connessione condivisa mostra «Rimossa, confermata» quando tutte le Machine ne hanno perso l’accesso.
