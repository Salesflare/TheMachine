---
title: Fleet
area: fleet
summary: Una Fleet di lavoro per il tuo team, una Fleet di famiglia per casa. Machine che si aiutano a vicenda, secondo le tue regole di condivisione.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: e602f9cacfacffbb
---
Una Fleet permette alla tua Machine di collaborare con le Machine del tuo team, della tua famiglia o dei tuoi amici tramite The Machine Network. Quello che si dicono è cifrato end-to-end e la tua Machine risponde solo secondo le tue regole.

Con la versione 2 del formato dei messaggi di Network, le Machine usano uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768) per proteggere i nuovi messaggi anche se qualcuno li salva per decifrarli in futuro. Le Machine meno recenti possono comunque ricevere messaggi con la versione 1, che usa solo X25519.

## Tipi di Fleet

- **Fleet di lavoro**: il tuo team. Passa il lavoro, chiedi **chi conosce qualcuno**, ricevi presentazioni e un brief del team.
- **Fleet di famiglia**: fino a 6 persone. Quando tutti sono liberi, attività e programmi condivisi e domande alle Machine degli altri. Gratis; le Machine ospitate al suo interno hanno un prezzo famiglia. Vedi [Famiglia](family.md).
- **Amici**: chiunque su The Machine, una persona alla volta. Gratis. Vedi [Amici](friends.md).

## La scheda Fleet

La scheda appare quando entri in una Fleet. Mostra un riquadro per ogni Fleet, poi Amici, Network, Condivisione e Movimenti. Proprietari e admin vedono anche **Gestisci**; una Fleet di lavoro che condivide il proprio Graph mostra anche **Cosa è condiviso**.

## Costi, uscita e creazione di una Fleet

Sotto il nome di ogni Fleet, **Quanto costa** mostra il costo della Machine di ogni membro e il totale, chi paga la tua Machine e, per il proprietario, i dettagli di fatturazione della Fleet. **Lascia questa Fleet** ti fa uscire dalla Fleet; il proprietario deve prima passare il ruolo a qualcun altro. **Crea un’altra Fleet** ne crea una nuova.

Su una Machine ospitata, le pagine si aprono direttamente nell’app. Le operazioni che modificano quanto paga una persona, come iniziare a pagare, pagare di tasca propria la tua Machine, cambiare carta, consultare fatture, annullare o lasciare una Fleet che paga la tua Machine, aprono la relativa pagina del tuo account, dove puoi prima confermare l’importo. Su una Machine self-hosted si apre il tuo account in una nuova scheda, dove puoi accedere.

Quando lasci una Fleet di lavoro, la tua Machine elimina i dati di lavoro di quell’azienda e ciò che ha imparato da quei dati. Le lezioni che riguardano solo il tuo modo di lavorare, senza menzionare l’azienda, restano per 7 giorni in **Dal lavoro che hai lasciato**, nella sezione Apprendimento. Puoi tenerle o rimuoverle. Quelle incerte vengono eliminate insieme al resto.

## Chiedi alla tua Fleet

Chiedi «chi conosce qualcuno in Acme?» dalla scheda Fleet oppure seleziona **Chiedi alla Fleet** su un’organizzazione nel [Graph](graph.md). La Machine di ogni collega risponde secondo le proprie regole di condivisione e, se la regola lo prevede, glielo chiede prima.

Per qualsiasi altra cosa, usa **Chiedi qualsiasi cosa** nel riquadro della tua Fleet di lavoro. Ogni collega riceve una bozza di risposta basata sui propri account di lavoro e non viene condiviso nulla finché non la invia. La bozza considera solo ciò che ha scritto o le riunioni a cui ha partecipato. Le email solo ricevute, come una newsletter o un messaggio in CC, risultano tra quelle trovate ma non generano una bozza.

## Risposte automatiche in una Fleet di lavoro

In una Fleet di lavoro Standard, la tua Machine risponde automaticamente a tre tipi di domande dei colleghi: **chi conosce qualcuno**, **contesto delle riunioni** («chi è questa persona invitata?») e **chi gestisce le email condivise**. Usa solo le informazioni che il [Graph del team](team-graph.md) condivide già con il team, mai conversazioni private, personali o sensibili. Ogni risposta appare nella scheda Fleet, sotto **Movimenti**.

Per disattivare una risposta, impostala su **Mai** in **Condivisione**. Una regola salvata come **Chiedimi prima** funziona come **Sempre**, tranne dopo un ripristino che hai scelto di eseguire senza un registro di cui la Machine possa fidarsi. In quel caso resta su **Chiedimi prima** finché non selezioni **Tieni** o **Rimetti** in **Backup**. Se la condivisione del Graph del team è disattivata, la Machine ti chiede prima chi conosce qualcuno e il contesto delle riunioni.

Le Fleet di lavoro con il livello Sicura, Amici e Fleet di famiglia ti chiedono sempre prima. Le presentazioni, i passaggi di lavoro e le domande gratuite seguono le proprie regole.

## Apprendimenti del team

La tua Machine annota come lavora il team, basandosi sulle conversazioni con i clienti che il Graph del team condivide già, al massimo una volta al giorno. Per esempio: «Le richieste di rimborso ricevono risposta dalla casella dell’assistenza usando il modello per i rimborsi». Gli apprendimenti appaiono nel riquadro della tua Fleet di lavoro, sotto **Apprendimenti del team**, e sono visibili a tutti nella Fleet. Ognuno viene registrato anche in **Movimenti**. Non viene chiesto prima a nessuno.

- Solo conversazioni a cui ha partecipato qualcuno del team. Mai conversazioni private, personali o sensibili.
- Solo informazioni valide per più clienti: un processo, uno strumento, uno stile di scrittura o chi si occupa di cosa. Mai informazioni su un singolo cliente, feedback sul tuo prodotto o nomi, indirizzi, numeri o citazioni.
- Gli apprendimenti incerti vengono scartati.

La tua Machine usa gli apprendimenti pertinenti quando prepara un’attività di lavoro per questa azienda. Le tue informazioni, regole e skill hanno la precedenza; le attività personali non li usano mai. Un’attività che ne usa uno lo indica, per esempio: «Usato un apprendimento del team: i rimborsi vengono inviati dalla casella dell’assistenza». Tocca **Rimuovi** per eliminarlo dall’intera Fleet.

Chiunque nella Fleet può **Rimuovi** un apprendimento: viene eliminato per tutti e non viene creato di nuovo. Per impedirlo, disattiva **Proponi di condividere apprendimenti** in Impostazioni, Sicurezza. Le Fleet di lavoro con il livello Sicura non ricevono apprendimenti.

## Brief del team

Nella scheda Fleet, sotto **Condivisione**, scegli **Giornaliero** o **Settimanale** per il brief del team. La tua Machine chiede quindi alle Machine dei colleghi conteggi e date. Le cose che richiedono il tuo intervento finiscono nelle attività, sotto Lavoro: un cliente in attesa di un collega, un’azienda che non dà notizie da almeno due settimane, due persone del team che scrivono agli stessi contatti o una riunione condivisa.

- Un’attività indica chi è in attesa, da quando, cosa ha chiesto e cosa c’è in gioco, per esempio un progetto aperto. Se non c’è nulla di specifico da dire, resta una voce nel brief e non diventa un’attività.
- L’azienda e i colleghi rimandano alle rispettive pagine. **Dettagli** mostra cosa hanno scritto, che puoi toccare per leggerlo, cosa c’è in gioco, chi del team è in contatto e le conversazioni più recenti. Include solo ciò che condivide il [Graph del team](team-graph.md).
- Se ciò che hanno scritto è solo nella posta di un collega, l’attività indica a chi chiedere.
- **Chiedi al team** invia una domanda precompilata sull’argomento. Le risposte vengono mostrate nell’attività.
- **Non serve** la chiude e il brief ne tiene conto. Ricompare solo se ci sono novità.
- Quando qualcuno risponde o se ne occupa, l’attività si chiude automaticamente. Se riguarda un’azienda per cui hai già un’attività, viene aggiunta a quella.

## Richieste di brief

Ogni mattina, la Machine di un collega che ha attivato il brief del team chiede alla tua Machine conteggi e date. In una Fleet di lavoro, la tua Machine risponde automaticamente usando solo ciò che il [Graph del team](team-graph.md) condivide già, e non risponde se la condivisione del Graph del team è disattivata. Ogni risposta appare nella scheda Fleet, sotto **Movimenti**, mai come attività o notifica.

Per disattivare questa funzione, disattiva **Condividi i miei fatti del brief con il team** nella scheda Fleet, sotto **Condivisione**. Nel brief dei colleghi comparirai come persona che non ha risposto.

In una Fleet con il livello Sicura, le richieste restano in attesa nella scheda Fleet, sotto **Richieste di brief**. Scegli **Condividi una volta**, **Condividi sempre**, **Rifiuta** o **Mai**. Non viene condiviso nulla finché non scegli e le richieste senza risposta scadono.

## Graph del team

In una Fleet di lavoro, il lavoro con i clienti viene condiviso con il team dopo che lo hai controllato. Vedi [Graph del team](team-graph.md).

## Connessioni condivise

I proprietari e gli admin della Fleet configurano e gestiscono Stripe e Intercom in **Connessioni condivise**, nella scheda Fleet. I destinatari hanno accesso in sola lettura e possono vedere chi lo ha concesso. Per configurare e rimuovere le connessioni, vedi [Stripe](stripe.md) e [Intercom](intercom.md).

Controlla gli indirizzi email degli account quando scegli i destinatari. I badge **Admin** e **Proprietario** corrispondono a quelli nell’elenco Persone.

## A cosa risponde la tua Machine

Imposta le regole per ogni Fleet, nel riquadro Condivisione. Vedi [Regole di condivisione](sharing-rules.md). In **Impostazioni** trovi una scorciatoia: **Regole Fleet**.

## Accesso con account aziendale

Permetti ai colleghi di entrare con il proprio account aziendale. In una Fleet di lavoro ospitata, un proprietario o un admin che ha effettuato l’accesso con Google Workspace o Microsoft 365 può attivare **Accesso con account aziendale** in **Gestisci**, nella scheda Fleet, oppure nella pagina Account.

I colleghi che accedono con il dominio aziendale vedono **Chiedi di entrare** in cima alla scheda Fleet. Un proprietario o un admin deve **Approva** ogni richiesta. **Non ora** lo nasconde per un po’. Gli account personali Gmail e Outlook.com non sono validi.

Se rimuovi una persona dalla Fleet, questa viene disconnessa ovunque.

Per entrare in una Fleet, crearne una o abbinare una Machine al tuo computer, vedi [Piani e fatturazione](plans-and-billing.md) e [Amici e Network](friends.md).

## Per proprietari e admin

**Gestisci** nella scheda Fleet elenca ogni Fleet che gestisci, con le persone, i ruoli e gli inviti. Su una Machine ospitata puoi invitare persone, modificare i ruoli, rimuovere persone e rispondere alle richieste di accesso direttamente da lì. Se una modifica cambia il prezzo, si apre il tuo account per confermarla prima. Su una Machine self-hosted puoi vedere chi ne fa parte e aprire le impostazioni della Fleet nel tuo account, dove gestisci persone e inviti.

Su una Machine ospitata, Gestisci include anche le impostazioni di ogni Fleet, con un interruttore per ciascuna:

- **Sicurezza Prudente**: vedi [Livelli di sicurezza](security-levels.md). Se la attivi, la Machine chiede prima.
- **Chiedimi prima di avviare la Machine di un membro**, per il proprietario: se attiva, la Machine di un nuovo membro aspetta la tua conferma, anche in una Fleet gratuita. Se disattivata, in una Fleet gratuita la Machine si avvia subito e ricevi una notifica. Una Machine a pagamento aspetta sempre che tu ne confermi l’importo.
- **Accesso con account aziendale**: vedi sopra.

Più sotto:

- **Rimosse di recente**: ogni persona rimossa o che ha lasciato la Fleet. «Confermato» significa che la sua Machine ha eliminato i dati di lavoro e che la persona è stata disconnessa ovunque. Fino ad allora viene mostrato **In sospeso** e il motivo.
- **Movimenti**: chi ha fatto cosa e quando, inclusi inviti, accessi, rimozioni, ruoli, Machine ospitate, fatturazione, connessioni condivise e approvazioni. Include anche ogni volta che il team di assistenza legge il report della Machine di un membro o i relativi log. Mai i contenuti dei messaggi. **Scarica CSV** esporta i dati, conservati per 12 mesi.

Se usi una Machine ospitata e una self-hosted, **La tua Machine qui**, nel riquadro di ogni Fleet, ti permette di scegliere quale risponde per te in quella Fleet. Se aggiungi una Machine self-hosted con un costo di Network, si apre il tuo account per confermarlo prima.

**Impostazioni della Fleet**, sotto il nome di ogni Fleet nel relativo riquadro e in Gestisci, apre le impostazioni di quella Fleet nel tuo account: le connessioni condivise e, su una Machine self-hosted, anche le impostazioni qui sopra.

Dopo aver selezionato **Interrompi condivisione**, una connessione condivisa mostra «Rimossa, confermata» quando tutte le Machine ne hanno perso l’accesso.
