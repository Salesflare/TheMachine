---
title: Fleet
area: fleet
summary: Una Fleet di lavoro per il tuo team, una Fleet di famiglia per casa. Le Machine si aiutano, seguendo le tue regole di condivisione.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: 7e96b4c09dbccb4b
---
Una Fleet permette alla tua Machine di collaborare con le Machine del tuo team, della tua famiglia o dei tuoi amici tramite The Machine Network. Le informazioni che si scambiano sono crittografate end-to-end e la tua Machine risponde solo secondo le tue regole.

## Tipi di Fleet

- **Fleet di lavoro**: il tuo team. Passa il lavoro, chiedi **chi conosce qualcuno**, fai presentazioni e consulta un brief del team.
- **Fleet di famiglia**: fino a 6 persone. Quando c’è tempo per tutti, attività e programmi condivisi e domande alle rispettive Machine. Gratis; le Machine ospitate al suo interno hanno una tariffa famiglia. Vedi [Famiglia](family.md).
- **Amici**: chiunque usi The Machine, una persona alla volta. Gratis. Vedi [Amici](friends.md).

## La scheda Fleet

La scheda compare quando entri in una Fleet. Include un pannello per ogni Fleet, poi Amici, Network, Condivisione e Movimenti. Proprietari e amministratori vedono anche **Gestisci**; una Fleet di lavoro che condivide il proprio Graph mostra anche **Cosa è condiviso**.

## Costi, uscita e creazione di una Fleet

Sotto il nome di ogni Fleet, **Quanto costa** mostra i posti, chi paga la tua Machine e, per il proprietario, la carta e le fatture della Fleet. **Lascia questa Fleet** ti fa uscire dalla Fleet; il proprietario deve prima passarla a un’altra persona. **Crea un’altra Fleet** ne crea una nuova.

Ogni voce apre la relativa sezione del tuo account. Se una modifica cambia il prezzo, prima ti mostra l’importo da confermare. Su una Machine ospitata, si apre il tuo account in una nuova scheda, dove puoi accedere.

Quando lasci una Fleet di lavoro, la tua Machine elimina i dati di lavoro di quell’azienda e ciò che ha imparato da quei dati. Le informazioni che riguardano solo il tuo modo di lavorare, senza citare l’azienda, restano per 7 giorni in **Dal lavoro che hai lasciato**, nella sezione Apprendimento: puoi conservarle o eliminarle. Quelle incerte vengono eliminate insieme alle altre.

## Chiedi alla tua Fleet

Dalla scheda Fleet, chiedi «chi conosce qualcuno in Acme?», oppure seleziona **Chiedi alla Fleet** su un’organizzazione nel [Graph](graph.md). La Machine di ogni membro del team risponde secondo le proprie regole di condivisione e, se previsto, prima chiede conferma alla persona.

Per tutto il resto, usa **Chiedi qualsiasi cosa** nel pannello della tua Fleet di lavoro. Ogni membro del team riceve una bozza di risposta basata sui propri account di lavoro; non viene inviata finché non la manda. La bozza considera solo ciò che ha scritto o discusso in riunione. Le email ricevute e basta, come una newsletter o un messaggio in copia, vengono segnalate come trovate, ma non generano bozze.

## Risposte automatiche in una Fleet di lavoro

In una Fleet di lavoro Standard, la tua Machine risponde automaticamente a tre tipi di domande dei colleghi: **chi conosce qualcuno**, **contesto delle riunioni** («chi è questa persona invitata?») e **chi gestisce le email condivise**. Usa solo le informazioni che il [Graph del team](team-graph.md) condivide già con il team, mai conversazioni private, personali o sensibili. Ogni risposta compare nella scheda Fleet, sotto **Movimenti**.

Per interrompere una risposta, impostala su **Mai** in **Condivisione**. Una regola impostata su **Chiedimi prima** funziona come **Sempre**. Se la condivisione del Graph del team è disattivata, per chi conosce qualcuno e per il contesto delle riunioni la Machine ti chiede prima.

Nelle Fleet di lavoro con approvazione, nelle Fleet di amici e nelle Fleet di famiglia, la Machine chiede comunque prima. Le presentazioni, i passaggi di lavoro e le domande gratuite seguono le proprie regole.

## Apprendimenti del team

La tua Machine annota come lavora il team, usando le conversazioni con i clienti già condivise nel Graph del team, al massimo una volta al giorno. Per esempio: «Le richieste di rimborso vengono gestite dalla casella dell’assistenza usando il modello per i rimborsi». Gli apprendimenti compaiono nel pannello della tua Fleet di lavoro, sotto **Apprendimenti del team**, e sono visibili a tutti i membri della Fleet. Ognuno viene registrato in **Movimenti**. La Machine non chiede conferma.

- Considera solo le conversazioni a cui ha partecipato qualcuno del team, mai quelle private, personali o sensibili.
- Considera solo le informazioni valide per più clienti: un processo, uno strumento, uno stile di scrittura o chi si occupa di cosa. Mai informazioni su un singolo cliente, feedback sul tuo prodotto, nomi, indirizzi, numeri o citazioni.
- Gli apprendimenti incerti vengono scartati.

Quando prepara un’attività di lavoro per questa azienda, la tua Machine usa gli apprendimenti pertinenti. I tuoi fatti, le tue regole e le tue skill hanno la priorità; le attività personali non li usano mai. Se un’attività usa un apprendimento, lo indica, per esempio: «Usato un apprendimento del team: i rimborsi vengono gestiti dalla casella dell’assistenza». Seleziona **Rimuovi** per eliminarlo dall’intera Fleet.

Chiunque faccia parte della Fleet può **Rimuovi** un apprendimento: viene eliminato per tutti e non viene creato di nuovo. Per impedirlo, disattiva **Proponi di condividere apprendimenti** in Impostazioni, Sicurezza. Le Fleet di lavoro con approvazione non ricevono apprendimenti.

## Brief del team

Seleziona **Giornaliero** o **Settimanale** per **Brief del team** nella scheda Fleet, sotto **Condivisione**. La tua Machine chiede alle Machine dei colleghi di fornire conteggi e date. Ciò che richiede la tua attenzione compare in Attività, sotto Lavoro: un cliente in attesa di un collega, un’azienda inattiva da almeno due settimane, due persone del team che scrivono agli stessi contatti oppure una riunione condivisa.

- Un’attività indica chi è in attesa, da quando, cosa ha chiesto e qual è la posta in gioco, per esempio un progetto aperto. Se non c’è nulla di specifico da dire, resta una voce nel brief e non diventa un’attività.
- L’azienda e i colleghi rimandano alle rispettive pagine. **Dettagli** mostra cosa hanno scritto (selezionalo per leggerlo), qual è la posta in gioco, chi del team è in contatto e le conversazioni più recenti, solo quelle condivise dal [Graph del team](team-graph.md).
- Se ciò che hanno scritto si trova solo nella posta di un collega, l’attività indica a chi chiedere.
- **Chiedi al team** invia una domanda precompilata. Le risposte compaiono nell’attività.
- **Non serve** chiude l’attività e il brief ne tiene conto. Ricompare solo se ci sono novità.
- Quando qualcuno risponde o si occupa della richiesta, l’attività si chiude da sola. Se riguarda un’azienda per cui hai già un’attività, si aggiunge a quella esistente.

## Richieste di brief

Ogni mattina, la Machine di un collega che ha attivato il brief del team chiede alla tua Machine conteggi e date. In una Fleet di lavoro, la tua Machine risponde automaticamente usando solo le informazioni già condivise nel [Graph del team](team-graph.md), e non risponde se la condivisione del Graph del team è disattivata. Ogni risposta compare nella scheda Fleet, sotto **Movimenti**, mai come attività o notifica.

Per interrompere la condivisione, disattiva **Condividi i miei fatti del brief con il team** nella scheda Fleet, sotto **Condivisione**. Nel brief del collega, risulterà che non hai risposto.

In una Fleet con approvazione, le richieste ti aspettano nella scheda Fleet, sotto **Richieste di brief**. Puoi selezionare **Condividi una volta**, **Condividi sempre**, **Rifiuta** o **Mai**. Non viene condiviso nulla finché non scegli; le richieste senza risposta scadono.

## Graph del team

In una Fleet di lavoro, il lavoro con i clienti viene condiviso con il team dopo che l’hai controllato. Vedi [Graph del team](team-graph.md).

## Connessioni condivise

Un proprietario o un amministratore può collegare Stripe o Intercom una volta e condividerlo con il team da **Connessioni condivise** nella scheda Fleet. I colleghi possono consultarlo, ma non modificarlo, e possono vedere chi l’ha condiviso. Solo gli amministratori possono modificarlo o interromperne la condivisione. Vedi [Stripe](stripe.md) e [Intercom](intercom.md).

## A quali domande risponde la tua Machine

Imposta le regole per ogni Fleet nel pannello Condivisione. Vedi [Regole di condivisione](sharing-rules.md). In **Impostazioni** trovi una scorciatoia: **Regole Fleet**.

## Accesso con l’account aziendale

Permetti ai colleghi di entrare con il loro account aziendale. In una Fleet di lavoro ospitata, un proprietario o un amministratore che ha effettuato l’accesso con Google Workspace o Microsoft 365 può attivare **Accesso con l’account aziendale** nella pagina Account.

Chi accede con il dominio aziendale vede **Chiedi di entrare**; un proprietario o un amministratore deve **Approva** ogni richiesta. Gli account Gmail e Outlook.com personali non sono validi.

Se rimuovi una persona dalla Fleet, verrà disconnessa ovunque.

Per entrare in una Fleet, crearne una o abbinare una Machine sul tuo computer, vedi [Piani e fatturazione](plans-and-billing.md) e [Amici e Network](friends.md).

## Per proprietari e amministratori

**Gestisci** nella scheda Fleet elenca ogni Fleet che gestisci, con i membri, i relativi ruoli e gli inviti. Su una Machine ospitata, puoi invitare persone, modificare i ruoli, rimuovere membri e rispondere alle richieste di accesso direttamente da qui. Se una modifica incide sul prezzo, il tuo account si apre per permetterti di confermarla. Su una Machine self-hosted, puoi vedere chi ne fa parte e trovare un link alle impostazioni della Fleet nel tuo account, dove gestire membri e inviti.

**Impostazioni della Fleet**, sotto il nome di ogni Fleet nel relativo pannello e in Gestisci, apre le impostazioni della Fleet nel tuo account. Qui puoi gestire le connessioni condivise, la sicurezza, l’accesso con l’account aziendale, le Machine che rispondono e queste due voci:

- **Rimossi di recente**: ogni persona rimossa o che ha lasciato la Fleet. «Rimosso, confermato» significa che la sua Machine ha eliminato i dati di lavoro e che la persona è stata disconnessa ovunque. Fino ad allora, compare **In attesa** con il motivo.
- **Movimenti**: chi ha fatto cosa e quando, per esempio inviti, ingressi, rimozioni, ruoli, Machine ospitate, fatturazione, connessioni condivise e approvazioni. Include anche ogni volta che il nostro team di assistenza legge il report della Machine di un membro o i suoi log. Non include mai il contenuto dei messaggi. **Scarica CSV** esporta i dati. Conservati per 12 mesi.

Per il proprietario, l’impostazione **Chiedimi prima di avviare la Machine di un membro** funziona così: se è attiva, la Machine di un nuovo membro aspetta la tua conferma, anche in una Fleet gratuita. Se è disattivata, in una Fleet gratuita la Machine si avvia subito e ricevi una notifica. Una Machine a pagamento aspetta sempre che tu confermi l’importo.

Dopo **Interrompi condivisione**, una connessione condivisa mostra «Rimosso, confermato» quando tutte le Machine ne hanno perso l’accesso.
