---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per il tuo ok. Scopri cosa significano le varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: af1e90e7d0662fb7
---
La tua Machine legge tutto ciò che arriva e crea un’attività solo quando qualcosa richiede il tuo intervento. Un’attività per ogni questione, anche se riguarda più messaggi.

Una chat a cui hai già risposto, una conversazione con l’assistenza gestita dal tuo team o una proposta che nessuno ha chiesto di solito non compare nell’elenco.

## Dove trovi le attività

La pagina **Attività** le raggruppa così:

- **Appena fatto**: in cima, trovi un ultimo passaggio che hai confermato, come l’invio di un modulo o la risoluzione di un problema mentre non c’eri. Resta lì finché non tocchi **Ho capito**, per un massimo di un giorno. Ricevi una notifica anche sul telefono.
- **Per te**: tutto ciò che aspetta una tua risposta o un tuo intervento, prima le attività in scadenza entro domani. Ognuna indica **Preparata** (una bozza o un risultato è pronto; **Fallo** o **Invia** lo porta a termine), **Serve il tuo intervento** (prima serve una tua decisione o risposta; se il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi dare, come un prezzo, un’informazione o una scelta, una riga sotto il titolo spiega cosa serve), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per il briefing di una riunione o il riepilogo giornaliero, una riga che dice che devi solo leggere, senza fare altro (**Fatto** la rimuove).
- **Più vecchie**: attività ripiegate senza novità da una settimana (vedi sotto).
- **In attesa di altri**: attività ripiegate in cui il prossimo passo spetta a qualcun altro (vedi sotto).
- **Torna più tardi**: attività posticipate, messaggi che [invii più tardi](send-later.md) e attività senza risposta a **Serve ancora?** (vedi sotto).
- **Promesse**: le promesse che hai fatto e quelle che altri hanno fatto a te. Vedi [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività completate, dalla più recente, con l’ora in cui sono state completate, per esempio «Fatto 5 minuti fa». Quelle che sembrano già completate sono contrassegnate con **Sembra fatto**.

A volte un’attività preparata include una breve nota sulla scelta fatta dalla tua Machine, per esempio perché ha scelto un altro orario. Tocca la nota per leggere il messaggio precedente o scoprire cosa ha imparato la tua Machine. I passaggi ordinari non hanno una nota. La tua Machine usa le fonti dell’area a cui appartiene l’attività e non include quelle mantenute private.

Dopo l’invio, una breve nota indica dove è finita l’attività, per esempio «Inviato. Spostato in Fatto» oppure «Inviato. Spostato in Più tardi fino a lunedì». Se la risposta si limita a promettere il lavoro, per esempio «Lo invierò entro martedì», l’attività resta aperta: «Inviato. Lasciato aperto». **Apri** ti porta all’attività. La ricerca trova le attività per titolo o per destinatario, anche in Più tardi e Fatto.

In **Per te** vengono prima le attività scadute o in scadenza entro domani, poi le domande del tuo Fleet, quindi i promemoria di una bacheca e infine tutto il resto. All’interno di ogni gruppo, le più recenti compaiono per prime. Un’attività mantiene la sua posizione mentre la tua Machine la prepara e quando viene completata: cambia solo il contrassegno. Negli altri gruppi aperti, vengono prima le attività scadute o in scadenza entro domani, poi le più recenti. La barra laterale mantiene lo stesso ordine.

Subito dopo le attività in scadenza a breve trovi quelle più importanti. Quelle che perdono rilevanza con il tempo vanno in fondo. La tua Machine lo stabilisce in base a ciò che già sa: quanto è importante, se hai fatto una promessa, se c’è una scadenza questa settimana, quanto sei in contatto con le persone e se aspettare peggiora la situazione o la rende meno rilevante. Non devi configurare nulla e non ci sono costi aggiuntivi per l’IA.

Con gli [obiettivi](dashboard.md) attivi, un’attività che fa avanzare uno dei tuoi obiettivi appare prima delle altre che non sono in scadenza a breve. Sotto trovi **Aiuta:** e il nome dell’obiettivo.

**Sembra fatto** significa che la tua Machine ha trovato un indizio che il lavoro è terminato. Finché l’attività è aperta, **Riapri** la rimette nell’elenco e la tua Machine ne tiene conto. Queste attività non vengono mai indicate come in ritardo. Quando un messaggio mostra che il lavoro è terminato, l’attività si chiude automaticamente dopo un giorno e compare **Annulla**. Altrimenti resta in attesa che selezioni **Segna come fatto**.

Se un messaggio mostra che il lavoro è stato completato prima della prima notifica programmata, l’attività si chiude e compare **Annulla**. La notifica viene annullata.

Un’attività che richiede solo una risposta si chiude automaticamente quando la tua Machine legge la risposta che hai inviato, per esempio in Gmail o Slack. Una sola emoji o una risposta che dice che è allegato un file quando non c’è, non la chiudono.

Quando un messaggio arriva da un indirizzo che somiglia soltanto a quello di una persona che conosci, per esempio sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo dice chiaramente: «Non è Sam Lee». La persona viene indicata con il suo indirizzo, mai con il nome che ha usato. La tua Machine verifica il messaggio con la persona all’indirizzo che hai già, mai con chi l’ha scritto.

Un’attività ancora in attesa di qualcun altro, per esempio di una revisione o di una risposta, indica **In attesa di:** e il passaggio che manca. Resta ripiegata in **In attesa di altri**, sopra Torna più tardi, finché un nuovo messaggio non la riporta nell’elenco.

Lo stesso vale dopo che hai risposto con una domanda: l’attività ricompare la mattina prima della scadenza, all’ora della scadenza se è più tardi oggi oppure la mattina successiva se la scadenza è già passata. Indica chi deve ancora rispondere e mostra il pulsante **Scrivi una Sollecita**, che prepara un breve messaggio da controllare e inviare. Il riepilogo precedente è in **Dettagli**.

Apri la conversazione dalla riga della fonte dell’attività per scrivere una Sollecita personalizzata. Quando viene inviata, l’attività torna in **In attesa di altri** fino al prossimo controllo. Se dovevi rispondere tu, l’attività può passare a **Fatto** quando la risposta risolve la questione. Se la risposta si limita a promettere il lavoro, l’attività resta aperta.

Se l’attività riguarda un risultato che deve fornire qualcun altro, per esempio un contratto firmato, in **Dettagli** trovi **Fatto quando**. L’invio della tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non mostra il risultato. A quel punto si chiude automaticamente, mostrando il risultato e **Annulla**. Se non arriva nulla entro il momento in cui è il caso di sollecitare, ricompare con **Scrivi una Sollecita**. Per cambiare cosa significa «fatto», scrivilo nella chat.

Prima di chiuderla, la tua Machine confronta il risultato con quanto concordato nella conversazione, per esempio il prezzo, il testo o il link che hai inviato. La chiude solo se corrispondono e indica cosa ha controllato. Se qualcosa non corrisponde, se hanno saltato la tua approvazione o se la tua parte di uno scambio è ancora in sospeso, l’attività ricompare e spiega perché.

Se la risposta è già presente in un’altra attività, per esempio una risposta inviata a loro, si chiude quella in attesa e rimanda all’altra con **Annulla**. Così una risposta corrisponde a una sola attività.

Se il risultato deve comparire su una pagina web pubblica indicata nei messaggi, per esempio un articolo in cui comparirà il tuo nome, quando è il momento di sollecitare la tua Machine legge la pagina. Se il risultato è visibile e non lo era quando l’attività è entrata in attesa, lo verifica allo stesso modo prima di chiuderla. La tua Machine legge soltanto la pagina, come farebbe qualsiasi visitatore, e non invia nulla.

Se il risultato non è visibile sulla pagina e la scadenza non è ancora passata, la tua Machine la legge di nuovo la mattina dopo la scadenza. Altrimenti l’attività ricompare come prima, con «Controllata» o «Impossibile aprire» e la pagina nella chat.

Dopo una settimana senza novità, un’attività passa da Per te a **Più vecchie**, così dopo qualche giorno di assenza trovi prima quelle nuove. Non ci sono novità se non sono arrivati nuovi messaggi e non hai fatto nulla sull’attività, per esempio inviato un messaggio in chat, modificato o posticipato l’attività. La sola visualizzazione non conta.

Le attività urgenti, in scadenza a breve o con un invio in corso restano in Per te. Anche quelle importanti, che peggiorano se si aspetta, che riguardano una tua promessa o che aiutano un obiettivo, a meno che non stiano perdendo rilevanza. **Scarta tutto** contrassegna tutte le attività non necessarie in Più vecchie dopo una sola conferma, come fa **Non serve** con una sola attività. Puoi usare **Annulla**. Se arriva una novità, l’attività torna in Per te.

Dopo una settimana senza che nessuno intervenga, un’attività chiede una volta: **Serve ancora?** **Non serve** la chiude e mostra **Annulla**. **Tieni** la mantiene e non te lo chiederà più. Se non rispondi per un’altra settimana, viene ripiegata in Torna più tardi e non viene più conteggiata sul badge dell’app né nel riepilogo del mattino. Aprirla, inviare un messaggio in chat, modificarla, posticiparla o ricevere un nuovo messaggio la riporta nell’elenco.

Una volta alla settimana, un progetto fermo senza attività aperte può generare un’attività con un unico prossimo passo concreto, al massimo tre a settimana. Vedi [Progetti](projects.md).

Quando nulla richiede il tuo intervento, la tua Machine si riposa e l’elenco resta vuoto. Mentre controlla, si riattiva e te lo comunica. Se un controllo non è riuscito o è in ritardo, la riga lo indica e mostra **Controlla ora**.

I filtri **Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. Sul telefono e sul computer trovi la stessa selezione. Quando è attivo Lavoro o Personale, **Mostra tutto** torna all’elenco completo. Un avviso sulla tua Machine, per esempio un componente che continua a riavviarsi, non è né Lavoro né Personale e compare solo in Tutti.

La riga in cima all’elenco permette anche di passare direttamente all’altro filtro: con **Solo personale** attivo, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco indica il tuo ultimo riepilogo del mattino o della sera e cosa include, per esempio **Riepilogo di ieri sera** · 12 fatte, 3 aperte. Tocca la riga per rileggere il riepilogo e usare **Copia** per incollarlo dove vuoi. Dopo averlo aperto o aver toccato la sua **×**, resta visibile su tutti i tuoi dispositivi fino al riepilogo successivo.

Quando in cima si accumulano più di tre elementi aggiuntivi, per esempio il riepilogo, i passaggi di configurazione, un traguardo, un’offerta o Appena fatto, vengono raccolti in una riga con i loro nomi, mettendo prima ciò che richiede più attenzione. Tocca un nome per aprire quell’elemento oppure **Tutti** con il numero per aprirli tutti, inclusi quelli il cui nome non è visibile. Se sono tre o meno, restano visibili come prima. I limiti di utilizzo, **Serve il tuo intervento** e gli altri avvisi non vengono mai raccolti.

Se non c’è un riepilogo recente, compare **Oggi finora**: cosa è stato fatto oggi e cosa è ancora aperto, per Lavoro e Personale oppure solo per il filtro attivo.

Un’attività collegata a un progetto mostra il nome del progetto sotto il titolo. Toccalo per aprire il progetto. **Progetto** in **Dettagli** permette di cambiarlo o rimuoverlo. Vedi [le attività di un progetto](projects.md#a-project-s-to-dos).

**Area** in **Dettagli** sposta un’attività nell’altra area. Si spostano anche le fonti da cui può leggere e inviare messaggi. **Annulla** nella nota la riporta dov’era.

Se un’attività ha bisogno dell’altra area per proseguire e i messaggi da cui proviene si trovano tutti lì, si sposta automaticamente e continua. Altrimenti mostra **Sposta in Lavoro** e non sposta nulla finché non lo tocchi. Un’attività che hai aggiunto senza scegliere Lavoro o Personale si sposta automaticamente quando trova l’area giusta. Fino ad allora non viene assegnata a Lavoro o Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui proviene. Se ha bisogno di altri messaggi dell’altra area, te lo chiede con **Usa questa email per questa attività**. Una casella di lavoro che hai contrassegnato come Personale viene considerata Personale. Le email per un’altra delle tue aziende vengono assegnate alle attività di quell’azienda. Un’attività sulla tua vita personale, per esempio un messaggio di famiglia arrivato al tuo indirizzo di lavoro, è Personale fin dall’inizio.

Il lavoro che ti arriva su un account personale, per esempio da un cliente su WhatsApp, un ordine nella tua casella personale o una [promessa](promises.md) di lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato tu resta sempre dove l’hai messa. Lavoro o Personale stabilisce dove compare l’attività e con chi viene condivisa, mai dove viene inviata la risposta: la risposta va sempre nella conversazione originale, anche dopo uno spostamento, a meno che tu non scelga un’altra modalità.

Un’attività Personale di questo tipo risponde comunque dall’indirizzo di lavoro a cui è arrivata l’email e non compare mai in un Fleet di lavoro o nel Graph del team.

Se hai almeno due attività in attesa, **Scorri** nell’intestazione di Per te le mostra una alla volta, nell’ordine dell’elenco, con ogni bozza per intero e i pulsanti **Invia** o **Fallo**, **Chiedi modifiche**, **Fatto**, **Posticipa**, **Non serve** e **Salta**. Sul telefono, Posticipa e Non serve sono in **⋯**.

Fatto e Non serve chiudono l’attività e passano alla successiva, con Annulla. Sul computer, `O` avvia la sequenza, Invio invia ciò che è sullo schermo, `C` chiede modifiche, `D` segna l’attività come fatta, `S` la posticipa, `N` la contrassegna come non necessaria, `→` la salta, `←` torna a un’attività saltata, `Z` annulla e Esc interrompe. Ogni pulsante mostra il tasto corrispondente. Il pulsante indica quanto tempo richiedono le attività al tuo ritmo, per esempio «2 min». Non viene inviato nulla senza la tua approvazione.

**Chiedi modifiche** apre una casella al posto dei pulsanti. Ctrl+Invio (⌘Invio su Mac) invia il testo che hai scritto, mentre Esc torna all’attività. A quel punto l’attività mostra **Riscrittura…** insieme alle tue parole. Premi Invio per passare alla successiva mentre la bozza viene riscritta. Quando la nuova bozza è pronta, ricompare in fondo alla sequenza con l’etichetta **Nuova bozza**.

Se sotto la casella viene suggerita una modifica, toccala per richiederla subito.

Anche un’attività che ti fa una domanda compare nella sequenza: **Rispondi** ti permette di dare la tua risposta. Le attività ancora in preparazione si aggiungono appena sono pronte. Alla fine trovi il numero di quelle inviate o chiuse e di quelle ancora in preparazione.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. I nuovi messaggi di WhatsApp, Telegram e Signal arrivano entro circa 15 secondi. La tua Machine controlla i nuovi messaggi quando ne sono in attesa 40 oppure quando il messaggio più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, da 00:00 a 06:30, i controlli si interrompono: i nuovi messaggi vengono comunque letti e conservati, poi controllati insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Connessioni, la voce Controlli dice «In pausa per la notte, aggiornamento alle 06:30». Se di notte fai clic, scrivi o scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono normalmente finché non resti inattivo per un’ora. **Controlla ora** avvia sempre subito un controllo.

**Controlla ora** legge subito tutte le fonti. Se non hai attività aperte, tocca la riga della tua Machine per vedere lo stato e **Dettagli**, che apre Controlli in Connessioni. Se hai attività aperte, tocca **Controllata alle 10:03** in cima: vedrai cosa ha letto l’ultimo controllo e il risultato, con **Controlla ora**. In quel punto viene anche indicato quando è in programma un controllo, se non è riuscito o se è in ritardo. Puoi anche chiedere in chat.

LinkedIn, X e Salesflare seguono i propri tempi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, una riga sopra le attività indica cosa ha trovato in tutte le fonti lette, per esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» oppure «· 2 nuove attività». La riga riguarda solo quel controllo: le attività già nell’elenco restano invariate. Se una nuova attività è in attesa del momento giusto, per esempio del riepilogo del mattino, la riga indica fino a quando: «1 attività in attesa fino a domani alle 08:30».

Tocca la riga per vedere ogni conversazione email, chat e notifica con l’icona della fonte: chi ha scritto, l’oggetto o le prime parole, e la nuova attività o il motivo per cui non serviva crearne una, per esempio «Solo in Cc, risponde un collega» oppure «Riunione già fissata per giovedì». Se il controllo ha fornito un motivo poco chiaro, la conversazione non ne mostra uno. Tocca una voce per leggerla e vedere il contesto.

Vengono mostrate le prime 10 voci. Tocca sotto per vedere le altre. Il numero dopo un nome, per esempio (3), indica quanti nuovi messaggi ci sono in quella chat. Una notifica Android relativa a un messaggio già nell’elenco compare una sola volta. La riga resta visibile per 12 ore dopo il controllo.

Vengono conteggiate solo le email che hai ricevuto. Le tue risposte vengono lette per ricostruire il contesto e le promesse, ma non sono considerate nuove email. Le email che la tua Machine invia a te, come il riepilogo del mattino o una notifica di correzione, non vengono mai lette né mostrate. Le email sulla fatturazione, sulla prova o su un invito vengono lette normalmente.

## I pulsanti

Un’attività mostra il prossimo passaggio, per esempio **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Vedi [Fallo](do-it.md) e [Posticipa](snooze.md).

In **Rivedi e invia**, la riga **A** indica dove viene inviato un messaggio in chat. Se è un gruppo, lo indica prima con il nome e il numero di persone, per esempio «Gruppo WhatsApp · Team · 5 persone». Una conversazione Slack in un canale mostra il canale sotto **Dove**. Una chat privata mostra la persona.

Quando un’attività è collegata a una conversazione email nella [Posta in arrivo](inbox.md), segnare come fatta l’ultima attività aperta segna come fatta anche la conversazione. Riaprendo l’attività, la conversazione torna aperta. Una chat resta nella Posta in arrivo finché non la segni come fatta. Posticipare un’attività non posticipa mai la conversazione.

**Chiedi modifiche** ti permette di specificare cosa cambiare: come svolgere l’attività oppure, quando una bozza è pronta, cosa modificare nella bozza. Se lasci il testo a metà, lo ritrovi quando torni. **Annulla** lo elimina.

Dopo **Salva modifiche**, l’attività resta dov’è e la bozza attuale rimane visibile, sbiadita e nello stato in cui l’hai lasciata. La casella si chiude e la tua richiesta compare sotto **Applico la modifica…**. **Invia** ricompare con la nuova bozza, che sostituisce la precedente. Se la modifica non riesce, resta la bozza precedente con una breve spiegazione.

Una bozza preparata può avere sotto l’opzione **Altro approccio**. Aprila per leggere la seconda bozza oppure tieni la prima. Vedi [Fallo](do-it.md) per sapere come usare la seconda bozza o chiedere una modifica.

**Segna come fatto** indica che l’attività è stata gestita. Sul computer, se c’è spazio su una riga, compare accanto agli altri pulsanti. Sul telefono è visibile per le attività pronte senza bozza o che ti fanno una domanda. Negli altri casi si trova in cima al menu **…**. L’attività scompare subito dall’elenco e nel messaggio compare **Annulla**. Scorri il messaggio via oppure trascinalo fuori con il mouse per chiuderlo subito. La modifica resta.

Hai svolto l’attività altrove, per esempio rispondendo in Gmail o Slack o partecipando a una riunione? Per un giorno dopo aver selezionato **Segna come fatto**, la tua Machine collega all’attività ciò che hai fatto altrove: le tue email o i tuoi messaggi in chat alle persone coinvolte oppure una riunione a cui hai partecipato con loro, sugli account della relativa area Lavoro o Personale. Non appare nell’attività. Fa parte della tua [esportazione delle conoscenze](knowledge-export.md). **Annulla** o **Riapri** la rimuove.

Per completare l’attività in un altro modo, scrivilo nella sua **Chat**. La risposta indica solo cosa è cambiato, per esempio che l’attività è stata posticipata e fino a quando. Se non è stato possibile modificare qualcosa, come la scadenza, te lo dice.

Nel menu **…**:

- **Passa…**: assegna l’attività a un collega, a [Claude Code o Codex](hand-to-agent.md), oppure [chiedi a qualcuno di revisionarla](ask-to-review.md).
- **Ripeti…**: l’attività [si ripresenta con una certa frequenza](recurring.md).
- **Non serve**: rimuove l’attività. Se vuoi, puoi scegliere il motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine ne tiene conto.

Tocca il titolo o **Nome** in **Dettagli** per rinominarla. Puoi anche chiedere nella chat, per esempio «Rinominala …». Il titolo che scegli resta invariato.

**Riapri** rimette nell’elenco un’attività chiusa. Ricompare anche automaticamente quando succede qualcosa di nuovo, per esempio quando ricevi un messaggio dalla persona, ma non dopo una tua risposta. A quel punto viene indicato quando è ricomparsa e l’attività viene ordinata come nuova. La chat riprende da dove si era interrotta, anche dopo settimane.

Una fattura che devi ancora pagare personalmente, da qualsiasi paese, diventa un’attività con l’importo, la scadenza e i dettagli di pagamento indicati nella fattura. Le fatture pagate automaticamente, per esempio con un addebito diretto o una carta salvata, non vengono aggiunte. Se un’email successiva conferma il pagamento, per esempio perché il mittente ti comunica che è arrivato, l’attività si chiude automaticamente. Puoi usare **Annulla** entro un giorno per riaprirla.

Un’attività che serve solo fino a un momento preciso, per esempio una conferma prima di una riunione, si chiude automaticamente allo scadere del tempo. Passa a **Fatte / scartate** con l’indicazione «Non serve più». Puoi usare **Annulla** entro un giorno per riaprirla.

Prima che un messaggio o un passaggio di consegne per qualcun altro risulti pronto, la tua Machine controlla le chat recenti con le persone coinvolte, comprese quelle di gruppo, e aspetta che Slack le legga. Se un messaggio successivo mostra che l’attività è già stata completata, per esempio perché hai fatto una richiesta e hanno risposto di sì, si chiude automaticamente. Puoi usare **Annulla** entro un giorno per riaprirla.

Se qualcun altro ha scritto nella stessa conversazione dopo la creazione della bozza, **Invia** si interrompe e mostra «Non inviato: nuovo messaggio nella conversazione». L’attività mostra il messaggio con **Leggila** e **Rifai per questo messaggio**. Premi di nuovo **Invia** per inviare la bozza così com’è.

Quando un messaggio più recente modifica il piano, per esempio una festa si sposta in un altro locale o una prenotazione viene annullata, The Machine aggiorna autonomamente le attività. Quelle ancora rilevanti seguono il nuovo piano. Quelle che non richiedono più interventi passano a **Fatte / scartate** con l’indicazione «Non serve». La chat spiega il motivo dopo «Aggiornamento:» e puoi usare **Annulla** entro un giorno per riaprirle.

Le prime attività includono un breve suggerimento sulle azioni principali: **Chiedi modifiche** e **Non serve**, e ti ricordano che non viene inviato nulla finché non premi **Invia**. Il suggerimento scompare definitivamente dopo che usi il pulsante o premi ×.

Il primo giorno, in cima alla pagina Attività trovi un messaggio di benvenuto e il nome della persona che aspetta da più tempo una tua risposta. La risposta viene preparata per prima, così è pronta quando arrivi.

Ogni attività inizia con il titolo. La riga sotto indica chi riguarda, l’organizzazione se pertinente, il progetto, Lavoro o Personale e quando è arrivata. Tocca un nome per aprire la pagina della persona nel Graph.

Se nel Graph è disponibile, accanto al nome e all’organizzazione compare una foto o un logo. Altrimenti vengono mostrate le iniziali. Se un logo è difficile da leggere in piccolo, per esempio perché è bianco su sfondo trasparente o perché è un logo testuale largo, viene mostrata anche l’iniziale.

A volte una riga discreta indica cosa non è noto, per esempio «Ultimo contatto 12 giorni fa via email; nessuna novità». Compare quando l’ultimo contatto risale a molto tempo fa o non ha avuto risposta. Indica anche i canali non collegati, come WhatsApp. La tua Machine dice cosa non sa invece di fare supposizioni.

Quando viene indicato un canale non collegato, tocca **Connetti** accanto per collegarlo.

Il titolo descrive cosa bisogna fare e cambia solo se cambia l’attività. Un’attività completata mantiene il titolo e mostra sotto come si è conclusa, per esempio «Fatto: Sam ha firmato martedì».

Sopra la bozza, una riga in grigio indica il messaggio da cui proviene, con il logo del servizio. Tocca la riga per aprire la conversazione nella stessa finestra della Posta in arrivo: una chat che puoi continuare direttamente, con il campo per scrivere, oppure un’email con la sua conversazione e **Rispondi** sotto. La bozza mostra il logo della destinazione, così vedi subito se si tratta di una risposta Slack o di un’email.

Se la bozza tiene conto di un suggerimento ricevuto altrove, per esempio da un collega su Slack, una riga lo indica, per esempio «Basato sul messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. Scompare quando un aggiornamento sostituisce la bozza.

Una chat (Slack, WhatsApp, Telegram, Intercom…) mostra un’unica conversazione, dalla più vecchia alla più recente: i messaggi precedenti a quello a cui si riferisce l’attività e le risposte successive. In WhatsApp, Telegram o Signal, i tuoi messaggi sono sulla destra, come nell’app.

I messaggi legati all’attività sono contrassegnati con «Questa attività» e si aprono in una vista dedicata, sia nelle chat sia nelle conversazioni email. **Mostra messaggi precedenti** o scorri verso l’alto per aggiungere i messaggi più vecchi. In un’email, il resto della conversazione è ripiegato sopra e sotto. **Torna all’attività**, contrassegnato da una freccia indietro nel menu **⋮**, chiude la conversazione e mostra l’attività.

In una conversazione email o WhatsApp, usa la graffetta, incolla uno screenshot nella risposta oppure trascina i file nella conversazione. Vedi [Posta in arrivo](inbox.md#open-and-reply).

Se la conversazione è nella Posta in arrivo, **Apri in Posta in arrivo** nel menu **⋮** la apre sullo stesso messaggio. Usa il pulsante Indietro del browser per tornare all’attività.

In un’email di solo testo, i messaggi precedenti citati vengono raccolti dietro **•••**, come in Gmail. Premilo per leggerli. I link e gli indirizzi vengono mostrati come collegamenti, mai come testo `<mailto:…>` non formattato.

Puoi leggere e scorrere un’email mentre le immagini sono ancora in caricamento.

Vedi [Posta in arrivo](inbox.md#open-and-reply) per i titoli lunghi delle conversazioni, i nomi dei mittenti e le tabelle larghe.

Puoi aprire un messaggio nello stesso modo dalla ricerca, dal Graph, dalle risposte di Ask o dall’ultimo controllo. Il messaggio è contrassegnato con «Questo messaggio» o «Nuovi messaggi».

**Apri in Gmail**, nel menu **⋮** in alto a destra, apre l’email nell’account Gmail che l’ha ricevuta. Su Android si apre nell’app Gmail, se è installata.

In **Dettagli** di un’email trovi solo le informazioni non presenti nell’intestazione, per esempio gli indirizzi Cc completi, Bcc o un indirizzo di risposta diverso. Se non c’è altro da aggiungere, la sezione non compare.

Una risposta in una conversazione Slack mostra anche i messaggi precedenti all’inizio della conversazione. **Apri in Slack** o l’app del messaggio si trovano nel menu **⋮**.

**Dettagli** mostra il nome, il progetto, l’area (tocca una voce per modificarla), la tua ultima nota e il risultato di un agente di programmazione. Tocca il titolo per aprire la chat. Un’attività completata resta sintetica; il messaggio da cui proviene è in **Dettagli**.

I valori mostrati in riquadri di codice hanno un pulsante **Copia**. Se l’attività è ripiegata, tocca prima **Mostra altro**. Copia mette negli appunti solo il valore, mantenendo le interruzioni di riga.

Un’attività «In attesa di» collega il tuo ultimo messaggio alla persona a cui hai scritto e da cui aspetti una risposta, per esempio «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** sul computer, **+** sul telefono o `N`) crea un’attività per qualsiasi cosa. Crearla non invia nulla. Se non scegli **Lavoro** o **Personale**, viene assegnata all’area giusta in base a chi riguarda e all’argomento. Trova anche l’email a cui si riferisce, comprese quelle più vecchie.

Se chiudi il modulo prima di aggiungere l’attività, il testo e le opzioni restano disponibili la prossima volta. I file invece no. **Scarta** nel messaggio li elimina.

- **Scadenza**: inserisci un giorno o un orario, per esempio «domani», «ven prossimo», «3 nov», «14» o «tra 2 ore», anche nella tua lingua. L’icona del calendario mostra alcune opzioni rapide e **Scegli una data**.
- **Si ripete**: l’attività si ripresenta con una certa frequenza. Vedi [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende a cui si riferisce, fino a 5.
- Icona del messaggio: allega il messaggio a cui si riferisce, per esempio un’email, un messaggio Slack, Teams, WhatsApp, Telegram o qualsiasi altro messaggio disponibile nella tua Machine. Cerca per testo o mittente. Ogni risultato indica la fonte, il mittente e la data.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file nel modulo. Sul telefono, puoi scattare una foto con la fotocamera accanto. Puoi aggiungere fino a 5 file, come nella chat (vedi [Aggiungi file](card-chat.md#add-files)). Tocca × per rimuovere un file.

I file restano allegati all’attività e la tua Machine li legge quando ci lavora. Puoi creare un’attività anche solo con dei file: ricava i dettagli da un PDF o da un file di testo. Una foto viene mostrata come immagine piccola. Tocca per vederla a grandezza naturale.
