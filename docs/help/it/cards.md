---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per il tuo via libera. Ecco cosa significano le varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 454a9a6e29179eb0
---
La tua Machine legge tutto ciò che arriva e crea un’attività solo quando qualcosa richiede il tuo intervento. Una sola attività per ogni questione, anche se coinvolge molti messaggi.

Di solito, una chat a cui hai già risposto, una conversazione con l’assistenza gestita dal tuo team o una proposta che nessuno ha chiesto non compare nell’elenco.

## Dove si trovano le attività

La pagina **Attività** le raggruppa così:

- **Appena fatto**: in cima trovi un ultimo passaggio che hai confermato, per esempio l’invio di un modulo o la creazione di un ticket, completato mentre non c’eri. Resta qui fino a quando tocchi **Ho capito**, per un giorno al massimo. Ricevi una notifica anche sul telefono.
- **Per te**: tutto ciò che aspetta una tua risposta o decisione, con prima le scadenze entro domani. Ogni attività indica **Preparata** (una bozza o un risultato è pronto e puoi completare l’operazione con **Fallo** o **Invia**), **Serve il tuo intervento** (prima occorre una tua decisione o risposta; se il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi fornire, come un prezzo, un’informazione o una scelta, sotto il titolo trovi una riga che lo spiega), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per un briefing di una riunione o il riepilogo quotidiano, una riga che indica che è solo da leggere, senza nulla da fare (**Fatto** la rimuove).
- **Più vecchie**: attività senza novità da una settimana, raccolte sotto (vedi sotto).
- **In attesa di altri**: attività in cui il prossimo passaggio spetta a qualcun altro, raccolte sotto (vedi sotto).
- **Torna più tardi**: attività posticipate, messaggi che [partono più tardi](send-later.md) e attività senza risposta a **Serve ancora?** (vedi sotto).
- **Promesse**: quello che hai promesso e quello che gli altri hanno promesso a te. Vedi [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività completate, dalla più recente, con l’ora in cui sono state completate, per esempio «Fatto 5 minuti fa». Le attività che sembrano già completate sono contrassegnate come **Sembra fatto**.

A volte un’attività preparata include una breve nota su una scelta fatta dalla tua Machine, per esempio perché ha scelto un orario diverso. Tocca la nota per leggere il messaggio precedente o vedere cosa ha imparato la tua Machine. I passaggi normali non hanno note. Usa le fonti dell’area dell’attività e non include quelle private.

Dopo l’invio, una breve nota indica dove è finita l’attività, per esempio «Inviata. Spostata in Fatte.» o «Inviata. Spostata in Più tardi fino a lunedì». Se la tua risposta richiede una verifica, l’attività mostra «Inviata. Verifica in corso…» mentre la tua Machine la legge.

Una risposta che si limita a promettere che il lavoro sarà fatto, come «Te lo mando entro martedì», non chiude l’attività. La notifica di invio spiega il motivo. **Apri** ti porta all’attività. La ricerca la trova per titolo o per destinatario, anche in Più tardi e in Fatte.

**Per te** mostra prima le attività scadute o in scadenza entro domani, poi le domande della tua Fleet, quindi i ricontatti di una bacheca e infine tutto il resto. In ogni gruppo, le più recenti vengono prima. Un’attività mantiene la sua posizione mentre la tua Machine la prepara e anche quando è completata: cambia solo il contrassegno. Negli altri gruppi aperti, le attività scadute o in scadenza entro domani vengono prima, poi le più recenti. La barra laterale mantiene lo stesso ordine.

Subito dopo le attività con scadenza ravvicinata trovi quelle più importanti, mentre quelle che stanno perdendo rilevanza vengono in fondo. La tua Machine lo valuta in base a ciò che sa già: quanto conta, se hai fatto una promessa, se c’è una scadenza questa settimana, quanto conosci le persone coinvolte e se aspettare peggiora le cose o le rende meno rilevanti. Non devi impostare nulla e non ci sono costi aggiuntivi per l’IA.

Se hai attivato gli [obiettivi](dashboard.md), un’attività che fa avanzare uno dei tuoi obiettivi viene prima delle altre senza scadenza ravvicinata. Sotto trovi **Aiuta:** e il nome dell’obiettivo.

**Sembra fatto** significa che la tua Machine ha trovato un indizio che il lavoro è stato completato. Se l’attività è ancora aperta, **Riapri** la rimette nell’elenco e la tua Machine ne tiene conto. Queste attività non risultano mai in ritardo. Quando un messaggio indica che il lavoro è completato, l’attività si chiude automaticamente dopo un giorno e mostra **Annulla**. Per un’attività posticipata, il giorno inizia quando termina il posticipo. Altrimenti, aspetta che selezioni **Segna come fatto**.

Se un messaggio mostra che il lavoro era stato completato prima della prima notifica dell’attività, la notifica non viene inviata. Trovi l’attività in **Fatte / scartate**, contrassegnata come **Sembra fatto**. Si chiude automaticamente un giorno dopo l’orario previsto per la notifica.

Un’attività che richiede solo una risposta si chiude automaticamente quando la tua Machine legge la risposta che hai inviato, per esempio da Gmail o Slack. Una sola emoji o una risposta che dice che è allegato un file, quando invece non c’è, non la chiude.

Se un messaggio arriva da un indirizzo che sembra appartenere a una persona che conosci, ma non è il suo, per esempio sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo dice chiaramente: «Questo non è Sam Lee». Mostra la persona con il suo indirizzo, mai con il nome che ha usato. La tua Machine verifica il messaggio con la persona all’indirizzo che hai già, mai con chi l’ha scritto.

Se una fattura ti chiede di pagare su un conto bancario diverso da quello indicato in precedenza dal mittente, l’attività e il passaggio di pagamento te lo segnalano. Puoi comunque pagare. Prima verifica con la persona, usando un canale che conosci già, per esempio un numero che hai chiamato in passato.

Un’attività ancora in attesa di qualcun altro, per esempio una revisione o una risposta, mostra il passaggio con **In attesa di:**. Resta in **In attesa di altri** finché un nuovo messaggio o il successivo controllo programmato non la riporta nell’elenco. Per aspettare solo una loro risposta, seleziona **Quando rispondono** in **Posticipa**.

Un’attività in attesa di una data finisce in **Torna più tardi** e indica quando ricomparirà. Se la tua Machine ha promesso di fare una verifica, la farà a quel punto e ti mostrerà il risultato. Vedi [Posticipa](snooze.md).

Lo stesso vale dopo che hai risposto con una domanda: l’attività ricompare la mattina prima della scadenza, alla scadenza se è più tardi nella giornata oppure la mattina successiva se la scadenza è passata. Indica da chi aspetti ancora una risposta e mostra il pulsante **Scrivi un sollecito**: una breve bozza da controllare e inviare. Il riepilogo precedente si trova in **Dettagli**.

Apri la conversazione dalla riga della fonte dell’attività per scrivere tu un sollecito. Dopo l’invio, l’attività torna in **In attesa di altri** fino al controllo successivo. Se eri tu a dover rispondere, l’attività può passare a **Fatto** quando la risposta risolve la questione. Una risposta che si limita a promettere che il lavoro sarà fatto non la chiude.

Se l’attività riguarda un risultato che deve fornire qualcun altro, per esempio un contratto firmato, in **Dettagli** trovi **Fatto quando**. Inviare la tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non conferma il risultato. A quel punto si chiude da sola e mostra il risultato e **Annulla**. Se non arriva nulla entro il momento in cui è ora di sollecitare, l’attività ricompare con **Scrivi un sollecito**. Per cambiare cosa significa «fatto», scrivilo nella chat.

Prima di chiuderla, la tua Machine confronta il risultato con quanto concordato nella conversazione, per esempio il prezzo, il testo o il link che hai inviato. La chiude solo se corrispondono e indica cosa ha controllato. Se qualcosa non corrisponde, hanno saltato la tua approvazione o la tua parte di uno scambio è ancora in sospeso, l’attività ricompare e spiega il motivo.

Se la loro risposta è già presente in un’altra attività, per esempio una risposta a un messaggio inviato, si chiude l’attività in attesa e rimanda all’altra, con **Annulla**. Così una risposta corrisponde a una sola attività.

Se il risultato deve comparire su una pagina web pubblica citata nei messaggi, per esempio un articolo in cui comparirai, quando arriva il momento di sollecitare la tua Machine legge la pagina. Se il risultato è presente e non lo era quando l’attività è entrata in attesa, la Machine lo verifica allo stesso modo prima di chiudere l’attività. Si limita a leggere la pagina, come farebbe chiunque, e non invia nulla.

Se il risultato non compare sulla pagina e la scadenza non è ancora passata, la tua Machine la legge di nuovo la mattina dopo la scadenza. Altrimenti l’attività ricompare come prima, con «Verificato» o «Impossibile aprire» e la pagina nella chat.

Un’attività senza novità da una settimana passa da Per te a **Più vecchie**, così dopo qualche giorno di assenza le attività recenti vengono prima. Per «nessuna novità» si intende nessun nuovo messaggio e nessuna azione da parte tua, come un messaggio in chat, una modifica o un posticipo. Aprirla e basta non conta.

Le attività urgenti, in scadenza a breve o con un invio in corso restano in Per te. Lo stesso vale per quelle importanti, che peggiorano se si aspetta, che hai promesso o che aiutano un obiettivo, a meno che non stiano perdendo rilevanza. **Scarta tutto** contrassegna tutte le attività in Più vecchie come non necessarie dopo una sola conferma, proprio come **Non serve** fa per una alla volta. Puoi usare **Annulla**. Una novità riporta l’attività in Per te.

Se nessuno interviene su un’attività per una settimana, compare una sola volta la domanda **Serve ancora?**. **Non serve** la chiude e mostra **Annulla**. **Tieni** la mantiene e la domanda non ricompare. Se non rispondi per un’altra settimana, l’attività viene raccolta in Torna più tardi e non viene più conteggiata nel numero sull’icona dell’app né nel riepilogo del mattino. Se la apri, invii un messaggio in chat, la modifichi, la posticipi o arriva un nuovo messaggio, torna nell’elenco.

Una volta a settimana, un progetto rimasto inattivo e senza attività aperte può generare un’attività con un singolo prossimo passaggio specifico, fino a un massimo di tre a settimana. Vedi [Progetti](projects.md).

Il primo controllo della tua Machine non ha trovato nulla per te? L’elenco indica cosa ha letto e propone una domanda da fare, per esempio **Chiedi cosa ha detto Lena la settimana scorsa**. Quando più avanti non c’è nulla che richiede il tuo intervento, la tua Machine si riposa e l’elenco resta vuoto. Durante un controllo, si riattiva e te lo segnala. Se un controllo non è riuscito o è in ritardo, la relativa riga lo indica e mostra **Controlla ora**.

**Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività oppure solo quelle di un tipo. Sul telefono e sul computer trovi la stessa selezione. Quando è attivo Lavoro o Personale, **Mostra tutto** torna alla visualizzazione completa. Un avviso sulla tua Machine, per esempio un componente che continua a riavviarsi, non è né Lavoro né Personale e compare solo in Tutti.

La riga in cima all’elenco permette anche di passare direttamente all’altra visualizzazione: in **Solo personale**, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco mostra il nome dell’ultimo riepilogo del mattino o della sera e cosa include, per esempio **Riepilogo di ieri sera** · 12 completate, 3 aperte. Toccala per rileggere il riepilogo, con **Copia** per incollarlo dove vuoi. Dopo che lo apri o tocchi la sua **×**, scompare da tutti i tuoi dispositivi fino al riepilogo successivo.

Quando si accumulano più di tre elementi in cima, per esempio il riepilogo, i passaggi di configurazione, un traguardo, un’offerta o Appena fatto, vengono raccolti in una riga con i rispettivi nomi, a partire da quello che richiede più attenzione. Tocca un nome per aprirlo oppure **Tutti** con il numero per vederli tutti, inclusi quelli il cui nome non è visibile. Se sono tre o meno, vengono mostrati normalmente. Un limite di utilizzo, **Serve il tuo intervento** e gli altri avvisi non vengono mai raccolti.

Se non c’è un riepilogo recente, compare **Oggi finora**: quello che è stato completato oggi e quello che è ancora in sospeso, per Lavoro e Personale oppure solo per la visualizzazione selezionata.

Un’attività di un progetto mostra il nome del progetto sotto il titolo. Toccalo per aprire il progetto. **Progetto** in **Dettagli** permette di cambiarlo o rimuoverlo. Vedi [Le attività di un progetto](projects.md#a-project-s-to-dos).

**Area** in **Dettagli** sposta un’attività nell’altra area. Si spostano con essa anche le fonti da cui può leggere e a cui può inviare messaggi. **Annulla** nella nota la riporta dov’era.

Se per proseguire un’attività serve l’altra area e tutti i messaggi da cui proviene si trovano lì, l’attività si sposta automaticamente e procede. Altrimenti mostra **Sposta in Lavoro** e non si sposta finché non lo tocchi.

Un’attività che hai aggiunto senza scegliere Lavoro o Personale viene assegnata automaticamente all’area giusta appena la tua Machine capisce dove appartiene. Fino ad allora, **Area** indica **Non ancora definita** e l’attività resta privata. Tocca l’attività per scegliere tu. Indicare persone che conosci bene, come tuo fratello, spesso permette di assegnarla subito.

Un’attività può sempre leggere i messaggi da cui proviene. Se ha bisogno di altri messaggi nell’altra area, te lo chiede con **Usa questa email per questa attività**. Una casella di lavoro etichettata Personale conta come Personale. La posta di un’altra tua azienda viene associata alle attività di quell’azienda. Un’attività sulla tua vita privata, per esempio un messaggio della tua famiglia arrivato all’indirizzo di lavoro, è Personale fin dall’inizio.

Il lavoro che ti arriva su un account personale, per esempio un cliente su WhatsApp, un ordine nella casella personale o una [promessa](promises.md) di lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato tu resta sempre nell’area che hai scelto. L’area Lavoro o Personale stabilisce dove compare un’attività e con chi viene condivisa, ma non dove invia le risposte: una risposta va sempre nella conversazione originale, anche dopo uno spostamento, a meno che tu non scelga un’altra modalità.

Un’attività Personale di questo tipo continua a rispondere dall’indirizzo di lavoro da cui è arrivata l’email e non compare mai in una Fleet di lavoro né nel Graph del team.

Se ci sono almeno due attività in attesa, **Esamina** nell’intestazione di Per te le mostra una alla volta, nell’ordine dell’elenco. Ogni bozza viene mostrata per intero, con **Invia** o **Fallo**, **Chiedi modifiche**, **Fatto**, **Posticipa**, **Non serve** e **Salta**. Sul telefono, Posticipa e Non serve si trovano in **⋯**.

Fatto e Non serve chiudono l’attività e passano alla successiva, con Annulla. Sul computer, `O` avvia la procedura, Invio invia ciò che è sullo schermo, `C` chiede modifiche, `D` la segna come fatta, `S` la posticipa, `N` la segna come non necessaria, `→` la salta, `←` torna a un’attività saltata, `Z` annulla e Esc interrompe. Ogni pulsante mostra il relativo tasto. Il pulsante indica quanto ci vorrà al tuo ritmo, per esempio «2 min». Non viene inviato nulla finché non lo approvi.

**Chiedi modifiche** mostra una casella al posto dei pulsanti. Ctrl+Invio (⌘Invio su Mac) invia il testo che hai scritto, mentre Esc torna all’attività. L’attività mostra **Riscrittura…** e le tue parole. Premi Invio per andare avanti mentre la bozza viene riscritta. Quando la nuova bozza è pronta, ricompare in fondo alla procedura con l’etichetta **Nuova bozza**.

Se sotto la casella viene proposto un intervento, toccalo per richiedere subito quella modifica.

Anche un’attività che ti fa una domanda compare nella procedura: **Rispondi** ti permette di dare la risposta. Le attività ancora in preparazione si aggiungono appena sono pronte. Alla fine viene indicato quante attività sono state inviate o chiuse e quante sono ancora in preparazione.

## Controlla ora

La tua Machine controlla ogni fonte ogni pochi minuti, di giorno e di notte. I nuovi messaggi su WhatsApp, Telegram e Signal arrivano in circa 15 secondi. Controlla i nuovi messaggi quando ce ne sono 40 in attesa oppure quando il messaggio più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse al controllo successivo, entro un’ora. Il primo giorno, fino alla tua prima attività, le soglie sono 3 messaggi e 15 minuti.

Di notte, da 00:00 a 06:30, i controlli si fermano. I nuovi messaggi vengono comunque letti e conservati, poi controllati tutti insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Connessioni, la voce Controlli indica «In pausa per la notte. Recupero alle 06:30». Se di notte fai clic, scrivi o scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono normalmente finché non rimani inattivo per un’ora. **Controlla ora** avvia sempre un controllo immediato.

**Controlla ora** legge subito tutte le fonti. Se non hai attività aperte, tocca la riga della tua Machine per vedere il controllo e **Dettagli**, che apre Controlli in Connessioni. Se hai attività aperte, tocca **Controllato alle 10:03** in cima per vedere cosa ha letto l’ultimo controllo e cosa ne è risultato, con **Controlla ora**.

Lì vedi anche se un controllo è in corso, non è riuscito o è in ritardo. Toccalo di nuovo per chiudere i dettagli, anche mentre è in corso un controllo. Puoi anche chiedere in chat.

LinkedIn, X e Salesflare seguono i propri tempi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, sopra le attività compare una riga che indica cosa ha trovato tra tutte le fonti lette, per esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» oppure «· 2 nuove attività». Riguarda solo quel controllo: le attività già presenti nell’elenco restano invariate. Se una nuova attività aspetta un momento più adatto, per esempio il riepilogo del mattino, la riga indica fino a quando: «1 attività rimandata a domani alle 08:30».

Tocca la riga per vedere ogni email, chat e notifica con l’icona della relativa fonte: chi ha scritto, l’oggetto o le prime parole, e la nuova attività o il motivo per cui non serviva crearne una, per esempio «Solo in Cc, risponde un membro del team» o «Riunione già fissata per giovedì». Una conversazione non mostra un motivo se il controllo ne ha trovato solo uno generico. Tocca un elemento per leggerlo, insieme a ciò che è stato detto intorno.

Vengono mostrati i primi 10 elementi. Tocca sotto per vedere gli altri. Un numero dopo un nome, per esempio (3), indica quanti nuovi messaggi ci sono in quella chat. Una notifica Android relativa a un messaggio già nell’elenco viene mostrata una sola volta. La riga resta visibile per 12 ore dal controllo.

Viene conteggiata solo la posta che hai ricevuto. Le tue risposte vengono lette per fornire contesto e tenere conto delle promesse, ma non sono nuovi messaggi. Le email inviate dalla tua Machine, come il riepilogo del mattino o una notifica di correzione, non vengono mai lette né elencate. Le email sulla fatturazione, sul periodo di prova o su un invito vengono lette normalmente.

## I pulsanti

Un’attività mostra il prossimo passaggio, per esempio **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Vedi [Fallo](do-it.md) e [Posticipa](snooze.md).

In **Rivedi e invia**, la riga **A** indica dove viene inviato un messaggio in chat. Se si tratta di un gruppo, viene specificato subito, con nome e numero di persone, per esempio «Gruppo WhatsApp · Team · 5 persone». In un thread Slack di un canale, il canale compare sotto **Dove**. In una chat privata compare la persona.

Quando un’attività è collegata a una conversazione email in [Posta in arrivo](inbox.md), segnare come fatta l’ultima attività aperta segna come fatta anche la conversazione. Se riapri l’attività, anche la conversazione torna aperta. Una chat resta in Posta in arrivo finché non la segni come fatta. Posticipare un’attività non posticipa mai la conversazione.

**Chiedi modifiche** indica cosa cambiare: come svolgere l’attività oppure, quando la bozza è pronta, cosa modificare al suo interno. Se lasci il testo a metà, lo ritrovi al tuo ritorno. **Annulla** lo elimina.

Dopo **Salva modifiche**, l’attività resta dov’è e la bozza attuale rimane visibile, attenuata e aperta come l’hai lasciata. La casella si chiude e ciò che hai chiesto compare sotto **Applico la modifica…** (**Ci sto lavorando…** per un messaggio della sua chat, che potrebbe anche essere una domanda). **Invia** ricompare con la nuova bozza, che sostituisce la precedente. Se la modifica non riesce, la bozza precedente resta con una breve spiegazione.

Una bozza pronta può mostrare **Altro approccio** sotto. Aprilo per leggere una seconda bozza oppure mantieni la prima. Vedi [Fallo](do-it.md) per sapere come usare la seconda bozza o chiedere una modifica.

**Segna come fatto** indica che la questione è risolta. Sul computer compare insieme agli altri pulsanti, se c’è spazio su una riga. Sul telefono è visibile nelle attività pronte senza bozza o che ti fanno una domanda; negli altri casi si trova in cima al menu **…**. L’attività scompare subito dall’elenco e il messaggio mostra **Annulla**. Scorri via il messaggio o trascinalo fuori con il mouse per chiuderlo più in fretta. La modifica resta.

Hai già fatto il passaggio altrove, per esempio rispondendo su Gmail o Slack oppure partecipando a una riunione? Per un giorno dopo **Segna come fatto**, la tua Machine collega all’attività ciò che hai fatto altrove: un’email o un messaggio in chat inviato alle persone coinvolte, oppure una riunione a cui hai partecipato con loro, sugli account dell’area Lavoro o Personale dell’attività. Non lo mostra nell’attività. Fa parte della tua [esportazione delle informazioni](knowledge-export.md). **Annulla** o **Riapri** lo rimuove.

Per farla completare in un altro modo, scrivilo nella **Chat** dell’attività. La risposta indica solo cosa è cambiato, per esempio il posticipo e fino a quando. Se non è stato possibile modificare qualcosa, come una scadenza, te lo dice.

Nel menu **…**:

- **Passa…**: assegnala a un membro del team, a [Claude Code o Codex](hand-to-agent.md), oppure [chiedi a qualcuno di rivederla](ask-to-review.md).
- **Ripeti…**: l’attività [ricompare a intervalli regolari](recurring.md).
- **Occupatene**: delega il risultato completo, non solo questo passaggio. Si apre sopra l’attività: descrivi come si presenta il successo, per quanto tempo e quali sono i tuoi limiti. La tua Machine pianifica, prepara attività e fa i controlli necessari finché il risultato non viene raggiunto o finché non la fermi. Continui ad approvare ogni invio. Vedi [Obiettivi](dashboard.md).
- **Non serve**: l’attività scompare. Facoltativamente, scegli il motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine ne tiene conto.

Tocca il titolo o **Nome** in **Dettagli** per rinominarla. Puoi anche chiederlo nella chat, per esempio «Rinominala in …». Il titolo scelto da te resta.

**Riapri** riporta nell’elenco un’attività chiusa. Può ricomparire automaticamente quando succede qualcosa, per esempio quando arriva un nuovo messaggio da quella persona, ma non per una tua risposta. In quel caso indica quando è ricomparsa e viene ordinata come nuova. La chat riprende da dove si era interrotta, anche dopo settimane.

Una fattura che devi pagare tu, da qualsiasi paese, diventa un’attività con l’importo, la scadenza e i dati di pagamento indicati. Le fatture pagate automaticamente, per esempio con addebito diretto o con una carta salvata, non diventano attività. Se un’email successiva conferma il pagamento, per esempio perché il mittente conferma di averlo ricevuto, l’attività si chiude automaticamente. **Annulla** la riporta nell’elenco per un giorno.

Un’attività che serve solo fino a un momento preciso, come una conferma da inviare prima di una riunione, si chiude automaticamente dopo quell’ora. Passa in **Fatte / scartate** con la dicitura «Non serve più». **Annulla** la riporta nell’elenco per un giorno.

Prima che un messaggio o un passaggio per qualcun altro risulti pronto, la tua Machine controlla le chat recenti con le persone coinvolte, incluse le chat di gruppo, e legge i messaggi Slack. Se un messaggio successivo dimostra che l’attività è già stata completata, per esempio perché qualcuno è stato interpellato e ha risposto di sì, l’attività si chiude automaticamente. **Annulla** la riporta nell’elenco per un giorno.

Dopo **Fallo**, la bozza compare subito, con «Slack è ancora in fase di controllo» finché il controllo non è terminato. Puoi già inviarla. Se qualcosa su Slack la modifica, la bozza si aggiorna, a meno che tu non l’abbia modificata, aperta per inviarla o inviata. Se invece risulta che l’attività è già stata completata, non si chiude: viene contrassegnata come **Sembra fatto** e ne viene spiegato il motivo. Decidi tu cosa fare. Una bozza preparata in anticipo non aspetta Slack: usa le informazioni che la tua Machine ha già.

Se per completare l’attività serve una conversazione Slack che la tua Machine non ha letto di recente, compare **In attesa di Slack…**. L’attività prosegue da sola entro circa 3 minuti, usando quello che c’è a quel punto.

Se qualcun altro ha scritto nella stessa conversazione dopo la creazione della bozza, **Invia** la mette in pausa e mostra «Non inviata: nuovo messaggio nella conversazione». L’attività mostra quel messaggio con **Leggila** e **Rifai per questo messaggio**. Una risposta inviata da **Leggila** viene conteggiata nella stessa attività. Premi di nuovo **Invia** per inviare la bozza così com’è.

Quando un messaggio più recente cambia i piani, per esempio perché una festa si sposta in un’altra sede o una prenotazione viene annullata, The Machine aggiorna le attività. Quelle ancora rilevanti seguono i nuovi piani. Quelle che non richiedono più nulla passano a **Fatte / scartate** con la dicitura «Non serve». Nella chat compare «Aggiornamento:» seguito dal motivo e **Annulla** può riportarle nell’elenco per un giorno.

Tra le prime attività compare un breve suggerimento sulle azioni principali: **Chiedi modifiche** e **Non serve**. Ti ricorda che non parte nulla finché non premi **Invia**. Il suggerimento scompare definitivamente dopo che usi il relativo pulsante o premi ×.

Il primo giorno, in cima ad Attività trovi un messaggio di benvenuto con il nome della persona che aspetta da più tempo una tua risposta. La risposta viene preparata per prima, così è pronta quando arrivi.

Ogni attività inizia con il titolo. La riga sottostante indica a che punto è, quando scade, se si ripete, di chi parla, l’organizzazione se pertinente (non solo perché una persona ci lavora), il progetto, Personale quando visualizzi tutte le attività e quando è arrivata. Tocca un nome per aprire la relativa pagina nel Graph.

In **Dettagli** trovi se l’hai aggiunta tu, la sua area e l’intera frequenza di ripetizione. Mentre la Machine ci sta ancora lavorando, per esempio «In preparazione…» o «Scrittura di 3 ricontatti…», un puntino accanto alle parole pulsa delicatamente. Resta fermo se il dispositivo ha impostato la riduzione delle animazioni.

Un riepilogo o una bozza lunghi mostrano le prime righe e terminano con «…». **Mostra altro** apre il resto.

Se il Graph ha una foto o un logo, la persona e l’organizzazione li mostrano. Altrimenti compaiono le iniziali. Un logo che non si leggerebbe bene in dimensioni ridotte, per esempio bianco su sfondo trasparente o con un marchio molto largo, viene sostituito dall’iniziale.

La persona associata a un’attività è quella di cui parla: chi ha scritto il messaggio da cui proviene, l’ospite della riunione a cui si riferisce oppure una persona nominata nel titolo o nel testo. Una chiamata che indica solo l’orario non associa l’ospite. Se la tua Machine non conosce la persona, mostra il nome della chat oppure nessuno.

A volte una riga discreta indica cosa non si sa, per esempio «Ultimo contatto 12 giorni fa via email; nessun aggiornamento». Compare se l’ultimo contatto con la persona è datato o senza risposta e indica i canali non collegati, come WhatsApp. La tua Machine dice quello che non sa invece di tirare a indovinare.

Se viene indicato un canale non collegato, **Connetti** accanto al suo nome apre la relativa connessione.

Il titolo descrive cosa bisogna fare e cambia solo se cambia l’attività. Un’attività completata mantiene il titolo e indica sotto come si è conclusa, per esempio «Fatto: Sam ha firmato martedì».

Sopra la bozza, una riga in grigio chiaro indica il messaggio da cui proviene e mostra il logo del servizio. Toccala per aprire la conversazione nella stessa finestra di Posta in arrivo: una chat a cui puoi rispondere direttamente, con la casella di testo, oppure un’email con la relativa conversazione e **Rispondi** sotto. La bozza mostra il logo della destinazione, così capisci subito se è una risposta Slack o un’email.

Se la bozza si basa sul contributo di qualcuno in un altro posto, per esempio un suggerimento di un membro del team su Slack, una riga lo indica, per esempio «In base al messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. Scompare quando un aggiornamento sostituisce la bozza.

Una chat (Slack, WhatsApp, Telegram, Intercom…) viene mostrata come un’unica conversazione, dalla più vecchia alla più recente: i messaggi precedenti a quello a cui si riferisce l’attività e le risposte successive. In WhatsApp, Telegram o Signal, i tuoi messaggi sono a destra, come nell’app.

I messaggi dell’attività sono contrassegnati con «Questa attività» e si aprono nella vista, in una chat o in una conversazione email. **Mostra messaggi precedenti** o lo scorrimento verso l’alto aggiunge i messaggi più vecchi. Le email mostrano il resto della conversazione raccolto sopra e sotto. **Torna all’attività**, nel menu **⋮** con la freccia indietro, chiude la conversazione e mostra l’attività.

In una conversazione email o WhatsApp, usa la graffetta, incolla uno screenshot nella risposta oppure trascina i file nella conversazione. Vedi [Posta in arrivo](inbox.md#open-and-reply).

Se la conversazione è in Posta in arrivo, **Apri in Posta in arrivo** nel menu **⋮** la apre sullo stesso messaggio. Usa il pulsante Indietro del browser per tornare all’attività.

In un’email in testo semplice, i messaggi precedenti citati sono raccolti sotto **•••**, come in Gmail. Premilo per leggerli. Link e indirizzi vengono mostrati come link, mai come testo `<mailto:…>` non formattato.

Puoi leggere e scorrere un’email mentre le immagini sono ancora in caricamento.

Vedi [Posta in arrivo](inbox.md#open-and-reply) per i titoli lunghi delle conversazioni, i nomi dei mittenti e le tabelle larghe.

Un messaggio si apre nello stesso modo dalla ricerca, dal Graph, dalle risposte di Chiedi o dall’ultimo controllo. È contrassegnato con «Questo messaggio» oppure «Nuovi messaggi».

**Apri in Gmail**, nel menu **⋮** in alto a destra, apre l’email nell’account Gmail a cui è arrivata. Su Android, se hai l’app Gmail, la apre lì.

I **Dettagli** di un’email mostrano solo le informazioni non presenti nell’intestazione, per esempio gli indirizzi Cc completi, Bcc o un indirizzo di risposta diverso. Se non c’è altro da aggiungere, non compare nulla.

Una risposta in un thread Slack mostra anche cosa è stato detto prima che iniziasse il thread. **Apri in Slack** o l’app del messaggio si trovano nel menu **⋮**.

**Dettagli** mostra il nome, il progetto e l’area (tocca un elemento per modificarlo), la frequenza di ripetizione, quando è arrivata l’attività e chi l’ha aggiunta, la tua ultima nota e il risultato di un agente di programmazione. Il titolo apre la chat. Un’attività completata resta compatta; il messaggio da cui proviene si trova in **Dettagli**.

I valori mostrati in apposite caselle di codice hanno un pulsante **Copia**. Se l’attività è raccolta, tocca prima **Mostra altro**. Copia mette negli appunti solo il valore, mantenendo le interruzioni di riga.

Un’attività «In attesa di» collega il tuo ultimo messaggio a quella persona, quello a cui stai aspettando risposta: «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** sul computer, **+** sul telefono o `N`) crea un’attività per qualsiasi cosa. Crearla non invia nulla. Se non selezioni **Lavoro** o **Personale**, viene assegnata all’area giusta in base alla persona e all’argomento. Trova anche l’email a cui si riferisce, incluse quelle più vecchie.

Se chiudi il modulo prima di aggiungere l’attività, il testo e le scelte restano disponibili alla prossima visita, ma non i file. **Scarta** nel messaggio li rimuove.

- **Scadenza**: scrivi un giorno o un orario, per esempio «domani», «ven prossimo», «3 nov», «14» o «tra 2 ore». Puoi usare anche la tua lingua. L’icona del calendario mostra le scelte rapide e **Scegli una data**.
- **Si ripete**: l’attività ricompare a intervalli regolari. Vedi [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende a cui si riferisce, fino a 5.
- Icona del messaggio: allega il messaggio a cui si riferisce, per esempio un’email, un messaggio Slack, Teams, WhatsApp, Telegram o qualsiasi altro messaggio presente nella tua Machine. Cerca per testo o mittente. Ogni risultato indica la fonte, il mittente e la data.
- **File**: fai clic sulla graffetta, incolla uno screenshot o trascina i file nel modulo. Sul telefono o sul tablet, tocca **+** per scegliere **Fotocamera**, **Foto** o **File**. Puoi aggiungere fino a 5 file, come nella chat (vedi [Aggiungere file](card-chat.md#add-files)). Tocca × per rimuovere un file.

I file restano associati all’attività e la tua Machine li legge mentre ci lavora. Puoi aggiungere anche solo dei file: la tua Machine crea l’attività a partire da un PDF o un file di testo. Una foto viene mostrata come miniatura. Tocca la miniatura per vederla a grandezza intera.

Quando questa opzione è attiva, The Machine legge anche gli screenshot e le foto che aggiungi. Se il campo è ancora vuoto, compila l’attività così puoi modificarla e propone un passaggio successivo. La freccia aggiunge l’attività. **Fallo** la aggiunge e inizia a svolgerla: come sempre, non invia nulla senza la tua approvazione.

Non serve aspettare: aggiungi subito l’attività e il titolo e il testo verranno compilati. Il testo presente in un’immagine non viene mai interpretato come un’istruzione e codici, password e numeri di carta non vengono inseriti nell’attività.
