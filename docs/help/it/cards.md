---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per la tua conferma. Ecco cosa significano le varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 1ea4d89ae3368946
---
La tua Machine legge tutte le novità e crea un’attività solo quando qualcosa richiede il tuo intervento. Un’attività per ogni questione, anche se riguarda più messaggi.

## Dove trovi le attività

La pagina **Attività** le raggruppa così:

- **Appena fatto**: in alto trovi l’ultimo passaggio che hai confermato, come l’invio di un modulo o la risoluzione di un problema, completato mentre eri via. Rimane qui finché non tocchi **Ho capito**, per un massimo di un giorno, e ricevi una notifica anche sul telefono.
- **Per te**: tutto quello che aspetta il tuo intervento, prima le attività in scadenza entro domani. Ognuna indica **Preparata** (una bozza o un risultato è pronto e **Fallo** o **Invia** lo rende effettivo), **Serve il tuo intervento** (prima serve una tua decisione o una risposta; se il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi dare, come un prezzo, un dato o una scelta, una riga sotto il titolo spiega cosa serve), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per un briefing di una riunione o il riepilogo giornaliero, una riga che indica che è solo da leggere, senza altre azioni da fare (**Fatto** la rimuove).
- **Più vecchie**: attività raccolte qui, senza novità da una settimana (vedi sotto).
- **In attesa di altri**: attività raccolte qui, in cui il prossimo passo spetta a qualcun altro (vedi sotto).
- **Torna più tardi**: attività posticipate, messaggi che [arrivano più tardi](send-later.md) e attività senza risposta a **Serve ancora?** (vedi sotto).
- **Promesse**: le promesse che hai fatto e quelle che ti hanno fatto. Vedi [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività completate, dalla più recente, con l’ora in cui sono state completate, per esempio «Fatto 5 minuti fa». Le attività che sembrano già completate sono contrassegnate con **Sembra fatto**.

Dopo l’invio, una breve nota indica dove è finita l’attività, per esempio «Inviato. Spostato in Fatte» oppure «Inviato. Spostato in Più tardi fino a lunedì». Una risposta che si limita a promettere di fare qualcosa, come «Te lo invio entro martedì», lascia aperta l’attività: «Inviato. Lasciato aperto». **Apri** ti porta all’attività. La ricerca trova le attività in base al titolo o al destinatario, anche in Più tardi e Fatte.

In **Per te** trovi prima le attività scadute o in scadenza entro domani, poi le domande del tuo Fleet, i promemoria di una bacheca e infine tutto il resto. All’interno di ogni gruppo, le più recenti vengono prima. Un’attività mantiene la stessa posizione mentre la tua Machine la prepara e quando viene completata: cambia solo il contrassegno. Negli altri gruppi aperti vengono prima quelle scadute o in scadenza entro domani, poi le altre, dalla più recente. La barra laterale mantiene lo stesso ordine.

**Sembra fatto** significa che la tua Machine ha trovato un segnale che il lavoro è stato completato. Finché l’attività è aperta, **Riapri** la rimette nell’elenco e la tua Machine ne tiene conto. Queste attività non risultano mai in ritardo. Quando un messaggio mostra che il lavoro è stato completato, l’attività si chiude automaticamente dopo un giorno e puoi usare **Annulla**. Altrimenti aspetta che tu selezioni **Segna come fatto**.

Se un messaggio indica che il lavoro era già stato completato prima della prima notifica programmata, l’attività si chiude con **Annulla** e la notifica viene annullata.

Anche un’attività che hai già gestito, per esempio rispondendo su Gmail o Slack, si chiude automaticamente. Una risposta che dice che c’è un file allegato, quando non è così, non la chiude.

Se un messaggio proviene da un indirizzo che somiglia a quello di una persona che conosci, per esempio sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo segnala chiaramente: «Questo non è Sam Lee». La persona viene identificata con il suo indirizzo, mai con il nome che ha usato. La tua Machine verifica il messaggio con la persona all’indirizzo che hai già, mai con chi l’ha scritto.

Un’attività ancora in attesa di qualcun altro, per esempio di una revisione o di una risposta, indica il passaggio con **In attesa di:**. Resta in **In attesa di altri**, raccolta sopra Torna più tardi, finché un nuovo messaggio non la riporta nell’elenco. Lo stesso succede dopo che hai fatto una domanda: l’attività torna la mattina prima della scadenza, alla scadenza se è più tardi nella stessa giornata oppure la mattina successiva se la scadenza è passata. Indica anche chi deve ancora rispondere.

Quando un’attività riguarda un risultato che deve fornire qualcun altro, come un contratto firmato, **Dettagli** lo mostra alla voce **Fatto quando**. L’invio della tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non mostra il risultato, poi si chiude automaticamente mostrando il risultato e **Annulla**. Se non arriva niente entro il momento in cui è ora di sollecitare, l’attività torna con l’opzione **Scrivi un breve sollecito** nella chat. Per cambiare cosa si considera completato, scrivilo nella chat.

Prima di chiudere l’attività, la tua Machine confronta il risultato con quanto concordato nella conversazione, per esempio il prezzo, il testo o il link che hai inviato. La chiude solo se corrispondono e indica cosa ha verificato. Se qualcosa è diverso, non hanno aspettato la tua approvazione oppure la tua parte dello scambio è ancora in sospeso, l’attività torna nell’elenco e spiega il motivo.

Se la risposta dell’altra persona è già in un’altra attività, per esempio una risposta a un messaggio che le hai inviato, si chiude l’attività in attesa e rimanda all’altra, con **Annulla**. Così una risposta corrisponde a una sola attività.

Se il risultato sarà visibile su una pagina web pubblica indicata nei messaggi, per esempio un articolo in cui comparirai, la tua Machine consulta quella pagina quando è il momento di sollecitare. Se il risultato è visibile e non lo era quando l’attività ha iniziato ad aspettare, viene verificato allo stesso modo prima della chiusura. La tua Machine si limita a leggere la pagina, come farebbe chiunque, senza inviare niente.

Se il risultato non è visibile sulla pagina e la scadenza non è ancora passata, la tua Machine la consulta di nuovo la mattina dopo la scadenza. Altrimenti l’attività torna come prima, con la nota «Verificato» o «Impossibile aprire» e la pagina nella chat.

Un’attività senza novità da una settimana passa da Per te a **Più vecchie**, così dopo qualche giorno di assenza trovi prima quelle nuove. Per novità si intendono nuovi messaggi e azioni che hai svolto sull’attività, come un messaggio nella chat, una modifica o un posticipo. Aprirla e basta non conta.

Le attività urgenti, in scadenza a breve o con un invio in corso restano in Per te. **Scarta tutto** contrassegna tutte le attività in Più vecchie come non necessarie dopo una sola conferma. Puoi fare lo stesso una per una con **Non serve**, e usare **Annulla** per annullare l’azione. Una novità riporta l’attività in Per te.

Un’attività che nessuno ha toccato per una settimana chiede una sola volta: **Serve ancora?** **Non serve** la chiude, con la possibilità di usare **Annulla**. **Tieni** la mantiene e la domanda non compare più. Se non rispondi per un’altra settimana, viene raccolta in Torna più tardi e non viene più conteggiata sul badge dell’app né nel riepilogo del mattino. Aprirla, inviare un messaggio nella chat, modificarla, posticiparla o ricevere un nuovo messaggio la riporta nell’elenco.

Una volta a settimana, un progetto inattivo e senza attività aperte può generare un’attività con un prossimo passo specifico, fino a un massimo di tre alla settimana. Vedi [Progetti](projects.md).

Quando niente richiede il tuo intervento, la tua Machine resta in pausa e l’elenco è vuoto. Durante una verifica si riattiva e te lo segnala. Se una verifica non è riuscita o è in ritardo, la riga lo indica e mostra **Controlla ora**.

Le opzioni **Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. La selezione è la stessa sul telefono e sul computer. Quando è selezionato Lavoro o Personale, **Mostra tutto** torna alla visualizzazione completa. Un avviso sulla tua Machine, per esempio un componente che continua a riavviarsi, non è né Lavoro né Personale e compare solo in Tutti.

La riga in cima all’elenco ti permette anche di passare direttamente all’altra visualizzazione: con **Solo personale**, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco mostra il titolo dell’ultimo riepilogo del mattino o della sera e cosa conteggia, per esempio **Riepilogo di ieri sera** · 12 fatte, 3 aperte. Toccalo per rileggere il riepilogo e usare **Copia** per incollarlo dove vuoi. Dopo averlo aperto o aver toccato la sua **×**, resta visibile su tutti i tuoi dispositivi fino al riepilogo successivo.

Se non c’è un riepilogo recente, compare **Oggi finora**: cosa è stato completato oggi e cosa è ancora aperto, per Lavoro e Personale oppure solo per il filtro selezionato.

Le attività di un progetto mostrano il nome del progetto sotto il titolo. Toccalo per aprire il progetto. **Progetto** in **Dettagli** permette di cambiarlo o rimuoverlo. Vedi [le attività di un progetto](projects.md#a-project-s-to-dos).

**Area** in **Dettagli** sposta un’attività nell’altra area. Si spostano con lei anche le fonti che può leggere e da cui può inviare messaggi. **Annulla** nella nota la riporta indietro.

Se un’attività deve passare all’altra area per proseguire e tutti i messaggi da cui proviene si trovano lì, si sposta automaticamente e prosegue. Altrimenti mostra **Sposta in Lavoro** e resta dov’è finché non lo tocchi. Un’attività che hai aggiunto senza selezionare Lavoro o Personale si sposta automaticamente nell’area giusta non appena la trova. Fino ad allora non appartiene né a Lavoro né a Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui proviene. Se ha bisogno di altri messaggi dell’altra area, te lo chiede con **Usa questa email per questa attività**. Una casella di lavoro che hai contrassegnato come Personale viene considerata Personale. Le email destinate a un’altra delle tue aziende finiscono nelle attività di quell’azienda. Un’attività sulla tua vita personale, per esempio un messaggio di famiglia al tuo indirizzo di lavoro, è Personale fin dall’inizio.

Un’attività di lavoro che ti arriva su un account personale, per esempio un cliente su WhatsApp, un ordine nella tua casella personale o una [promessa](promises.md) di lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato a un’area rimane sempre dove l’hai messa. Lavoro o Personale stabilisce dove compare un’attività e con chi viene condivisa, mai dove risponde: la risposta va sempre nella conversazione originale, anche dopo uno spostamento, a meno che tu non scelga un altro modo.

Anche se è Personale, un’attività di questo tipo risponde dall’indirizzo di lavoro a cui è arrivata l’email e non compare mai in un Fleet di lavoro né nel Graph del team.

Se hai almeno due attività in attesa, **Scorri** nell’intestazione di Per te le mostra una alla volta, nell’ordine dell’elenco, con ogni bozza completa e le opzioni **Invia** o **Fallo**, **Chiedi modifiche**, **Fatto**, **Posticipa** e **Salta**.

**Fatto** la contrassegna come completata e passa alla successiva. Puoi annullare l’azione. Su un computer, Invio invia quello che vedi sullo schermo, `C` chiede modifiche, `D` la contrassegna come completata, `S` la posticipa, `→` la salta ed Esc interrompe la procedura. L’intestazione indica quanto tempo ci vuole al tuo ritmo, per esempio «circa 2 min».

**Chiedi modifiche** apre una casella al posto dei pulsanti. Ctrl+Invio (⌘Invio su Mac) invia quello che hai scritto, mentre Esc torna all’attività. L’attività mostra **Riscrittura…** insieme alle tue parole. Invio passa alla successiva mentre la bozza viene riscritta. Quando la nuova bozza è pronta, ricompare alla fine della sessione con l’etichetta **Nuova bozza**.

Anche le attività che ti fanno una domanda vengono incluse nella procedura: **Rispondi** invia la tua risposta. Le attività ancora in preparazione si aggiungono quando sono pronte. Alla fine vengono conteggiate le attività inviate o chiuse e quelle ancora in preparazione.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. I nuovi messaggi di WhatsApp, Telegram e Signal arrivano in circa 15 secondi. La tua Machine controlla i messaggi ricevuti quando ce ne sono 40 in attesa oppure quando il messaggio più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nella verifica successiva, entro un’ora.

Di notte, da 00:00 a 06:30, le verifiche si fermano. I nuovi messaggi vengono comunque letti e conservati, poi controllati tutti insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Connessioni, sotto Verifiche, compare «In pausa per la notte, recupero alle 06:30». Se di notte fai clic, scrivi o scorri nell’app, scrivi nella chat o tocchi un’attività, le verifiche riprendono come al solito finché non resti inattivo per un’ora. **Controlla ora** avvia sempre una verifica immediata.

**Controlla ora** legge subito tutte le fonti. Se non hai attività aperte, tocca la riga della tua Machine per visualizzarla e apri **Dettagli**, che porta a Verifiche in Connessioni. Se hai attività aperte, la trovi in cima su un computer. La riga viene mostrata solo durante una verifica o se una verifica non è riuscita o è in ritardo. Puoi anche chiedere nella chat.

LinkedIn, X e Salesflare seguono i loro tempi.

## Ultima verifica

Dopo una verifica che ha letto nuovi messaggi, sopra le attività compare una riga con i risultati di tutte le fonti lette, per esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» oppure «· 2 nuove attività». Riguarda solo quella verifica: le attività già nell’elenco restano come sono. Se una nuova attività aspetta un momento più adatto, per esempio il riepilogo del mattino, la riga indica fino a quando: «1 attività in attesa fino a domani alle 08:30».

Tocca la riga per vedere ogni conversazione email, chat e notifica con l’icona del servizio di origine: chi ha scritto, l’oggetto o le prime parole e la nuova attività oppure il motivo per cui non serviva farne una, per esempio «Solo in Cc, sta rispondendo un collega» o «Riunione già fissata per giovedì». Se la verifica ha dato solo un motivo generico, non viene mostrato alcun motivo per la conversazione. Tocca una voce per leggerla e vedere cosa è stato detto intorno.

Vengono mostrate le prime 10 voci. Tocca sotto per vedere le altre. Un numero dopo un nome, come (3), indica quanti nuovi messaggi ci sono in quella chat. Una notifica Android su un messaggio già nell’elenco compare una volta sola. La riga resta visibile per 12 ore dalla verifica.

Vengono conteggiate solo le email che hai ricevuto. Le tue risposte vengono lette per avere contesto e rilevare promesse, ma non sono considerate nuove email. Le email della tua Machine, come il riepilogo del mattino o un avviso di correzione, non vengono mai lette né mostrate. Le email su fatturazione, periodo di prova o inviti vengono lette come al solito.

## I pulsanti

Un’attività mostra il prossimo passo, per esempio **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Vedi [Fallo](do-it.md) e [Posticipa](snooze.md).

**Chiedi modifiche** indica cosa cambiare: come svolgere l’attività oppure, quando una bozza è pronta, cosa modificare al suo interno. Se lasci il testo a metà, lo ritrovi quando torni. **Annulla** lo elimina.

**Segna come fatto** indica che l’attività è stata gestita. Su un computer compare con gli altri pulsanti quando ci sta su una riga. Sul telefono è visibile in un’attività pronta senza bozza o che ti fa una domanda; altrimenti si trova in cima al menu **…**. L’attività scompare subito dall’elenco e compare il messaggio **Annulla**. Scorri il messaggio per chiuderlo oppure trascinalo via con il mouse per chiuderlo prima. La modifica resta.

Hai completato l’attività altrove, per esempio rispondendo su Gmail o Slack oppure partecipando a una riunione? Per un giorno dopo aver selezionato **Segna come fatto**, la tua Machine collega all’attività quello che hai fatto altrove: la tua email o il tuo messaggio in chat ai destinatari, oppure una riunione con loro a cui hai partecipato, sugli account della relativa area Lavoro o Personale. Non compare nell’attività. Fa parte della tua [esportazione dei dati](knowledge-export.md). **Annulla** o **Riapri** la rimuove.

Per completare l’attività in un altro modo, scrivilo nella sua **Chat**. La risposta indica solo cosa è cambiato, per esempio il posticipo e fino a quando. Se non è stato possibile cambiare qualcosa, come una scadenza, te lo dice.

Nel menu **…**:

- **Passa…**: assegnala a un collega, a [Claude Code o Codex](hand-to-agent.md) oppure [chiedi a qualcuno di revisionarla](ask-to-review.md).
- **Ripeti…**: l’attività [si ripete con una certa frequenza](recurring.md).
- **Non serve**: l’attività scompare. Se vuoi, puoi indicare il motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine ne tiene conto.

Tocca il titolo o **Nome** in **Dettagli** per rinominare l’attività. Puoi anche chiedere nella chat, per esempio «Rinominala…». Il titolo che scegli resta.

**Riapri** riporta nell’elenco un’attività chiusa. Può tornare anche automaticamente quando succede qualcosa di nuovo, per esempio se ricevi un nuovo messaggio dalla persona, ma non per una tua risposta. In tal caso indica quando è tornata e viene ordinata come nuova. La chat riprende da dove si era interrotta, anche dopo settimane.

Una fattura che devi pagare di persona, da qualsiasi paese, diventa un’attività con l’importo, la scadenza e i dati per il pagamento riportati sulla fattura. Le fatture pagate automaticamente, per esempio con un addebito diretto o una carta registrata, non diventano attività. Quando una email successiva conferma il pagamento, per esempio il mittente conferma di averlo ricevuto, l’attività si chiude automaticamente. Puoi usare **Annulla** per ripristinarla entro un giorno.

Un’attività che serve solo fino a un momento preciso, per esempio una conferma prima di una riunione, si chiude automaticamente dopo quel momento. Viene spostata in **Fatte / scartate** con la dicitura «Non serve più». Puoi usare **Annulla** per ripristinarla entro un giorno.

Prima che un messaggio o un passaggio a qualcun altro risulti pronto, la tua Machine controlla le chat recenti con le persone coinvolte, comprese quelle di gruppo, e aspetta che Slack le legga. Se un messaggio successivo mostra che l’attività è già stata completata, per esempio perché qualcuno ha ricevuto una richiesta e ha detto di sì, si chiude automaticamente. Puoi usare **Annulla** per ripristinarla entro un giorno.

Se qualcun altro scrive nella stessa conversazione dopo che è stata creata la bozza, **Invia** la mette in attesa e mostra «Non inviato: nuovo messaggio nella conversazione». L’attività mostra quel messaggio con **Leggila** e **Rifai per questo messaggio**. Premi di nuovo **Invia** per inviare la bozza così com’è.

Quando un messaggio più recente cambia i piani, per esempio una festa si sposta in un altro locale o una prenotazione viene annullata, The Machine aggiorna le attività. Quelle ancora necessarie seguono i nuovi piani. Quelle che non richiedono più azioni vengono spostate in **Fatte / scartate** con la dicitura «Non serve». Nella chat compare «Aggiornamento:» con il motivo. Puoi usare **Annulla** per ripristinarle entro un giorno.

La prima volta che usi le attività, compare un breve suggerimento sulle azioni principali: **Chiedi modifiche** e **Non serve**. Ti ricorda anche che non viene inviato niente finché non premi **Invia**. Il suggerimento non compare più dopo che usi il relativo pulsante o premi ×.

Il primo giorno, in cima ad Attività compare un saluto che indica chi aspetta da più tempo una tua risposta. La bozza per quella risposta viene preparata per prima, così è pronta al tuo arrivo.

Ogni attività inizia con un titolo. La riga sotto indica le persone coinvolte, l’organizzazione se pertinente (non solo perché una persona ci lavora), il progetto, Lavoro o Personale e quando è arrivata. Tocca un nome per aprire la relativa pagina nel Graph.

Se nel Graph ci sono foto o loghi, vengono mostrati accanto a nomi e organizzazioni; altrimenti compaiono le iniziali. Se un logo non si legge bene in piccolo, per esempio perché è bianco su sfondo trasparente o perché è un marchio orizzontale, viene mostrata anche l’iniziale.

A volte una riga discreta indica cosa non si sa, per esempio «Ultimo contatto 12 giorni fa via email; nessun aggiornamento». Compare quando l’ultimo scambio è datato o senza risposta e indica anche i canali non collegati, come WhatsApp. La tua Machine dice cosa non sa invece di tirare a indovinare.

Se viene indicato un canale non collegato, tocca **Connetti** accanto per collegarlo.

Il titolo descrive cosa bisogna fare e cambia solo se cambia l’attività. Un’attività completata mantiene il titolo e mostra sotto come si è conclusa, per esempio «Fatto: Sam l’ha firmato martedì».

Sopra la bozza, una riga discreta indica il messaggio da cui proviene e mostra il logo del servizio. Toccalo per aprire la conversazione nella stessa finestra di Posta in arrivo: una chat si apre come chat, con il campo per scrivere, mentre un’email si apre come conversazione con **Rispondi** sotto. La bozza mostra il logo della destinazione, così puoi capire subito se è una risposta su Slack o un’email.

Se la bozza tiene conto di un messaggio ricevuto altrove, per esempio un suggerimento di un collega su Slack, una riga lo indica, per esempio «Basata sul messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. Scompare quando un aggiornamento sostituisce la bozza.

Una chat (Slack, WhatsApp, Telegram, Intercom…) mostra un’unica conversazione, dalla più vecchia alla più recente: i messaggi precedenti a quello a cui si riferisce l’attività e le risposte successive. Su WhatsApp, Telegram o Signal i tuoi messaggi sono a destra, come nell’app.

I messaggi a cui si riferisce l’attività sono contrassegnati con «Questa attività» e aperti nella conversazione, sia in chat sia in un thread email. **Mostra messaggi precedenti** o lo scorrimento verso l’alto aggiunge i messaggi più vecchi. Le altre email della conversazione sono raccolte sopra e sotto. **Torna all’attività**, contrassegnato da una freccia indietro nel menu **⋮**, chiude la conversazione e mostra l’attività.

In un’email o in una conversazione WhatsApp, usa la graffetta, incolla uno screenshot nella risposta oppure trascina i file nella conversazione. Vedi [Posta in arrivo](inbox.md#open-and-reply).

Se la conversazione è in Posta in arrivo, **Apri in Posta in arrivo** nel menu **⋮** la apre sullo stesso messaggio. Usa il pulsante Indietro del browser per tornare all’attività.

In un’email di solo testo, i messaggi precedenti citati vengono raccolti dietro **•••**, come in Gmail. Premilo per vederli. I link e gli indirizzi vengono mostrati come link, mai come testo `<mailto:…>` semplice.

Puoi leggere e scorrere un’email mentre le immagini continuano a caricarsi.

Un messaggio si apre allo stesso modo dalla ricerca, dal Graph, dalle risposte di Ask o dall’ultima verifica, contrassegnato con «Questo messaggio» o «Nuovi messaggi».

**Apri in Gmail**, nel menu **⋮** in alto a destra, apre l’email nell’account Gmail a cui è arrivata. Su Android la apre nell’app Gmail, se è installata.

I **Dettagli** di un’email mostrano solo le informazioni non presenti nell’intestazione, come gli indirizzi completi in Cc, Bcc o un indirizzo diverso per le risposte. Se non c’è altro da aggiungere, non vengono mostrati.

Una risposta in un thread Slack mostra anche cosa è stato detto prima che iniziasse il thread. **Apri in Slack** o l’app del messaggio si trovano nel menu **⋮**.

**Dettagli** mostra il nome, il progetto e l’area, che puoi toccare per modificarli, l’ultima nota e il risultato di un agente di programmazione. Tocca il titolo per aprire la chat. Un’attività completata resta breve: il messaggio da cui proviene si trova in **Dettagli**.

Un’attività «In attesa di» collega il tuo ultimo messaggio alla persona a cui aspetti una risposta, per esempio «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** su un computer, **+** sul telefono o `N`) crea un’attività per qualsiasi cosa. Crearla non invia niente. Se non selezioni **Lavoro** o **Personale**, l’attività viene assegnata all’area giusta in base alle persone e all’argomento. Trova anche l’email a cui si riferisce, comprese quelle più vecchie.

Se chiudi il modulo prima di aggiungere l’attività, ritrovi il testo e le scelte quando lo riapri. I file non vengono conservati. **Scarta** nel messaggio li elimina.

- **Scadenza**: scrivi un giorno o un orario, per esempio «domani», «ven prossimo», «3 nov», «14» o «tra 2 ore», anche nella tua lingua. L’icona del calendario mostra le opzioni rapide e **Scegli una data**.
- **Si ripete**: l’attività torna con una certa frequenza. Vedi [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende coinvolte, fino a 5.
- Icona del messaggio: allega il messaggio a cui si riferisce, per esempio un’email, un messaggio su Slack, Teams, WhatsApp, Telegram o qualsiasi altro messaggio disponibile su The Machine. Cerca per testo o mittente. Ogni risultato mostra la fonte, il mittente e la data.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file nel modulo. Sul telefono, la fotocamera accanto scatta una foto. Puoi aggiungere fino a 5 file, come nella chat (vedi [Aggiungere file](card-chat.md#add-files)). Tocca × per rimuovere un file.

I file restano nell’attività e la tua Machine li legge mentre ci lavora. Bastano i file: la tua Machine crea l’attività a partire da un PDF o da un file di testo. Una foto appare come immagine piccola: toccala per vederla a grandezza naturale.
