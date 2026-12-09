---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per il tuo sì. Scopri cosa significano le varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: bdd24291e4f8b73e
---
La tua Machine legge tutto ciò che arriva e crea un’attività solo quando qualcosa richiede il tuo intervento. Un’attività per ogni questione, anche se coinvolge più messaggi.

## Dove si trovano le attività

La pagina **Attività** le raggruppa:

- **Appena fatto**: in cima, trovi l’ultimo passaggio che hai confermato, come un modulo o una segnalazione, completato mentre non c’eri. Resta qui finché non tocchi **Ho capito**, per un massimo di un giorno, e ricevi una notifica anche sul telefono.
- **Per te**: tutto ciò che è in attesa del tuo intervento, a partire da ciò che scade entro domani. Ogni attività indica **Preparata** (una bozza o un risultato è pronto e **Fallo** o **Invia** lo porta a termine), **Serve il tuo intervento** (prima serve una tua decisione o una risposta; se il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi fornire, come un prezzo, un’informazione o una scelta, una riga sotto il titolo ti dice cosa serve), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per il riepilogo di una riunione o il riepilogo giornaliero, una riga che indica che è solo da leggere, senza nulla da fare (**Fatto** la rimuove).
- **Più vecchie**: attività ripiegate, senza novità da una settimana (vedi sotto).
- **In attesa di altri**: attività ripiegate, in cui il prossimo passaggio spetta a qualcun altro (vedi sotto).
- **Torna più tardi**: attività posticipate, messaggi che [arrivano più tardi](send-later.md) e attività senza risposta alla domanda **Serve ancora?** (vedi sotto).
- **Promesse**: le promesse che hai fatto e quelle che altri hanno fatto a te. Vedi [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività concluse, dalla più recente, con l’ora in cui sono state completate, per esempio «Fatto 5 minuti fa». Le attività che sembrano già concluse sono contrassegnate come **Sembra fatto**.

Dopo l’invio, una breve nota indica dove è finita l’attività, per esempio «Inviato. Spostato in Fatte.» oppure «Inviato. Spostato in Più tardi fino a lunedì». Se una risposta promette solo di occuparsi del lavoro, come «Te lo invio entro martedì», l’attività resta aperta: «Inviato. Lasciato aperto». **Apri** ti porta all’attività. La ricerca trova un’attività per titolo o per destinatario, anche in Più tardi e Fatte.

In **Per te** vengono prima le attività in ritardo o in scadenza entro domani, poi le domande del tuo Fleet, quindi i promemoria di una bacheca e infine il resto. All’interno di ogni gruppo, le più recenti vengono prima. Un’attività mantiene la sua posizione mentre la tua Machine la prepara e quando è completata: cambia solo il contrassegno. Negli altri gruppi aperti vengono prima quelle in ritardo o in scadenza entro domani, poi le altre in ordine dalla più recente. La barra laterale mantiene lo stesso ordine.

**Sembra fatto** indica che la tua Machine rileva che l’attività è conclusa, per esempio «PR #3451 integrata», ma non è ancora stata chiusa. **Riapri** la rimette nell’elenco e la tua Machine impara da questa azione. Queste attività non risultano mai in ritardo. Se il messaggio lo indica, l’attività si chiude da sola dopo un giorno, con **Annulla**. Altrimenti resta in attesa che tu scelga **Segna come completata**.

Anche un’attività che hai già gestito tu, per esempio rispondendo in Gmail o Slack, si chiude da sola. Una risposta che dice che un file è allegato quando non lo è, invece, non la chiude.

Quando un messaggio arriva da un indirizzo che assomiglia soltanto a quello di una persona che conosci, per esempio sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo dice chiaramente: «Questo non è Sam Lee». Mostra la persona con il suo indirizzo, mai con il nome che ha usato. La tua Machine verifica il messaggio con la persona all’indirizzo che hai già, mai con chi l’ha scritto.

Un’attività ancora in attesa di qualcun altro, per esempio una revisione o una risposta, indica il passaggio in attesa con **In attesa di:**. Si trova in **In attesa di altri**, ripiegata sopra Torna più tardi, finché un nuovo messaggio non la riporta nell’elenco. Lo stesso succede dopo che hai risposto con una domanda: l’attività torna la mattina prima della scadenza, alla scadenza se è più tardi oggi, oppure la mattina dopo se la scadenza è passata. Indica anche chi è ancora in attesa di rispondere.

Quando un’attività riguarda un risultato che deve fornire qualcun altro, come un contratto firmato, **Dettagli** lo mostra alla voce **Fatto quando**. Inviare la tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non mostra il risultato, poi si chiude da sola mostrando il risultato e **Annulla**. Se non arriva nulla entro il momento in cui è ora di sollecitare, l’attività torna con **Scrivi un breve sollecito** nella chat. Per cambiare cosa conta come completamento, scrivilo nella chat.

Prima di chiudersi, la tua Machine confronta il risultato con quanto concordato nella conversazione, per esempio il prezzo, il testo o il link che hai inviato. Si chiude solo se corrispondono e indica cosa ha controllato. Se qualcosa è diverso, se hanno saltato la tua approvazione o se una tua parte dello scambio è ancora in sospeso, l’attività torna nell’elenco e ti spiega il motivo.

Se la risposta è già presente in un’altra attività, per esempio una risposta a un messaggio che hai inviato, si chiude invece l’attività in attesa e rimanda all’altra, con **Annulla**, così una risposta corrisponde a una sola attività.

Quando il risultato deve apparire su una pagina web pubblica indicata nei messaggi, per esempio un articolo in cui comparirà il tuo nome, la tua Machine legge quella pagina quando arriva il momento di sollecitare. Se il risultato è presente sulla pagina e non c’era quando l’attività è entrata in attesa, lo verifica allo stesso modo prima di chiudere l’attività. Legge solo la pagina, come farebbe qualsiasi visitatore, e non invia nulla.

Se il risultato non appare sulla pagina e la scadenza è ancora futura, la tua Machine la legge di nuovo la mattina dopo la scadenza. Altrimenti l’attività torna come prima, con «Controllato» o «Impossibile aprire» e la pagina nella chat.

Un’attività senza novità per una settimana passa da Per te a **Più vecchie**, così dopo qualche giorno di assenza trovi prima quelle nuove. Per novità si intende un nuovo messaggio nell’attività o qualcosa che hai fatto, come un messaggio in chat, una modifica o un posticipo. Aprire l’attività non conta.

Le attività urgenti, quelle in scadenza a breve e quelle con un invio in corso restano in Per te. **Scarta tutto** contrassegna come non necessarie tutte le attività in Più vecchie dopo una sola conferma, come fa **Non serve** con una singola attività, con **Annulla**. Se arriva una novità, l’attività torna in Per te.

Un’attività che nessuno ha toccato per una settimana chiede una volta: **Serve ancora?** **Non serve** la chiude, con **Annulla**. **Tieni** la mantiene e non te lo chiederà più. Se non rispondi per un’altra settimana, viene ripiegata in Torna più tardi e non viene più conteggiata sul numero dell’icona dell’app né nel riepilogo mattutino. Aprirla, scrivere un messaggio in chat, modificarla, posticiparla o ricevere un nuovo messaggio la riporta nell’elenco.

Una volta a settimana, un progetto che non ha avuto novità e non ha attività aperte può generare un’attività con un prossimo passaggio specifico, fino a tre a settimana. Vedi [Progetti](projects.md).

Quando niente richiede il tuo intervento, la tua Machine riposa e l’elenco è vuoto. Mentre esegue un controllo, si riattiva e te lo indica. Se un controllo non è riuscito o è in ritardo, la riga lo segnala e mostra **Controlla ora**.

Le opzioni **Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. Sul telefono e sul computer trovi la stessa selezione. Quando è attivo Lavoro o Personale, **Mostra tutto** torna a tutte le attività. Un avviso sulla tua Machine, come un componente che continua a riavviarsi, non è né Lavoro né Personale e appare solo in Tutti.

La riga in cima all’elenco permette anche di passare direttamente all’altra opzione: in **Solo personale**, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco mostra il nome dell’ultimo riepilogo mattutino o serale e cosa includeva, per esempio **Riepilogo di ieri sera** · 12 completate, 3 aperte. Tocca la riga per rileggere il riepilogo, con **Copia** per incollarlo dove vuoi. Dopo averlo aperto o aver toccato la sua **×**, resta su tutti i tuoi dispositivi fino al riepilogo successivo.

Se non c’è un riepilogo recente, viene mostrato **Oggi finora**: cosa è stato completato oggi e cosa è ancora aperto, per Lavoro e Personale oppure solo per l’opzione selezionata.

Un’attività collegata a un progetto mostra il nome del progetto sotto il titolo. Toccalo per aprire il progetto. **Progetto** in **Dettagli** permette di cambiarlo o rimuoverlo. Vedi [Le attività di un progetto](projects.md#a-project-s-to-dos).

**Area** in **Dettagli** sposta un’attività nell’altra area. Con l’attività si spostano anche le fonti che può leggere e a cui può inviare messaggi. **Annulla** nella nota la riporta dov’era.

Quando un’attività ha bisogno dell’altra area per proseguire e tutti i messaggi da cui deriva si trovano già lì, si sposta da sola e continua. Altrimenti mostra **Sposta in Lavoro** e non sposta nulla finché non lo tocchi. Un’attività che hai creato senza scegliere Lavoro o Personale si sposta da sola quando trova la sua area. Fino ad allora non è assegnata né a Lavoro né a Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui deriva. Se ha bisogno di altri messaggi nell’altra area, chiede il tuo consenso con **Usa questa email per questa attività**. Una casella di lavoro che hai etichettato come Personale viene considerata Personale. Le email per un’altra delle tue aziende finiscono nelle attività di quell’azienda; un’attività che riguarda la tua vita personale, come un familiare che scrive al tuo indirizzo di lavoro, è Personale fin dall’inizio.

Il lavoro che ti arriva su un account personale, per esempio un cliente su WhatsApp, un ordine nella casella personale o una [promessa](promises.md) di lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato tu resta sempre dove l’hai messa. Lavoro o Personale determina dove appare e con chi è condivisa, mai dove invia le risposte: una risposta va sempre nella conversazione originale, anche dopo uno spostamento, a meno che tu non scelga un’altra modalità.

Un’attività Personale di questo tipo risponde comunque dall’indirizzo di lavoro a cui è arrivata l’email e non appare mai in un Fleet di lavoro o nel Graph del team.

Se ci sono almeno due attività in attesa, **Scorri** nell’intestazione di Per te permette di passare da una all’altra, nell’ordine dell’elenco, con ogni bozza completa e le opzioni **Invia** o **Fallo**, **Chiedi modifiche**, **Posticipa** e **Salta**. Sul computer, Invio invia ciò che è sullo schermo, `S` posticipa, `→` salta e Esc interrompe. L’intestazione indica quanto tempo ci vuole al tuo ritmo, per esempio «circa 2 min».

Alla fine viene indicato quante attività sono state inviate o chiuse e quante sono ancora in preparazione.

Le attività che ti fanno una domanda non sono incluse in nessuno dei due gruppi: richiedono una risposta, non un tocco.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. I nuovi messaggi su WhatsApp, Telegram e Signal arrivano entro circa 15 secondi. Esegue un controllo quando sono in attesa 40 messaggi oppure quando il messaggio più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, da 00:00 a 06:30, i controlli si fermano: i nuovi messaggi vengono comunque letti e conservati, poi controllati tutti insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Connessioni, la voce Controlli indica «In pausa per la notte, recupero alle 06:30». Se di notte fai clic, scrivi o scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono come al solito finché non resti inattivo per un’ora. **Controlla ora** avvia sempre un controllo immediato.

**Controlla ora** legge subito tutte le fonti. Se non ci sono attività aperte, tocca la riga della tua Machine per visualizzarla con **Dettagli**, che apre Controlli in Connessioni. Se ci sono attività aperte, sul computer trovi il pulsante in cima. Una breve riga viene mostrata solo mentre è in corso un controllo o quando un controllo non è riuscito o è in ritardo. Puoi anche chiederlo in chat.

LinkedIn, X e Salesflare seguono i propri tempi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, sopra le attività appare una riga con ciò che è stato trovato in tutte le fonti lette, per esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» oppure «· 2 nuove attività». La riga riguarda solo quel controllo: le attività già presenti restano in attesa come prima. Se una nuova attività viene tenuta da parte per un momento più adatto, come il riepilogo del mattino, la riga indica fino a quando: «1 attività in attesa fino a domani alle 08:30».

Tocca la riga per vedere ogni conversazione email, chat e notifica con l’icona della rispettiva fonte: chi ha scritto, l’oggetto o le prime parole e la nuova attività o il motivo per cui non serviva nulla, per esempio «Solo in Cc, risponde un collega» o «Riunione già fissata per giovedì». Una conversazione non mostra un motivo se il controllo ha dato solo una risposta generica. Toccala per leggerla e vedere cosa è stato detto prima e dopo.

Vengono mostrati i primi 10 risultati; tocca sotto per vedere gli altri. Un numero dopo un nome, come (3), indica quanti nuovi messaggi ci sono in quella chat. Una notifica Android su un messaggio già presente nell’elenco viene mostrata una sola volta. La riga resta visibile per 12 ore dopo il controllo.

Vengono conteggiate solo le email ricevute. Le tue risposte vengono lette per avere il contesto e rilevare le promesse, ma non sono nuove email. Le email che la Machine invia a te, come il riepilogo del mattino o un avviso di correzione, non vengono mai lette né mostrate. Le email di fatturazione, relative alla prova o a un invito vengono lette normalmente.

## I pulsanti

Un’attività mostra il passaggio successivo, come **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Vedi [Fallo](do-it.md) e [Posticipa](snooze.md).

**Chiedi modifiche** indica cosa cambiare: come svolgere l’attività oppure, quando una bozza è pronta, cosa modificarvi. Se lasci la richiesta a metà, la ritrovi quando torni; **Annulla** la elimina.

**Segna come completata** indica che l’attività è stata gestita. Sul computer appare insieme agli altri pulsanti quando c’è spazio su una sola riga. Sul telefono è visibile su un’attività pronta senza bozza o che ti fa una domanda; altrimenti si trova in cima al menu **…**. L’attività lascia subito l’elenco e nel messaggio compare **Annulla**. Scorri via il messaggio o trascinalo fuori con il mouse per chiuderlo prima. La modifica resta salvata.

L’hai fatto altrove, per esempio rispondendo in Gmail o Slack o partecipando a una riunione? Per un giorno dopo **Segna come completata**, la tua Machine collega all’attività ciò che hai fatto altrove: la tua email o il tuo messaggio in chat alle persone coinvolte, oppure una riunione con loro a cui hai partecipato, sugli account della relativa area Lavoro o Personale. Non viene mostrato nell’attività. Fa parte della tua [esportazione dei dati](knowledge-export.md). **Annulla** o **Riapri** lo rimuove.

Per completare l’attività in un altro modo, scrivilo nella **Chat**. La risposta indica solo cosa è cambiato, per esempio un posticipo e fino a quando. Se non è stato possibile modificare qualcosa, come una scadenza, te lo dice.

Nel menu **…**:

- **Passa…**: assegna l’attività a un collega, a [Claude Code o Codex](hand-to-agent.md), oppure [chiedi a qualcuno di rivederla](ask-to-review.md).
- **Ripeti…**: l’attività [si ripresenta a intervalli regolari](recurring.md).
- **Non serve**: l’attività scompare. Puoi anche indicare il motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine impara da questa scelta.

Tocca il titolo o **Nome** in **Dettagli** per rinominare l’attività, oppure chiedilo nella chat, per esempio «Rinominala …». Il titolo che scegli resta invariato.

**Riapri** riporta nell’elenco un’attività chiusa. Può anche riapparire da sola quando succede qualcosa di nuovo, per esempio quando arriva un nuovo messaggio, ma non quando rispondi tu. In quel caso mostra quando è tornata e viene ordinata tra le nuove. La chat riprende da dove era rimasta, anche dopo settimane.

Una fattura che devi pagare tu, da qualunque Paese, diventa un’attività con l’importo, la scadenza e i dati di pagamento indicati nella fattura. Le fatture pagate automaticamente, per esempio con un addebito diretto o una carta registrata, non lo diventano. Quando un’email successiva indica che è stata pagata, per esempio una conferma del mittente, l’attività si chiude da sola. **Annulla** la riporta nell’elenco per un giorno.

Un’attività che serve solo fino a un momento preciso, come una conferma da ricevere prima di una riunione, si chiude da sola dopo quell’ora. Passa in **Fatte / scartate** con l’indicazione «Non serve più». **Annulla** la riporta nell’elenco per un giorno.

Prima che un messaggio o un passaggio ad altri risulti pronto, la tua Machine controlla le chat recenti con le persone coinvolte, incluse le chat di gruppo, e aspetta che Slack le legga. Se un messaggio successivo indica che l’attività è già stata completata, per esempio perché è stata fatta una richiesta e hanno risposto di sì, l’attività si chiude da sola. **Annulla** la riporta nell’elenco per un giorno.

Se qualcuno scrive nella stessa conversazione dopo la creazione della bozza, **Invia** la mette in attesa: «Non inviato: nuovo messaggio nella conversazione». L’attività mostra quel messaggio con **Leggila** e **Rifai per questo messaggio**. Tocca di nuovo **Invia** per inviare la bozza così com’è.

Quando un messaggio più recente modifica i piani, per esempio una festa spostata in un altro locale o una prenotazione annullata, The Machine aggiorna da sola le attività. Quelle ancora necessarie seguono i nuovi piani. Le attività che non richiedono più nulla passano in **Fatte / scartate** con l’indicazione «Non serve»; nella chat compare «Aggiornamento:» seguito dal motivo e **Annulla** le riporta nell’elenco per un giorno.

Nelle prime attività compare un breve suggerimento con le azioni principali: **Chiedi modifiche** e **Non serve**, e un promemoria che nulla viene inviato finché non premi **Invia**. Il suggerimento scompare definitivamente quando usi il relativo pulsante o premi ×.

Il primo giorno, in cima ad Attività trovi un saluto e il nome della persona che aspetta da più tempo una tua risposta. La bozza di quella risposta viene preparata per prima, così è pronta al tuo arrivo.

Ogni attività inizia con il titolo. La riga sotto indica a chi si riferisce, l’organizzazione se pertinente (non solo perché una persona ci lavora), il progetto, Lavoro o Personale e quando è arrivata. Tocca un nome per aprire la relativa pagina nel Graph.

Se nel Graph è presente una foto o un logo, il nome e l’organizzazione lo mostrano; altrimenti mostrano le iniziali. Un logo poco leggibile in piccolo, per esempio bianco su sfondo trasparente o con un marchio molto largo, viene sostituito dalle iniziali.

A volte una riga più discreta segnala cosa non è noto, per esempio «Ultimo contatto 12 giorni fa via email; nessuna novità da allora». Compare quando l’ultimo contatto con quella persona è datato o senza risposta e indica i canali non collegati, come WhatsApp. La tua Machine dice ciò che non sa invece di fare supposizioni.

Quando viene indicato un canale non collegato, tocca **Connetti** accanto al suo nome per collegarlo.

Il titolo indica cosa bisogna fare e cambia solo se cambia l’attività. Un’attività completata mantiene il titolo e mostra sotto come si è conclusa, per esempio «Fatto: Sam ha firmato martedì».

Una riga discreta sopra la bozza indica il messaggio da cui deriva e mostra il logo del servizio. Toccalo per leggere la conversazione. La bozza mostra il logo del servizio a cui verrà inviata, così puoi vedere subito se è una risposta su Slack o un’email.

Se la bozza si basa sul contributo di qualcuno in un altro luogo, per esempio un suggerimento di un collega su Slack, una riga lo indica, per esempio «Basata sul messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. Scompare quando un aggiornamento sostituisce la bozza.

Una chat (Slack, WhatsApp, Telegram, Intercom…) viene mostrata come un’unica conversazione, dalla più vecchia alla più recente: i messaggi precedenti a quello a cui si riferisce l’attività e le risposte successive. In WhatsApp, Telegram o Signal i tuoi messaggi sono sulla destra, come nell’app. Il messaggio dell’attività è contrassegnato con «Questa attività» e viene aperto direttamente. **Mostra messaggi precedenti** aggiunge quelli più vecchi. In un’email, il resto della conversazione è ripiegato sopra e sotto il messaggio.

In un’email di solo testo, i messaggi precedenti citati sono ripiegati dietro **•••**, come in Gmail. Toccalo per visualizzarli. I link e gli indirizzi vengono mostrati come link, mai come testo grezzo `<mailto:…>`.

Un messaggio si apre allo stesso modo dalla ricerca, dal Graph, dalle risposte di Ask o dall’ultimo controllo, contrassegnato con «Questo messaggio» (o «Nuovi messaggi»).

**Apri in Gmail**, nel menu **⋮** in alto a destra, apre l’email nell’account Gmail a cui è arrivata. Su Android la apre nell’app Gmail, se l’hai installata.

I **Dettagli** di un’email mostrano solo le informazioni non presenti nell’intestazione, come gli indirizzi completi in Cc, i destinatari in Ccn o un indirizzo di risposta diverso. Se non c’è altro da aggiungere, non vengono mostrati.

Una risposta in una conversazione Slack mostra anche i messaggi inviati prima dell’inizio della conversazione. Anche il link di un’attività al messaggio corrispondente apre la conversazione qui, con **Apri in Slack** nel menu **⋮**.

**Dettagli** mostra il nome, il progetto, l’area (tocca per modificarli), la tua ultima nota e il risultato di un agente di programmazione. Il titolo apre la chat. Un’attività completata resta breve; il messaggio da cui deriva si trova in **Dettagli**.

Un’attività «In attesa di» include il link al tuo ultimo messaggio e a quello che aspetti, per esempio «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** sul computer, **+** sul telefono o `N`) crea un’attività per qualsiasi cosa. Crearla non invia nulla. Se non selezioni **Lavoro** o **Personale**, viene assegnata all’area giusta in base a chi e a cosa si riferisce. La tua Machine trova anche l’email a cui si riferisce, comprese quelle meno recenti.

Se chiudi il modulo prima di aggiungere l’attività, il testo e le opzioni scelti restano disponibili la volta successiva; i file no. **Scarta** nel messaggio li rimuove.

- **Scadenza**: scrivi un giorno o un orario, per esempio «domani», «ven prossimo», «3 nov», «14:00» o «tra 2 ore», anche nella tua lingua. L’icona del calendario mostra le opzioni rapide e **Scegli una data**.
- **Si ripete**: l’attività torna a intervalli regolari. Vedi [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende a cui si riferisce, fino a 5.
- Icona del messaggio: allega il messaggio a cui si riferisce, per esempio un’email, un messaggio Slack, Teams, WhatsApp, Telegram o qualsiasi altro messaggio presente nella tua Machine. Cerca per testo o mittente. Ogni risultato indica la fonte, chi l’ha inviato e quando.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file sul modulo. Sul telefono, l’icona della fotocamera accanto scatta una foto. Puoi aggiungere fino a 5 file, come nella chat (vedi [Aggiungere file](card-chat.md#add-files)). Tocca × per rimuovere un file.

I file restano nell’attività e la tua Machine li legge mentre ci lavora. Puoi creare un’attività anche solo con dei file: compila le informazioni a partire da un PDF o da un file di testo. Una foto viene mostrata come miniatura: toccala per visualizzarla a dimensione intera.
