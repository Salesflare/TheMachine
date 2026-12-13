---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per la tua conferma. Ecco cosa significano le varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 6be41160097731b5
---
La tua Machine legge tutto quello che arriva e crea un’attività solo quando qualcosa richiede il tuo intervento. Un’attività per ogni questione, anche se riguarda più messaggi.

## Dove trovi le attività

La pagina **Attività** le raggruppa così:

- **Appena fatto**: in cima, trovi un ultimo passaggio che hai confermato, come l’invio di un modulo o la risoluzione di un problema, completato mentre non c’eri. Resta lì finché non tocchi **Ho capito**, per un massimo di un giorno. Ricevi una notifica anche sul telefono.
- **Per te**: tutto quello che aspetta il tuo intervento, prima di tutto ciò che scade entro domani. Ogni attività indica **Preparata** (una bozza o un risultato è pronto e **Fallo** o **Invia** lo porta a termine), **Serve il tuo intervento** (prima serve una tua decisione o una risposta; se il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi fornire, come un prezzo, un dato o una scelta, una riga sotto il titolo spiega cosa serve), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per un briefing di riunione o il riepilogo quotidiano, indica che devi solo leggere e non fare nulla (**Fatto** la rimuove).
- **Più vecchie**: attività chiuse, senza novità da una settimana (vedi sotto).
- **In attesa di altri**: attività chiuse in cui il prossimo passo spetta a qualcun altro (vedi sotto).
- **Torna più tardi**: attività posticipate, messaggi che [arriveranno più tardi](send-later.md) e attività senza risposta a **Serve ancora?** (vedi sotto).
- **Promesse**: quello che hai promesso e quello che ti hanno promesso. Vedi [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività completate, dalla più recente, con l’ora in cui sono state completate, per esempio «Fatto 5 minuti fa». Le attività che sembrano già completate sono contrassegnate da **Sembra fatto**.

Dopo l’invio, una breve nota indica dove è finita l’attività, per esempio «Inviata. Spostata in Fatte» o «Inviata. Spostata in Più tardi fino a lunedì». Se la risposta promette solo di fare il lavoro, per esempio «Te lo mando entro martedì», l’attività resta aperta: «Inviata. Lasciata aperta». **Apri** ti porta all’attività. La ricerca trova un’attività per titolo o per destinatario, anche in Più tardi e Fatte.

In **Per te** vengono prima le attività scadute o in scadenza entro domani, poi le domande del tuo Fleet, poi i promemoria di una bacheca e infine tutto il resto. All’interno di ogni gruppo, le più recenti sono in cima. Un’attività mantiene la sua posizione mentre la tua Machine la prepara e quando viene completata: cambia solo il contrassegno. Negli altri gruppi aperti vengono prima quelle scadute o in scadenza entro domani, poi le altre, dalla più recente. La barra laterale mantiene lo stesso ordine.

Subito dopo quelle in scadenza a breve vengono le attività più importanti; in fondo, quelle che stanno perdendo di significato. La tua Machine lo stabilisce in base a ciò che sa già: quanto conta, se hai fatto una promessa, se c’è una scadenza questa settimana, quanto sei in confidenza con le persone e se aspettare peggiora le cose o le rende meno rilevanti. Non devi impostare nulla e non ci sono costi aggiuntivi per l’IA.

Se hai attivato gli [obiettivi](dashboard.md), un’attività che contribuisce a raggiungerne uno viene prima delle altre non in scadenza a breve. Sotto trovi **Aiuta:** e il nome dell’obiettivo.

**Sembra fatto** significa che la tua Machine ha trovato un segnale che il lavoro è terminato. Finché l’attività è ancora aperta, **Riapri** la rimette nell’elenco e aiuta la tua Machine a imparare. Queste attività non risultano mai in ritardo. Quando un messaggio indica che il lavoro è finito, l’attività si chiude automaticamente dopo un giorno e puoi usare **Annulla**. Altrimenti aspetta che tu la contrassegni come **Segna come fatto**.

Se un messaggio indica che il lavoro era già stato completato prima della prima notifica programmata, l’attività si chiude con **Annulla** e la notifica viene annullata.

Anche un’attività che hai già gestito tu, per esempio rispondendo in Gmail o Slack, si chiude automaticamente. Una risposta che dice che è allegato un file, quando non lo è, non la chiude.

Se un messaggio arriva da un indirizzo che somiglia soltanto a quello di una persona che conosci, per esempio sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo segnala chiaramente: «Non è Sam Lee». La persona viene indicata con il suo indirizzo, mai con il nome usato nel messaggio. La tua Machine verifica il messaggio con la persona all’indirizzo che hai già, mai con chi l’ha scritto.

Un’attività ancora in attesa di qualcun altro, per esempio una revisione o una risposta, indica **In attesa di:** e il passaggio previsto. Resta in **In attesa di altri**, chiusa e sopra Torna più tardi, finché un nuovo messaggio non la riporta nell’elenco. Lo stesso succede dopo che hai fatto una domanda: l’attività torna la mattina prima della scadenza, alla scadenza se è più tardi nella giornata oppure la mattina successiva se la scadenza è passata. Indica anche chi deve ancora rispondere.

Quando l’attività riguarda un risultato che deve fornire qualcun altro, come un contratto firmato, in **Dettagli** trovi **Fatto quando**. L’invio della tua parte non la chiude: resta in **In attesa di altri** finché un messaggio non conferma il risultato, poi si chiude automaticamente mostrando il risultato e **Annulla**. Se non arriva nulla entro il momento di ricontattare la persona, l’attività torna nell’elenco con **Scrivi un breve sollecito** nella chat. Per modificare i criteri di completamento, scrivilo nella chat.

Prima di chiuderla, la tua Machine confronta il risultato con quanto concordato nella conversazione, per esempio il prezzo, il testo o il link che hai inviato. La chiude solo se corrispondono e indica cosa ha controllato. Se qualcosa non corrisponde, la persona ha saltato la tua approvazione oppure la tua parte di uno scambio è ancora in sospeso, l’attività torna nell’elenco e spiega il motivo.

Se la risposta dell’altra persona è già associata a un’altra attività, per esempio una risposta a un suo messaggio, si chiude invece l’attività in attesa e rimanda a quella già esistente, con **Annulla**. Così una risposta corrisponde a una sola attività.

Quando il risultato sarà visibile su una pagina web pubblica indicata nei messaggi, per esempio un articolo in cui comparirà il tuo nome, al momento di ricontattare la persona la tua Machine controlla la pagina. Se il risultato è presente e non lo era quando l’attività è entrata in attesa, lo verifica allo stesso modo prima di chiuderla. Si limita a leggere la pagina come farebbe qualsiasi visitatore e non invia mai nulla.

Se il risultato non compare sulla pagina e la scadenza non è ancora passata, la tua Machine la controlla di nuovo la mattina dopo la scadenza. Altrimenti l’attività torna come prima, con «Controllata» o «Impossibile aprire» e la pagina nella chat.

Un’attività senza novità da una settimana passa da Per te a **Più vecchie**, così dopo qualche giorno di assenza trovi prima le attività recenti. Per novità si intende un nuovo messaggio o qualcosa che hai fatto, come scrivere in chat, modificare o posticipare l’attività. Aprirla non conta.

Le attività urgenti, in scadenza a breve o con un invio in corso restano in Per te. Lo stesso vale per quelle importanti, che peggiorano se si aspetta, per cui hai fatto una promessa o che contribuiscono a un obiettivo, a meno che stiano perdendo di significato. **Scarta tutto** contrassegna come non necessarie tutte le attività in Più vecchie dopo una conferma, proprio come fa **Non serve** per una alla volta. Puoi usare **Annulla**. Una novità riporta l’attività in Per te.

Se nessuno interviene su un’attività per una settimana, la tua Machine chiede una volta: **Serve ancora?** **Non serve** la chiude e puoi usare **Annulla**. **Tieni** la mantiene aperta e non te lo chiede più. Se non rispondi per un’altra settimana, l’attività viene chiusa in Torna più tardi e non viene più conteggiata sul numero dell’icona dell’app né nel riepilogo del mattino. Se la apri, scrivi in chat, la modifichi o la posticipi, oppure arriva un nuovo messaggio, torna nell’elenco.

Una volta a settimana, un progetto rimasto inattivo e senza attività aperte può generare un’attività con un prossimo passo specifico, fino a tre a settimana. Vedi [Progetti](projects.md).

Quando nulla richiede il tuo intervento, la tua Machine si riposa e l’elenco è vuoto. Durante un controllo, si riattiva e te lo segnala. Se un controllo non è riuscito o è in ritardo, lo indica con **Controlla ora** sotto.

Le opzioni **Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. Sul telefono e sul computer la scelta è la stessa. Quando è selezionato Lavoro o Personale, **Mostra tutto** riporta a tutte le attività. Un avviso sulla tua Machine, per esempio un componente che continua a riavviarsi, non è né Lavoro né Personale e appare solo in Tutti.

La riga in cima all’elenco permette anche di passare direttamente all’altra opzione: con **Solo personale** selezionato, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco indica il tuo ultimo riepilogo del mattino o della sera e cosa include, per esempio **Riepilogo di ieri sera** · 12 completate, 3 aperte. Toccalo per rileggere il riepilogo e usare **Copia** per incollarlo dove vuoi. Dopo averlo aperto o aver toccato la **×**, resta disponibile su tutti i tuoi dispositivi fino al riepilogo successivo.

Se non hai un riepilogo recente, vedi **Oggi finora**: cosa è stato completato oggi e cosa è ancora aperto, sia per Lavoro sia per Personale oppure solo per l’opzione selezionata.

Un’attività associata a un progetto mostra il nome del progetto sotto il titolo. Toccalo per aprire il progetto. **Progetto** in **Dettagli** permette di modificarlo o rimuoverlo. Vedi [le attività di un progetto](projects.md#a-project-s-to-dos).

**Area** in **Dettagli** sposta un’attività nell’altra area. Si spostano anche le fonti che può leggere e da cui può inviare. **Annulla** nella nota la riporta indietro.

Se per proseguire un’attività serve l’altra area e tutti i messaggi da cui proviene sono lì, si sposta da sola e continua. Altrimenti mostra **Sposta in Lavoro** e non sposta nulla finché non la tocchi. Un’attività che hai creato senza scegliere Lavoro o Personale viene assegnata automaticamente quando trova l’area giusta. Nel frattempo non risulta né Lavoro né Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui proviene. Quando le servono altri messaggi dell’altra area, te lo chiede con **Usa questa email per questa attività**. Una casella di lavoro che hai etichettato come Personale viene considerata Personale. Le email destinate a un’altra delle tue aziende diventano attività di quell’azienda. Un’attività che riguarda la tua vita privata, per esempio un familiare che scrive al tuo indirizzo di lavoro, è Personale fin dall’inizio.

Il lavoro che arriva su un account personale, per esempio un cliente su WhatsApp, un ordine nella tua casella personale o una [promessa](promises.md) di lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato tu resta sempre dove l’hai messa. Lavoro o Personale determina dove appare e con chi viene condivisa, mai dove invia le risposte: una risposta va sempre nella conversazione originale, anche dopo uno spostamento, a meno che tu non scelga un altro modo.

Anche se è Personale, un’attività di questo tipo risponde dall’indirizzo di lavoro a cui è arrivata l’email e non compare mai in un Fleet di lavoro o nel Graph del team.

Se hai almeno due attività in attesa, **Scorri** nell’intestazione di Per te le mostra una alla volta, nell’ordine dell’elenco, con ogni bozza completa e le opzioni **Invia** o **Fallo**, **Chiedi modifiche**, **Fatto**, **Posticipa** e **Salta**.

Fatto la contrassegna come completata e passa alla successiva. Puoi usare Annulla. Sul computer, Invio invia ciò che vedi, `C` chiede modifiche, `D` la contrassegna come completata, `S` la posticipa, `→` la salta ed Esc interrompe. L’intestazione indica quanto tempo serve al tuo ritmo, per esempio «circa 2 min».

**Chiedi modifiche** mostra una casella al posto dei pulsanti. Ctrl+Invio (⌘Invio su Mac) invia quello che hai scritto, mentre Esc torna all’attività. L’attività mostra **Riscrittura…** con le tue parole e puoi premere Invio per passare alla successiva mentre viene riscritta. Quando la nuova bozza è pronta, ricompare in fondo alla sequenza con l’etichetta **Nuova bozza**.

Anche un’attività che ti fa una domanda viene inclusa: **Rispondi** invia la tua risposta. Le attività ancora in preparazione vengono aggiunte quando sono pronte. Alla fine trovi il conteggio di ciò che è stato inviato o chiuso e di ciò che è ancora in preparazione.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. I nuovi messaggi su WhatsApp, Telegram e Signal arrivano in circa 15 secondi. Controlla i messaggi ricevuti quando ne sono in attesa 40 oppure quando il messaggio più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, dalle 00:00 alle 06:30, i controlli si interrompono: i nuovi messaggi vengono comunque letti e conservati, poi controllati insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Connessioni, la voce Controlli indica «In pausa per la notte, riprende alle 06:30». Se di notte fai clic, scrivi o scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono come al solito finché non ti assenti per un’ora. **Controlla ora** avvia sempre un controllo immediato.

**Controlla ora** legge subito tutte le fonti. Se non hai attività aperte, tocca la riga della tua Machine per visualizzarla, con **Dettagli**, che apre Controlli in Connessioni. Se hai attività aperte, su computer la trovi in cima. La riga breve appare solo durante un controllo, oppure se un controllo non è riuscito o è in ritardo. Puoi anche chiedere in chat.

LinkedIn, X e Salesflare seguono i propri tempi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, sopra le attività trovi una riga con ciò che è stato rilevato da ogni fonte letta, per esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» oppure «· 2 nuove attività». La riga riguarda solo quel controllo: le attività già presenti nell’elenco restano invariate. Se una nuova attività è in attesa del momento giusto, per esempio del riepilogo del mattino, la riga indica fino a quando: «1 attività in attesa fino a domani alle 08:30».

Tocca la riga per vedere ogni conversazione email, chat e notifica con l’icona della fonte, chi ha scritto, l’oggetto o le prime parole e la nuova attività o il motivo per cui non serviva farne una, per esempio «Solo in Cc, risponde un collega» o «Riunione già fissata per giovedì». Se il controllo ha fornito solo un motivo generico, la conversazione non ne mostra uno. Tocca una voce per leggerla e vedere il contesto.

Vengono mostrate le prime 10 voci. Toccando sotto, vedi le altre. Un numero accanto a un nome, per esempio (3), indica quanti nuovi messaggi ci sono in quella chat. Una notifica Android relativa a un messaggio già presente nell’elenco viene mostrata una volta sola. La riga resta visibile per 12 ore dopo il controllo.

Vengono conteggiate solo le email che hai ricevuto. Le tue risposte vengono lette per capire il contesto e le promesse, ma non sono considerate nuove email. Le email che la tua Machine invia a te, come il riepilogo del mattino o una notifica di correzione, non vengono mai lette né elencate. Le email relative alla fatturazione, alla prova o a un invito vengono lette normalmente.

## I pulsanti

Un’attività mostra il prossimo passaggio, per esempio **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Vedi [Fallo](do-it.md) e [Posticipa](snooze.md).

Quando un’attività è collegata a una conversazione di [Posta in arrivo](inbox.md), posticiparla posticipa anche la conversazione. Contrassegnando come completata l’ultima attività aperta, anche la conversazione viene contrassegnata come completata. Riaprendo o ripristinando l’attività posticipata, torna anche la conversazione.

**Chiedi modifiche** ti permette di specificare cosa cambiare: come svolgere l’attività oppure, quando una bozza è pronta, cosa modificare nella bozza. Se lasci il testo a metà, lo ritrovi quando torni. **Annulla** lo elimina.

**Segna come fatto** indica che l’attività è stata gestita. Sul computer compare con gli altri pulsanti quando c’è spazio su una riga. Sul telefono è visibile per un’attività pronta senza bozza o per una che ti fa una domanda; altrimenti si trova in cima al menu **…**. L’attività scompare subito dall’elenco e nel messaggio compare **Annulla**. Scorri il messaggio per chiuderlo oppure trascinalo via con il mouse. La modifica resta.

Hai svolto il lavoro altrove, per esempio rispondendo in Gmail o Slack o partecipando a una riunione? Per un giorno dopo **Segna come fatto**, la tua Machine collega all’attività ciò che hai fatto altrove: le tue email o i tuoi messaggi in chat alle persone coinvolte oppure una riunione a cui hai partecipato con loro, negli account della relativa area Lavoro o Personale. Non lo mostra nell’attività. Fa parte della tua [esportazione delle conoscenze](knowledge-export.md). **Annulla** o **Riapri** lo rimuove.

Per completarla in un altro modo, scrivilo nella **Chat** dell’attività. La risposta indica solo cosa è cambiato, per esempio il posticipo e fino a quando. Se non è stato possibile modificare qualcosa, come una scadenza, te lo dice.

Nel menu **…**:

- **Passa…**: assegnala a un collega, a [Claude Code o Codex](hand-to-agent.md), oppure [chiedi a qualcuno di rivederla](ask-to-review.md).
- **Ripeti…**: l’attività [torna a intervalli regolari](recurring.md).
- **Non serve**: l’attività viene rimossa. Se vuoi, puoi indicare il motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine impara da queste indicazioni.

Tocca il titolo o **Nome** in **Dettagli** per modificarlo, oppure chiedilo nella chat, per esempio «Rinominala …». Il titolo che scegli resta.

**Riapri** riporta nell’elenco un’attività chiusa. Può tornare anche automaticamente quando succede qualcosa di nuovo, per esempio se ricevi un nuovo messaggio dalla persona, ma non quando rispondi tu. L’attività indica quando è tornata e viene ordinata come nuova. La chat riprende da dove si era interrotta, anche dopo settimane.

Una fattura che devi pagare tu, da qualsiasi paese, diventa un’attività con l’importo, la data di scadenza e i dati di pagamento indicati nella fattura. Non succede con le fatture pagate automaticamente, per esempio tramite addebito diretto o carta registrata. Quando una email successiva ne conferma il pagamento, per esempio una conferma del mittente, l’attività si chiude automaticamente. **Annulla** la ripristina per un giorno.

Un’attività che serve solo fino a un momento preciso, come una conferma prima di una riunione, si chiude automaticamente allo scadere. Passa in **Fatte / scartate** con l’etichetta «Non serve più». **Annulla** la ripristina per un giorno.

Prima che un messaggio o un passaggio per qualcun altro risulti pronto, la tua Machine controlla le chat recenti con le persone coinvolte, comprese quelle di gruppo, e aspetta che Slack le abbia lette. Se un messaggio successivo mostra che il lavoro è già stato completato, per esempio perché è stato chiesto e la persona ha detto di sì, l’attività si chiude automaticamente. **Annulla** la ripristina per un giorno.

Se qualcun altro scrive nella stessa conversazione dopo la creazione della bozza, **Invia** la mette in attesa e mostra: «Non inviata: nuovo messaggio nella conversazione». L’attività mostra il messaggio con **Leggila** e **Rifai per questo messaggio**. Premi di nuovo **Invia** per spedire la bozza così com’è.

Quando un messaggio più recente cambia i piani, per esempio una festa si sposta in un’altra location o una prenotazione viene annullata, The Machine aggiorna le attività autonomamente. Quelle ancora necessarie seguono i nuovi piani. Quelle senza più nulla da fare passano in **Fatte / scartate** con l’etichetta «Non serve», la chat spiega «Aggiornamento:» e il motivo, e **Annulla** le ripristina per un giorno.

Nelle prime attività, un breve suggerimento mostra le azioni principali: **Chiedi modifiche** e **Non serve**. Ti ricorda anche che non viene inviato nulla finché non premi **Invia**. Il suggerimento scompare definitivamente dopo che usi il pulsante o premi ×.

Il primo giorno, in cima alla pagina Attività trovi un saluto e il nome della persona che aspetta da più tempo una tua risposta. La risposta viene preparata per prima, così è pronta quando arrivi.

Ogni attività inizia con il titolo. La riga sotto indica a chi riguarda, l’organizzazione se pertinente (mai solo perché una persona ci lavora), il progetto, Lavoro o Personale e quando è arrivata. Tocca un nome per aprire la relativa pagina nel Graph.

Se nel Graph sono disponibili, accanto al nome di una persona o di un’organizzazione trovi la foto o il logo; altrimenti le iniziali. Se un logo non si legge bene in piccolo, per esempio perché è bianco su sfondo trasparente o è un logotipo molto largo, viene mostrata anche l’iniziale.

A volte una riga discreta indica cosa non è noto, per esempio «Ultimo contatto 12 giorni fa via email; nessun aggiornamento». Compare quando l’ultimo scambio è vecchio o senza risposta e indica i canali non collegati, come WhatsApp. La tua Machine dice cosa non sa invece di indovinare.

Quando viene indicato un canale non collegato, tocca **Connetti** accanto al nome per collegarlo.

Il titolo descrive cosa c’è da fare e cambia solo se cambia l’attività. Un’attività completata mantiene il titolo e mostra sotto come si è conclusa, per esempio «Fatto: Sam l’ha firmato martedì».

Sopra la bozza, una riga in grigio indica il messaggio da cui proviene, con il logo del servizio. Toccalo per aprire la conversazione nella stessa finestra di Posta in arrivo: una chat che puoi usare come una normale chat, con il campo di testo, oppure un’email nella sua conversazione con **Rispondi** sotto. La bozza mostra il logo della destinazione, così vedi subito se è una risposta su Slack o un’email.

Se la bozza tiene conto di un contributo ricevuto altrove, per esempio un suggerimento di un collega su Slack, una riga lo indica, per esempio «Basata sul messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. Scompare quando un aggiornamento sostituisce la bozza.

Una chat (Slack, WhatsApp, Telegram, Intercom…) mostra un’unica conversazione, dalla più vecchia alla più recente: i messaggi precedenti a quello dell’attività e le risposte successive. In WhatsApp, Telegram o Signal i tuoi messaggi sono a destra, come nell’app.

I messaggi collegati all’attività sono contrassegnati da «Questa attività» e aperti nella conversazione, in una chat o in una conversazione email. **Mostra messaggi precedenti** o scorrere verso l’alto aggiunge i messaggi più vecchi. Il resto della conversazione email è chiuso sopra e sotto il messaggio. **Torna all’attività**, con una freccia indietro nel menu **⋮**, chiude la conversazione e mostra l’attività.

In una conversazione email o WhatsApp, usa la graffetta, incolla uno screenshot nella risposta o trascina i file nella conversazione. Vedi [Posta in arrivo](inbox.md#open-and-reply).

Se la conversazione è in Posta in arrivo, **Apri in Posta in arrivo** nel menu **⋮** la apre sullo stesso messaggio. Usa il pulsante Indietro del browser per tornare all’attività.

In un’email in testo semplice, i messaggi precedenti citati sono chiusi dietro **•••**, come in Gmail. Premilo per visualizzarli. I link e gli indirizzi sono mostrati come link, mai come testo grezzo `<mailto:…>`.

Puoi leggere e scorrere un’email mentre le immagini si caricano.

Vedi [Posta in arrivo](inbox.md#open-and-reply) per sapere come vengono mostrati i titoli lunghi delle conversazioni, i nomi dei mittenti e le tabelle larghe.

Un messaggio si apre allo stesso modo dalla ricerca, dal Graph, dalle risposte di Ask o dall’ultimo controllo. È contrassegnato da «Questo messaggio» (o «Nuovi messaggi»).

**Apri in Gmail**, nel menu **⋮** in alto a destra, apre l’email nell’account Gmail a cui è arrivata. Su Android si apre nell’app Gmail, se è installata.

I **Dettagli** di un’email mostrano solo le informazioni non visibili nell’intestazione, per esempio gli indirizzi Cc completi, Bcc o un indirizzo di risposta diverso. Se non c’è altro da aggiungere, non vengono mostrati.

In una conversazione Slack vengono mostrati anche i messaggi precedenti all’inizio del thread. **Apri in Slack** o nell’app del messaggio si trova nel menu **⋮**.

**Dettagli** mostra il nome, il progetto e l’area (tocca uno di questi elementi per modificarlo), l’ultima nota e il risultato dell’agente di programmazione. Tocca il titolo per aprire la chat. Un’attività completata resta compatta; il messaggio da cui proviene si trova in **Dettagli**.

Un’attività «In attesa di» collega il tuo ultimo messaggio alla persona e quello che stai aspettando, per esempio «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** sul computer, **+** sul telefono o `N`) crea un’attività per qualsiasi cosa. Non invia nulla. Se non selezioni **Lavoro** o **Personale**, l’attività viene assegnata all’area giusta in base alle persone coinvolte e all’argomento. Trova anche l’email a cui fa seguito, comprese quelle meno recenti.

Se chiudi il modulo prima di aggiungere l’attività, ritrovi il testo e le opzioni la volta successiva, ma non i file. **Scarta** nel messaggio li rimuove.

- **Scadenza**: inserisci un giorno o un orario, per esempio «domani», «ven prossimo», «3 nov», «14» o «tra 2 ore», anche nella tua lingua. L’icona del calendario mostra le opzioni rapide e **Scegli una data**.
- **Si ripete**: l’attività torna a intervalli regolari. Vedi [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende a cui riguarda, fino a un massimo di 5.
- Icona del messaggio: allega il messaggio a cui riguarda, per esempio un’email, un messaggio su Slack, Teams, WhatsApp, Telegram o un’altra fonte disponibile nella tua Machine. Cerca per testo o mittente. Ogni risultato indica la fonte, chi l’ha inviato e quando.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file sul modulo. Sul telefono, l’icona della fotocamera accanto scatta una foto. Puoi aggiungere fino a 5 file, come in chat (vedi [Aggiungere file](card-chat.md#add-files)). Tocca × per rimuovere un file.

I file restano associati all’attività e la tua Machine li legge mentre ci lavora. Puoi creare un’attività anche solo con i file: ricava i dettagli da un PDF o da un file di testo. Una foto viene mostrata come immagine piccola. Tocca per vederla a grandezza naturale.
