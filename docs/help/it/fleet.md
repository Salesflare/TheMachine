---
title: Fleet
area: fleet
summary: Una Fleet di lavoro per il tuo team, una Fleet di famiglia per la casa. Machine che si aiutano a vicenda, secondo le tue regole di condivisione.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: 5fd397e948d97541
---
Una Fleet permette alla tua Machine di lavorare con le Machine del tuo team, della tua famiglia o delle tue amicizie, tramite The Machine Network. Quello che si dicono è crittografato end-to-end e la tua Machine risponde solo secondo le tue regole.

Con la versione 2 del formato dei messaggi di Network, le Machine usano uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768) per proteggere i nuovi messaggi nel caso qualcuno li salvi per decifrarli in seguito. Le Machine meno recenti possono comunque ricevere messaggi con la versione 1, che usa solo X25519.

## Tipi di Fleet

- **Fleet di lavoro**: il tuo team. Passa il lavoro, chiedi chi conosce qualcuno, fai presentazioni e ricevi un brief del team.
- **Fleet di famiglia**: fino a 6 persone. Quando tutti sono disponibili, condividete attività e piani, e fate domande alle Machine degli altri. Gratis; le Machine ospitate al suo interno hanno una tariffa famiglia. Vedi [Famiglia](family.md).
- **Amici**: chiunque usi The Machine, una persona alla volta. Gratis. Vedi [Amici](friends.md).

## La scheda Fleet

La scheda compare quando entri in una Fleet. Include un riquadro per ogni Fleet, poi Amici, Network, Condivisione e Movimenti. I proprietari e gli amministratori vedono anche **Gestisci**, mentre una Fleet di lavoro che condivide il suo Graph vede **Cosa è condiviso**.

## Costi, uscita e creazione di una Fleet

Sotto il nome di ogni Fleet, **Quanto costa** mostra i suoi posti, chi paga la tua Machine e, per il proprietario, la carta e le fatture della Fleet. **Lascia questa Fleet** ti fa uscire dalla Fleet; prima, il proprietario deve passarla a un’altra persona. **Crea un’altra Fleet** ne crea una nuova.

Ogni opzione apre la sezione corrispondente del tuo account. Se il prezzo cambia, prima ti viene mostrato l’importo da confermare. Su una Machine ospitata da te, si apre il tuo account in una nuova scheda, dove puoi accedere.

Quando lasci una Fleet di lavoro, la tua Machine rimuove i dati di lavoro di quell’azienda e ciò che ha appreso da essi. Le informazioni apprese solo sul tuo modo di lavorare, senza riferimenti all’azienda, restano per 7 giorni in **Dal lavoro che hai lasciato**, nella sezione Apprendimento: puoi tenerle o rimuoverle. Quelle incerte vengono eliminate insieme al resto.

## Chiedi alla tua Fleet

Dalla scheda Fleet, chiedi «chi conosce qualcuno in Acme?» oppure seleziona **Chiedi alla Fleet** per un’organizzazione nel [Graph](graph.md). La Machine di ogni collega risponde secondo le sue regole di condivisione e, se la regola lo prevede, prima chiede il permesso.

Per qualsiasi altra domanda, usa **Chiedi qualsiasi cosa** nel riquadro della tua Fleet di lavoro. Ogni collega riceve una bozza di risposta basata sui propri account di lavoro, che non viene inviata finché non la invia. La bozza include solo ciò che ha scritto o discusso in riunione. Le email solo ricevute, come una newsletter o un messaggio in copia, risultano tra i risultati ma non generano bozze.

## Risposte automatiche in una Fleet di lavoro

In una Fleet di lavoro Standard, la tua Machine risponde automaticamente a tre tipi di domande dei colleghi: **chi conosce qualcuno**, **contesto delle riunioni** («chi è questo ospite?») e **chi gestisce le email condivise**. Usa solo ciò che il [Graph del team](team-graph.md) condivide già con il tuo team, mai conversazioni private, personali o sensibili. Ogni risposta compare nella scheda Fleet, sotto **Movimenti**.

Per disattivare una risposta, impostala su **Mai** in **Condivisione**. Una regola salvata come **Chiedimi prima** funziona come **Sempre**, tranne dopo un ripristino che hai scelto di eseguire senza un registro di cui la Machine possa fidarsi. In quel caso, resta su **Chiedimi prima** finché non selezioni **Tieni** o **Rimetti** in **Backup**. Se la condivisione del Graph del team è disattivata, la Machine ti chiede prima il permesso per rispondere a domande su chi conosce qualcuno e sul contesto delle riunioni.

Le Fleet di lavoro con approvazione, Friends e Family continuano a chiederti prima il permesso. Le presentazioni tramite contatto, i passaggi di lavoro e le domande gratuite seguono le proprie regole.

## Apprendimenti del team

La tua Machine registra il modo di lavorare del team, a partire dalle conversazioni con i clienti già condivise dal Graph del team, al massimo una volta al giorno. Per esempio: «Le richieste di rimborso ricevono risposta dalla casella dell’assistenza con il modello per i rimborsi». Gli apprendimenti compaiono nel riquadro della tua Fleet di lavoro, sotto **Apprendimenti del team**, e sono visibili a tutti nella Fleet. Ognuno viene registrato in **Movimenti**. Non viene chiesto il permesso prima di condividerli.

- Solo conversazioni a cui ha partecipato qualcuno del tuo team. Mai quelle private, personali o sensibili.
- Solo informazioni valide per più clienti: un processo, uno strumento, uno stile di scrittura o chi si occupa di cosa. Mai informazioni su un singolo cliente, feedback sul tuo prodotto o nomi, indirizzi, numeri e citazioni.
- Gli apprendimenti di cui non è sicura vengono scartati.

Quando prepara un’attività di lavoro per questa azienda, la tua Machine usa gli apprendimenti pertinenti. Prima vengono i tuoi fatti, le tue regole e le tue skill, e le attività personali non li usano mai. Se un’attività usa un apprendimento, lo indica, per esempio: «Usato un apprendimento del team: i rimborsi vengono inviati dalla casella dell’assistenza». Tocca **Rimuovi** per eliminarlo per tutta la Fleet.

Chiunque nella Fleet può **Rimuovi** un apprendimento: viene eliminato per tutti e non viene creato di nuovo. Per impedire che vengano proposti, disattiva **Proponi di condividere apprendimenti** in Impostazioni, Sicurezza. Le Fleet di lavoro con approvazione non ne ricevono.

## Brief del team

Seleziona **Giornaliero** o **Settimanale** per **Brief del team** nella scheda Fleet, sotto **Condivisione**. La tua Machine chiede alle Machine dei colleghi conteggi e date. Ciò che richiede il tuo intervento compare in Attività, sotto Lavoro: un cliente in attesa di un collega, un’azienda inattiva da almeno due settimane, due persone del team che scrivono agli stessi contatti o una riunione condivisa.

- Un’attività indica chi deve rispondere, da quando, cosa ha chiesto e cosa c’è in gioco, per esempio un progetto aperto. Se non c’è niente di specifico da dire, resta una riga nel brief e non diventa un’attività.
- L’azienda e i colleghi rimandano alle rispettive pagine. **Dettagli** mostra cosa hanno scritto (toccalo per leggerlo), cosa c’è in gioco, chi del team è in contatto e le conversazioni più recenti, solo quelle condivise dal [Graph del team](team-graph.md).
- Se ciò che hanno scritto si trova solo nelle email di un collega, l’attività ti dice a chi chiedere.
- **Chiedi al team** invia una domanda precompilata sull’argomento. Le risposte compaiono nell’attività.
- **Non serve** chiude l’attività e il brief ne tiene conto. Ricompare solo se ci sono novità.
- Se qualcuno risponde o se ne occupa, l’attività si chiude automaticamente. Se riguarda un’azienda per cui hai già un’attività, viene aggiunta a quella.

## Richieste di brief

Ogni mattina, un collega che ha attivato il brief del team chiede alla tua Machine conteggi e date. In una Fleet di lavoro, la tua Machine risponde automaticamente usando solo ciò che il [Graph del team](team-graph.md) condivide già, e non risponde se la condivisione del Graph del team è disattivata. Ogni risposta compare nella scheda Fleet, sotto **Movimenti**, mai come attività o notifica.

Per interrompere la condivisione, disattiva **Condividi i miei fatti del brief con il team** nella scheda Fleet, sotto **Condivisione**. Nel brief dei colleghi risulterai senza risposta.

In una Fleet con approvazione, le richieste restano in attesa nella scheda Fleet, sotto **Richieste di brief**. Puoi selezionare **Condividi una volta**, **Condividi sempre**, **Rifiuta** o **Mai**. Non viene condiviso nulla finché non fai una scelta; le richieste senza risposta scadono.

## Graph del team

In una Fleet di lavoro, il lavoro con i clienti viene condiviso con il team dopo che lo hai controllato. Vedi [Graph del team](team-graph.md).

## Connessioni condivise

Il proprietario o un amministratore può collegare Stripe o Intercom una volta e condividerli con il team, da **Connessioni condivise** nella scheda Fleet. I colleghi possono consultarli, ma non modificarli, e vedono chi li ha condivisi. Solo gli amministratori possono modificarli o interromperne la condivisione. Vedi [Stripe](stripe.md) e [Intercom](intercom.md).

## A cosa risponde la tua Machine

Imposta le regole per ogni Fleet nella scheda Condivisione. Vedi [Regole di condivisione](sharing-rules.md). In **Impostazioni** trovi una scorciatoia: **Regole Fleet**.

## Accesso con l’account aziendale

Permetti ai colleghi di entrare con il loro account aziendale. In una Fleet di lavoro ospitata, il proprietario o un amministratore che ha effettuato l’accesso con Google Workspace o Microsoft 365 può attivare **Accesso con l’account aziendale** nella pagina Account.

Chi accede con il dominio aziendale vede **Chiedi di entrare**. Il proprietario o un amministratore deve **Approva** ogni richiesta. Gli account Gmail personali e Outlook.com non sono validi.

Rimuovendo una persona dalla Fleet, la disconnetti ovunque.

Per entrare in una Fleet, crearne una o abbinare una Machine sul tuo computer, vedi [Piani e fatturazione](plans-and-billing.md) e [Amici e Network](friends.md).

## Per proprietari e amministratori

**Gestisci** nella scheda Fleet mostra tutte le Fleet che gestisci, con i rispettivi membri, ruoli e inviti. Su una Machine ospitata, puoi invitare persone, cambiare ruoli, rimuovere membri e rispondere alle richieste di accesso direttamente da qui. Se una modifica cambia il prezzo, si apre il tuo account per confermarla. Su una Machine ospitata da te, puoi vedere chi ne fa parte e aprire le impostazioni della Fleet nel tuo account, dove gestisci membri e inviti.

**Impostazioni della Fleet**, sotto il nome di ogni Fleet nel relativo riquadro e in Gestisci, apre le impostazioni della Fleet nel tuo account: connessioni condivise, sicurezza, accesso con l’account aziendale, quali Machine rispondono e le due opzioni seguenti:

- **Rimossi di recente**: ogni persona rimossa o che ha lasciato la Fleet. «Rimosso, confermato» significa che la Machine ha eliminato i dati di lavoro e che la persona è stata disconnessa ovunque. Fino ad allora, compare **In attesa** con il motivo.
- **Movimenti**: chi ha fatto cosa e quando, per esempio inviti, ingressi, rimozioni, ruoli, Machine ospitate, fatturazione, connessioni condivise e approvazioni. Mostra anche ogni volta che il team dell’assistenza ha consultato il report o i registri della Machine di un membro. Mai il contenuto dei messaggi. **Scarica CSV** esporta i dati. Conservati per 12 mesi.

**Chiedimi prima di avviare la Machine di un membro**, per il proprietario: se attiva, la Machine di un nuovo membro aspetta la tua conferma, anche in una Fleet gratuita. Se disattiva, in una Fleet gratuita si avvia subito e ricevi una notifica. Una Machine a pagamento aspetta sempre che tu confermi l’importo.

Dopo **Interrompi condivisione**, una connessione condivisa mostra «Rimosso, confermato» quando tutte le Machine ne hanno perso l’accesso.
