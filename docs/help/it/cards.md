---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per il tuo via libera. Scopri il significato delle varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: f3b3ea8b4f8d0c03
---
La tua Machine legge tutto ciò che arriva e crea un’attività solo quando qualcosa richiede il tuo intervento. Un’attività per ogni questione, anche se coinvolge più messaggi.

## Dove trovi le attività

La pagina **Attività** le raggruppa:

- **Appena fatto**: in cima, trovi l’ultimo passaggio che hai confermato, per esempio l’invio di un modulo o la risoluzione di un problema mentre non c’eri. Resta qui finché non tocchi **Ho capito**, per un massimo di un giorno. Ricevi una notifica anche sul telefono.
- **Per te**: tutto ciò che è in attesa di te, prima le attività con scadenza entro domani. Ognuna mostra **Preparata** (una bozza o un risultato è pronto e **Fallo** o **Invia** lo esegue), **Serve il tuo intervento** (prima serve una tua decisione o una risposta; se il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi fornire, come un prezzo, un dato o una scelta, una riga sotto il titolo spiega di cosa si tratta), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per un promemoria di riunione o il riepilogo giornaliero, una riga che indica che devi solo leggerlo, senza fare altro (**Fatto** lo rimuove).
- **Più vecchie**: attività senza novità da una settimana, raccolte in una sezione chiusa (più sotto).
- **In attesa di altri**: attività in cui il prossimo passo spetta a qualcun altro, raccolte in una sezione chiusa (più sotto).
- **Torna più tardi**: attività posticipate, messaggi [da inviare più tardi](send-later.md) e attività senza risposta alla domanda **Serve ancora?** (più sotto).
- **Promesse**: quelle che hai fatto e quelle che altri hanno fatto a te. Vedi [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività completate, dalla più recente, con l’ora in cui si sono concluse, per esempio «Fatto 5 minuti fa». Quelle che sembrano già concluse sono contrassegnate come **Sembra fatto**.

Dopo l’invio, una breve nota indica dove è finita l’attività, per esempio «Inviato. Spostato in Fatte» oppure «Inviato. Spostato in Torna più tardi fino a lunedì». Se una risposta si limita a promettere di svolgere il lavoro, per esempio «Te lo mando entro martedì», l’attività resta aperta: «Inviato. Lasciato aperto». **Apri** ti porta all’attività. La ricerca trova un’attività dal titolo o dal destinatario, anche in Torna più tardi e Fatte.

In **Per te** vengono prima le attività scadute o con scadenza entro domani, poi le domande del tuo Fleet, i promemoria della bacheca e infine il resto. All’interno di ogni gruppo, le più recenti sono in cima. Un’attività mantiene la sua posizione mentre la tua Machine la prepara e quando è fatta: cambia solo il contrassegno. Negli altri gruppi aperti, vengono prima le attività scadute o con scadenza entro domani, poi le altre in ordine dalla più recente. La barra laterale mantiene lo stesso ordine.

**Sembra fatto** significa che la tua Machine ha trovato un indizio che il lavoro è concluso. Se l’attività è ancora aperta, **Riapri** la rimette nell’elenco e la tua Machine ne tiene conto. Queste attività non risultano mai in ritardo. Se un messaggio indica che il lavoro è stato completato, l’attività si chiude automaticamente dopo un giorno e puoi usare **Annulla**. Altrimenti resta in attesa che tu selezioni **Segna come fatto**.

Se un messaggio indica che il lavoro è stato completato prima della prima notifica programmata, l’attività si chiude e puoi usare **Annulla**. La notifica viene annullata.

Anche un’attività che hai già gestito per conto tuo, per esempio rispondendo in Gmail o Slack, si chiude automaticamente. Una risposta che dice che è allegato un file, quando in realtà non lo è, non la chiude.

Se un messaggio proviene da un indirizzo che somiglia soltanto a quello di una persona che conosci, per esempio sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo indica chiaramente: «Questo non è Sam Lee». La persona è identificata con il suo indirizzo, mai con il nome che ha usato. La tua Machine verifica il messaggio con la persona che usa l’indirizzo che hai già, mai con chi ha scritto.

Un’attività ancora in attesa di qualcun altro, per esempio una revisione o una risposta, mostra il passaggio in sospeso con **In attesa di:**. Resta nella sezione chiusa **In attesa di altri**, sopra Torna più tardi, finché un nuovo messaggio non la riporta tra le attività. Lo stesso vale dopo che hai fatto una domanda: l’attività torna la mattina prima della scadenza, alla scadenza se è più tardi in giornata oppure la mattina successiva se la scadenza è passata. Indica anche chi deve ancora rispondere.

Quando un’attività riguarda un risultato che deve consegnare qualcun altro, per esempio un contratto firmato, **Dettagli** lo mostra accanto a **Fatto quando**. Inviare la tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non conferma il risultato, poi si chiude automaticamente e mostra il risultato e **Annulla**. Se non arriva nulla entro il momento in cui è ora di sollecitare, l’attività torna con **Scrivi un breve sollecito** nella chat. Per cambiare cosa conta come completamento, spiega la modifica in chat.

Prima di chiuderla, la tua Machine confronta il risultato con quanto concordato nella conversazione, per esempio il prezzo, il testo o il link che hai inviato. L’attività si chiude solo se corrispondono e indica cosa ha controllato. Se qualcosa non coincide, se hanno saltato il tuo via libera o se la tua parte di uno scambio è ancora aperta, l’attività torna e spiega il motivo.

Se la loro risposta è già presente in un’altra attività, per esempio una risposta a un messaggio che hai inviato, si chiude l’attività in attesa e viene indicata l’altra attività. Puoi usare **Annulla**. Così una risposta corrisponde a una sola attività.

Se il risultato deve comparire su una pagina web pubblica citata nei messaggi, per esempio un articolo che deve includere il tuo nome, la tua Machine controlla la pagina quando è ora di sollecitare. Se il risultato è presente e non lo era quando l’attività è entrata in attesa, viene verificato allo stesso modo prima della chiusura. La tua Machine legge solo la pagina, come farebbe chiunque la visiti, e non invia mai nulla.

Se il risultato non compare sulla pagina e la scadenza non è ancora arrivata, la tua Machine la controlla di nuovo la mattina successiva alla scadenza. Altrimenti l’attività torna come prima, con la dicitura «Controllato» o «Impossibile aprire» e la pagina nella chat.

Un’attività senza novità da una settimana passa da Per te a **Più vecchie**, così al tuo ritorno, anche dopo qualche giorno, trovi prima quelle recenti. Per «nessuna novità» si intende nessun nuovo messaggio e nessuna azione da parte tua, come un messaggio in chat, una modifica o un posticipo. Aprirla non conta.

Le attività urgenti, quelle in scadenza a breve e quelle con un invio in corso restano in Per te. **Scarta tutto** contrassegna come non necessarie tutte le attività in Più vecchie, dopo una sola conferma. Per farlo una alla volta, usa **Non serve**. Puoi usare **Annulla**. Una novità su un’attività la riporta in Per te.

Un’attività che non hai toccato per una settimana ti chiede una volta: **Serve ancora?** **Non serve** la chiude e puoi usare **Annulla**. **Tieni** la mantiene e la domanda non viene più ripetuta. Se per un’altra settimana non rispondi, passa alla sezione chiusa Torna più tardi e non viene più conteggiata sul badge dell’app né nel riepilogo del mattino. Aprirla, scrivere in chat, modificarla, posticiparla o ricevere un nuovo messaggio la riporta nell’elenco.

Una volta alla settimana, un progetto rimasto inattivo e senza attività aperte può ricevere un’attività con un prossimo passo specifico. Può succedere al massimo tre volte a settimana. Vedi [Progetti](projects.md).

Quando niente richiede il tuo intervento, la tua Machine si riposa e l’elenco resta vuoto. Durante un controllo, si riattiva e te lo segnala. Se un controllo non è riuscito o è in ritardo, la riga lo indica e mostra **Controlla ora**.

I filtri **Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. La scelta è la stessa sul telefono e sul computer. Con Lavoro o Personale selezionato, **Mostra tutto** torna alla vista completa. Un avviso sulla tua Machine, per esempio un componente che continua a riavviarsi, non è né Lavoro né Personale e compare solo in Tutti.

La riga in cima all’elenco permette anche di passare direttamente all’altra vista: con **Solo personale**, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco mostra il titolo dell’ultimo riepilogo del mattino o della sera e il numero di elementi conteggiati, per esempio **Riepilogo di ieri sera** · 12 fatte, 3 aperte. Toccalo per rileggere il riepilogo, con **Copia** per incollarlo dove vuoi. Quando lo apri o tocchi la **×**, resta visibile su tutti i tuoi dispositivi fino al riepilogo successivo.

Se non c’è un riepilogo recente, viene mostrato **Oggi finora**: cosa è stato fatto oggi e cosa è ancora aperto, per Lavoro e Personale oppure solo per il filtro selezionato.

Un’attività collegata a un progetto mostra il nome del progetto sotto il titolo. Toccalo per aprire il progetto. In **Dettagli**, **Progetto** permette di cambiarlo o rimuoverlo. Vedi [Attività di un progetto](projects.md#a-project-s-to-dos).

In **Dettagli**, **Area** sposta un’attività nell’altra area. Anche le fonti che può leggere e usare per inviare messaggi cambiano con l’attività. **Annulla** nella notifica la riporta dov’era.

Se un’attività ha bisogno dell’altra area per proseguire e i messaggi da cui deriva si trovano tutti lì, si sposta da sola e continua. Altrimenti mostra **Sposta in Lavoro** e non sposta nulla finché non la tocchi. Un’attività che hai aggiunto senza scegliere Lavoro o Personale si sposta da sola quando trova l’area giusta. Fino ad allora non appartiene né a Lavoro né a Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui deriva. Se per proseguire ha bisogno di altri messaggi dell’altra area, te lo chiede con **Usa questa email per questa attività**. Un indirizzo di lavoro che hai contrassegnato come Personale viene considerato personale. Le email indirizzate a un’altra tua azienda finiscono nelle attività di quell’azienda; un’attività sulla tua vita privata, per esempio un messaggio della famiglia al tuo indirizzo di lavoro, è Personale fin dall’inizio.

Il lavoro che ti arriva su un account personale, per esempio un cliente su WhatsApp, un ordine nella posta personale o una [promessa](promises.md) di lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato a un’area resta sempre dove l’hai messa. Lavoro o Personale stabilisce dove compare l’attività e con chi è condivisa, mai dove viene inviata la risposta: la risposta va sempre nella conversazione originale, anche dopo uno spostamento, a meno che tu non scelga un altro canale.

Un’attività Personale di questo tipo risponde comunque dall’indirizzo di lavoro a cui è arrivata l’email e non compare mai in un Fleet di lavoro o nel Graph del team.

Se hai almeno due attività in attesa, **Scorri** nell’intestazione di Per te le mostra una alla volta, nell’ordine dell’elenco. Ogni bozza viene mostrata per intero, con **Invia** o **Fallo**, **Chiedi modifiche**, **Fatto**, **Posticipa** e **Salta**.

Fatto contrassegna l’attività come completata e passa alla successiva. Puoi usare Annulla. Su un computer, Invio invia ciò che è sullo schermo, `C` chiede modifiche, `D` la contrassegna come fatta, `S` la posticipa, `→` la salta ed Esc interrompe. L’intestazione indica quanto tempo ci vorrà al tuo ritmo, per esempio «circa 2 min».

**Chiedi modifiche** apre un campo al posto dei pulsanti. Ctrl+Invio (⌘Invio su Mac) invia il testo; Esc torna all’attività. L’attività mostra **Riscrittura…** con le tue parole. Invio passa alla successiva mentre la bozza viene riscritta. Quando la nuova bozza è pronta, l’attività torna in fondo al gruppo, contrassegnata con **Nuova bozza**.

Anche le attività che ti fanno una domanda fanno parte del gruppo: **Rispondi** ti permette di dare la tua risposta. Le attività ancora in preparazione vengono aggiunte quando sono pronte. Alla fine, il gruppo mostra quante attività sono state inviate o chiuse e quante sono ancora in preparazione.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. I nuovi messaggi su WhatsApp, Telegram e Signal arrivano in circa 15 secondi. La tua Machine controlla i messaggi quando ce ne sono 40 in attesa oppure quando il messaggio meno recente di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, dalle 00:00 alle 06:30, i controlli si fermano: i nuovi messaggi vengono comunque letti e conservati, poi controllati insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Connessioni, la sezione Controlli mostra «In pausa per la notte, recupero alle 06:30». Se di notte fai clic, scrivi o scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono normalmente fino a un’ora dopo che ti sei allontanato. **Controlla ora** avvia sempre un controllo immediato.

**Controlla ora** legge subito tutte le fonti. Se non hai attività aperte, tocca la riga della tua Machine per vedere lo stato e **Dettagli**, che apre Controlli in Connessioni. Se hai attività aperte, su un computer l’opzione è in cima. Una breve riga viene mostrata solo durante un controllo oppure quando uno non è riuscito o è in ritardo. Puoi anche chiedere in chat.

LinkedIn, X e Salesflare seguono i propri tempi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, una riga sopra le attività indica cosa ha trovato tra tutte le fonti lette, per esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» oppure «· 2 nuove attività». Riguarda solo quel controllo: le attività già presenti nell’elenco restano invariate. Se una nuova attività viene rimandata a un momento più opportuno, per esempio al riepilogo del mattino, la riga indica fino a quando: «1 attività rimandata a domani alle 08:30».

Tocca la riga per vedere ogni conversazione email, chat e notifica, con l’icona della rispettiva fonte: chi ha scritto, l’oggetto o le prime parole e la nuova attività oppure il motivo per cui non serviva farne una, per esempio «Solo in Cc, risponde un collega» o «Riunione già fissata per giovedì». Se il controllo ha dato solo un motivo vago, la conversazione non mostra alcuna spiegazione. Tocca un elemento per leggerlo e vedere cosa è stato detto nel contesto.

Vengono mostrate le prime 10 conversazioni. Tocca sotto per vedere le altre. Il numero dopo un nome, per esempio (3), indica quanti nuovi messaggi ci sono in quella chat. Una notifica Android per un messaggio già nell’elenco viene mostrata una sola volta. La riga resta visibile per 12 ore dopo il controllo.

Vengono conteggiate solo le email ricevute. Le tue risposte vengono lette per il contesto e per le promesse, ma non sono nuove email. Le email che la tua Machine invia a te, come il riepilogo del mattino o un avviso di correzione, non vengono mai lette né elencate. Le email sulla fatturazione, sul periodo di prova o su un invito vengono lette normalmente.

## I pulsanti

Un’attività mostra il prossimo passo, per esempio **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Vedi [Fallo](do-it.md) e [Posticipare un’attività](snooze.md).

Quando un’attività è collegata a una conversazione in [Posta in arrivo](inbox.md), posticiparla posticipa anche la conversazione. Contrassegnare come fatta l’ultima attività aperta contrassegna come fatta anche la conversazione. Riaprendo l’attività o annullandone il posticipo, la conversazione torna nell’elenco.

**Chiedi modifiche** ti permette di indicare cosa cambiare: come svolgere l’attività oppure, quando la bozza è pronta, cosa modificare al suo interno. Se lasci il testo a metà, lo ritrovi al tuo ritorno. **Annulla** lo elimina.

**Segna come fatto** indica che l’attività è stata gestita. Su un computer compare insieme agli altri pulsanti quando c’è spazio su una sola riga. Sul telefono è visibile per le attività pronte senza bozza o che ti fanno una domanda; negli altri casi si trova in cima al menu **…**. L’attività scompare subito dall’elenco e compare **Annulla** nella notifica. Scorri per chiudere il messaggio oppure trascinalo fuori con il mouse per chiuderlo prima. La modifica resta.

Hai gestito l’attività altrove, per esempio rispondendo in Gmail o Slack o partecipando a una riunione? Per un giorno dopo **Segna come fatto**, la tua Machine collega all’attività ciò che hai fatto altrove: le email o i messaggi in chat che hai inviato alle persone interessate oppure una riunione a cui hai partecipato con loro, sugli account dell’area Lavoro o Personale. Non viene mostrato nell’attività. Fa parte dell’[esportazione dei dati](knowledge-export.md). **Annulla** o **Riapri** lo rimuove.

Per completare l’attività in un altro modo, spiega come nella sua **Chat**. La risposta indica solo cosa è cambiato, per esempio il posticipo e fino a quando. Se non può modificare qualcosa, per esempio una scadenza, te lo dice.

Nel menu **…**:

- **Passa…**: assegna l’attività a un collega, a [Claude Code o Codex](hand-to-agent.md), oppure [chiedi a qualcuno di rivederla](ask-to-review.md).
- **Ripeti…**: l’attività [torna con una certa frequenza](recurring.md).
- **Non serve**: l’attività scompare. Puoi anche indicare il motivo: **Non pertinente**, **Fatti sbagliati** oppure **Già gestito**. La tua Machine ne tiene conto.

Tocca il titolo o **Nome** in **Dettagli** per rinominare l’attività. Puoi anche chiedere nella chat, per esempio «Rinominala…». Il titolo che scegli resta.

**Riapri** riporta nell’elenco un’attività chiusa. Può tornare anche automaticamente quando succede qualcosa di nuovo, per esempio se ricevi un nuovo messaggio dalla persona interessata, ma non per una tua risposta. L’attività indica quando è tornata e viene ordinata come nuova. La chat riprende da dove era rimasta, anche dopo settimane.

Una fattura che devi pagare di persona, da qualsiasi paese, diventa un’attività con l’importo, la scadenza e i dati di pagamento indicati nella fattura. Le fatture pagate automaticamente, per esempio con un addebito diretto o una carta registrata, non diventano attività. Quando un’email successiva conferma il pagamento, per esempio dal mittente che conferma di averlo ricevuto, l’attività si chiude automaticamente. Puoi usare **Annulla** per un giorno.

Un’attività che serve solo fino a un certo momento, per esempio una conferma prima di una riunione, si chiude automaticamente dopo quel momento. Passa a **Fatte / scartate** con la dicitura «Non serve più». Puoi usare **Annulla** per un giorno.

Prima che un messaggio o un passaggio a qualcuno risulti pronto, la tua Machine controlla le chat recenti che hai avuto con le persone coinvolte, comprese quelle di gruppo, e aspetta che Slack le legga. Se un messaggio successivo conferma che l’attività è già stata completata, per esempio perché l’hai chiesto e ti hanno risposto di sì, l’attività si chiude automaticamente. Puoi usare **Annulla** per un giorno.

Se qualcun altro ha scritto nella stessa conversazione dopo la creazione della bozza, **Invia** la mette in pausa: «Non inviato: nuovo messaggio nella conversazione». L’attività mostra il messaggio con **Leggila** e **Rifai per questo messaggio**. Premi di nuovo **Invia** per inviare la bozza così com’è.

Se un messaggio più recente cambia i piani, per esempio se una festa si sposta in un altro locale o una prenotazione viene annullata, The Machine aggiorna le attività. Quelle ancora necessarie seguono i nuovi piani. Quelle che non richiedono più alcuna azione passano a **Fatte / scartate** con la dicitura «Non serve»; nella chat compare «Aggiornamento:» seguito dal motivo. Puoi usare **Annulla** per un giorno.

Tra le prime attività compare un breve suggerimento sulle azioni principali: **Chiedi modifiche** e **Non serve**. Ricorda anche che non viene inviato nulla finché non premi **Invia**. Il suggerimento scompare definitivamente quando usi il pulsante corrispondente o premi ×.

Il primo giorno, in cima ad Attività, compare un messaggio di benvenuto che indica chi aspetta da più tempo una tua risposta. La risposta viene preparata per prima, così è pronta quando arrivi.

Ogni attività inizia con il titolo. La riga sotto indica a chi si riferisce, l’organizzazione se è pertinente (non solo perché qualcuno ci lavora), il progetto, Lavoro o Personale e quando è arrivata. Tocca un nome per aprire la relativa pagina nel Graph.

Se nel Graph sono disponibili, il nome e l’organizzazione mostrano una foto o un logo, altrimenti le iniziali. Se un logo è difficile da leggere in piccolo, per esempio perché è bianco su sfondo trasparente o è un marchio con una scritta larga, viene mostrata anche l’iniziale.

A volte una riga discreta indica cosa non si sa, per esempio «Ultimo contatto 12 giorni fa via email; nessun aggiornamento». Compare quando l’ultimo scambio è vecchio o senza risposta e indica i canali non collegati, per esempio WhatsApp. La tua Machine dice cosa non sa invece di tirare a indovinare.

Se viene indicato un canale non collegato, accanto compare Connetti, che apre la relativa connessione.

Il titolo indica cosa c’è da fare e cambia solo quando cambia l’attività. Un’attività completata mantiene il titolo e mostra sotto come si è conclusa, per esempio «Fatto: Sam l’ha firmato martedì».

Sopra la bozza, una riga discreta indica il messaggio da cui deriva, con il logo del servizio. Toccalo per aprire la conversazione nella stessa finestra di Posta in arrivo: una chat, a cui puoi rispondere direttamente, con il campo di testo; un’email, nella sua conversazione, con **Rispondi** sotto. La bozza mostra il logo della destinazione, così vedi subito se si tratta di una risposta Slack o di un’email.

Se la bozza tiene conto del contributo di qualcuno in un altro posto, per esempio un suggerimento di un collega su Slack, una riga lo indica, per esempio «In base al messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. Scompare quando un aggiornamento sostituisce la bozza.

Una chat (Slack, WhatsApp, Telegram, Intercom…) mostra un’unica conversazione, dalla più vecchia alla più recente: i messaggi precedenti a quello a cui si riferisce l’attività e le risposte successive. In WhatsApp, Telegram o Signal, i tuoi messaggi sono sulla destra, come nell’app.

I messaggi dell’attività sono contrassegnati con «Questa attività» e si aprono nella visualizzazione, in una chat e in una conversazione email. **Mostra messaggi precedenti**, oppure scorri verso l’alto, per aggiungere i messaggi più vecchi. In un’email, il resto della conversazione è raccolto in sezioni chiuse sopra e sotto il messaggio. **Torna all’attività**, contrassegnato da una freccia indietro nel menu **⋮**, chiude la conversazione e mostra l’attività.

In un’email o in una conversazione WhatsApp, usa la graffetta, incolla uno screenshot nella risposta oppure trascina i file nella conversazione. Vedi [Posta in arrivo](inbox.md#open-and-reply).

Se la conversazione è in Posta in arrivo, **Apri in Posta in arrivo** nel menu **⋮** la apre sullo stesso messaggio. Usa il pulsante Indietro del browser per tornare all’attività.

In un’email di solo testo, i messaggi precedenti citati sono raccolti sotto **•••**, come in Gmail. Premilo per vederli. I link e gli indirizzi vengono mostrati come link, mai come testo `<mailto:…>` non formattato.

Puoi leggere e scorrere un’email mentre le immagini vengono ancora caricate.

Vedi [Posta in arrivo](inbox.md#open-and-reply) per informazioni sui titoli lunghi delle conversazioni, i nomi dei mittenti e le tabelle larghe.

Un messaggio si apre allo stesso modo dalla ricerca, dal Graph, dalle risposte di Chiedi o dall’ultimo controllo, contrassegnato con «Questo messaggio» oppure «Nuovi messaggi».

**Apri in Gmail**, nel menu **⋮** in alto a destra, apre l’email nell’account Gmail che l’ha ricevuta. Su Android la apre nell’app Gmail, se è installata.

**Dettagli** di un’email mostrano solo le informazioni che non sono già nell’intestazione, per esempio gli indirizzi completi in Cc, Bcc o un indirizzo di risposta diverso. Se non ci sono altre informazioni, la sezione non compare.

Una risposta in una conversazione Slack mostra anche i messaggi precedenti all’inizio del thread. **Apri in Slack** o apri l’app del messaggio dal menu **⋮**.

**Dettagli** mostra il nome, il progetto e l’area dell’attività (tocca uno di questi elementi per modificarlo), la tua ultima nota e il risultato di un agente di programmazione. Tocca il titolo per aprire la chat. Un’attività completata resta breve: il messaggio da cui deriva si trova in **Dettagli**.

Un’attività «In attesa di» collega il tuo ultimo messaggio alla persona a cui hai scritto, da cui aspetti una risposta: «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** su un computer, **+** su un telefono oppure `N`) crea un’attività per qualsiasi cosa. Crearla non invia nulla. Se non selezioni **Lavoro** o **Personale**, viene assegnata all’area giusta in base alla persona e all’argomento. Trova anche l’email a cui si riferisce, comprese quelle più vecchie.

Se chiudi il modulo prima di aggiungere l’attività, il testo e le scelte restano salvati per la volta successiva; i file no. **Scarta** nel messaggio li rimuove.

- **Scadenza**: inserisci un giorno o un orario, per esempio «domani», «ven prossimo», «3 nov», «14:00» o «tra 2 ore». Puoi scriverlo anche nella tua lingua. L’icona del calendario mostra le scelte rapide e **Scegli una data**.
- **Si ripete**: l’attività torna con una certa frequenza. Vedi [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende interessate, fino a 5.
- Icona del messaggio: allega il messaggio a cui si riferisce l’attività, per esempio un’email, un messaggio Slack, Teams, WhatsApp, Telegram o qualsiasi altro messaggio disponibile nella tua Machine. Cerca per testo o mittente. Ogni risultato indica la fonte, il mittente e la data.
- **File**: tocca la graffetta, incolla uno screenshot oppure trascina i file sul modulo. Su un telefono, tocca la fotocamera accanto per scattare una foto. Puoi aggiungere fino a 5 file, come in chat (vedi [Aggiungere file](card-chat.md#add-files)). Tocca × per rimuovere un file.

I file restano associati all’attività e la tua Machine li legge mentre ci lavora. Puoi aggiungere anche solo dei file: la tua Machine crea l’attività a partire da un PDF o da un file di testo. Una foto viene mostrata come miniatura: toccala per vederla a grandezza intera.
