---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per la tua conferma. Ecco cosa significano le varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 759b7f8b1a211129
---
La tua Machine legge tutte le novità e crea un’attività solo quando qualcosa richiede il tuo intervento. Un’attività per ogni questione, anche se riguarda più messaggi.

## Dove trovi le attività

La pagina **Attività** le raggruppa così:

- **Appena fatto**: in alto trovi un ultimo passaggio che hai confermato, per esempio l’invio di un modulo o la risoluzione di un problema, completato mentre non c’eri. Resta lì finché non tocchi **Ho capito**, per un giorno al massimo. Ti arriva anche una notifica sul telefono.
- **Per te**: tutto ciò che aspetta un tuo intervento, a partire da quello in scadenza entro domani. Ogni attività indica **Preparata** (una bozza o un risultato è pronto, e **Fallo** o **Invia** lo porta a termine), **Serve il tuo intervento** (prima serve una tua decisione o una risposta; se il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi fornire, come un prezzo, un dato o una scelta, sotto il titolo trovi una riga che spiega cosa serve), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per il briefing di una riunione o il riepilogo giornaliero, una riga che dice che devi solo leggerlo, senza fare altro (**Fatto** lo rimuove).
- **Più vecchie**: attività senza novità da una settimana, raccolte sotto un’intestazione ripiegata (vedi sotto).
- **In attesa di altri**: attività il cui prossimo passaggio spetta a qualcun altro, raccolte sotto un’intestazione ripiegata (vedi sotto).
- **Torna più tardi**: attività posticipate, messaggi che [partono più tardi](send-later.md) e attività senza risposta a **Serve ancora?** (vedi sotto).
- **Promesse**: ciò che hai promesso e ciò che gli altri ti hanno promesso. Vedi [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività completate, dalla più recente, con l’ora in cui sono state completate, per esempio «Fatto 5 minuti fa». Quelle che sembrano già completate sono contrassegnate come **Sembra fatto**.

Dopo l’invio, una breve nota indica dove è finita l’attività, per esempio «Inviata. Spostata tra le attività fatte.» oppure «Inviata. Spostata tra quelle da fare più tardi, fino a lunedì.» Se una risposta si limita a promettere di fare il lavoro, per esempio «Te lo invierò entro martedì», l’attività resta aperta: «Inviata. Attività lasciata aperta.» **Apri** ti porta all’attività. Puoi cercare un’attività per titolo o per destinatario, anche tra quelle da fare più tardi e tra quelle fatte.

In **Per te** trovi prima le attività scadute o in scadenza entro domani, poi le domande del tuo Fleet, i promemoria della bacheca e infine tutto il resto. All’interno di ogni gruppo, le più recenti vengono prima. Un’attività mantiene la sua posizione mentre la tua Machine la prepara e quando è completata: cambia solo il contrassegno. Negli altri gruppi aperti, trovi prima le attività scadute o in scadenza entro domani, poi le altre dalla più recente. Anche la barra laterale mantiene lo stesso ordine.

**Sembra fatto** significa che la tua Machine vede l’attività come completata, per esempio «PR #3451 unita», ma non è ancora stata chiusa. **Riapri** la rimette nell’elenco e la tua Machine impara dalla tua scelta. Queste attività non risultano mai in ritardo. Quando il contrassegno appare su un messaggio, l’attività si chiude da sola dopo un giorno e puoi usare **Annulla**. Altrimenti resta in attesa che tu selezioni **Segna come fatto**.

Anche un’attività che hai già gestito per conto tuo, per esempio rispondendo in Gmail o Slack, si chiude da sola. Una risposta che dice che è allegato un file, quando non lo è, non la chiude.

Se un messaggio arriva da un indirizzo che assomiglia a quello di una persona che conosci, per esempio sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo dice chiaramente: «Non è Sam Lee». La persona viene indicata con il suo indirizzo, mai con il nome usato nel messaggio. La tua Machine verifica il messaggio con la persona all’indirizzo che hai già, mai con chi l’ha scritto.

Se un’attività è ancora in attesa di qualcun altro, per esempio di una revisione o di una risposta, indica il passaggio con **In attesa di:**. Resta nel gruppo **In attesa di altri**, ripiegato sopra Torna più tardi, finché un nuovo messaggio non la riporta tra le attività aperte. Lo stesso vale dopo che hai fatto una domanda: l’attività torna la mattina prima della scadenza, alla scadenza se è più tardi nella stessa giornata, oppure la mattina successiva se la scadenza è passata. Indica anche chi deve ancora rispondere.

Se l’attività riguarda un risultato che deve fornire qualcun altro, per esempio un contratto firmato, in **Dettagli** trovi il campo **Fatto quando**. L’invio della tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non mostra il risultato. A quel punto si chiude da sola e mostra il risultato, con **Annulla**. Se il risultato non arriva entro il momento in cui dovresti sollecitare, l’attività torna con **Scrivi un breve sollecito** nella chat. Per cambiare cosa conta come completamento, scrivilo nella chat.

Prima di chiudere l’attività, la tua Machine confronta il risultato con quanto concordato nella conversazione, per esempio il prezzo, il testo o il link che hai inviato. La chiude solo se corrispondono e indica cosa ha controllato. Se qualcosa non corrisponde, non hanno aspettato la tua approvazione o la tua parte di uno scambio è ancora in sospeso, l’attività torna e spiega il motivo.

Se la risposta è già presente in un’altra attività, per esempio una risposta a un loro messaggio, si chiude invece l’attività in attesa e rimanda all’altra, con **Annulla**. In questo modo una risposta genera una sola attività.

Se il risultato deve comparire su una pagina web pubblica indicata nei messaggi, per esempio un articolo in cui comparirai, la tua Machine controlla la pagina quando arriva il momento di sollecitare. Se il risultato è presente e non c’era quando l’attività ha iniziato ad aspettarlo, la verifica è la stessa che precede la chiusura. La tua Machine legge soltanto la pagina, come farebbe qualsiasi visitatore, e non invia nulla.

Se il risultato non è sulla pagina e la scadenza non è ancora passata, la tua Machine la ricontrolla la mattina dopo la scadenza. Altrimenti l’attività torna come prima, con «Controllata» o «Impossibile aprirla» e la pagina nella chat.

Dopo una settimana senza novità, un’attività passa da Per te a **Più vecchie**, così al tuo rientro trovi prima quelle nuove. Per novità si intende un nuovo messaggio o qualcosa che hai fatto sull’attività, come scrivere nella chat, modificarla o posticiparla. Aprirla non conta.

Le attività urgenti, in scadenza a breve o con un invio in corso restano in Per te. **Scarta tutto** contrassegna come non necessarie tutte le attività in Più vecchie dopo una sola conferma, come fa **Non serve** per una singola attività, con **Annulla**. Se arriva una novità, l’attività torna in Per te.

Dopo una settimana senza che nessuno abbia toccato un’attività, la tua Machine ti chiede una volta: **Serve ancora?** **Non serve** la chiude, con **Annulla**. **Tieni** la lascia aperta e non te lo chiede più. Se non rispondi per un’altra settimana, l’attività si sposta in Torna più tardi e non viene più conteggiata sul badge dell’app o nel riepilogo del mattino. Aprirla, scrivere nella chat, modificarla, posticiparla o ricevere un nuovo messaggio la riporta tra le attività aperte.

Una volta alla settimana, un progetto rimasto fermo e senza attività aperte può generare un’attività con un prossimo passaggio specifico, fino a tre a settimana. Vedi [Progetti](projects.md).

Quando nulla richiede il tuo intervento, la tua Machine riposa e l’elenco resta vuoto. Mentre controlla, si riattiva e te lo segnala. Se un controllo non è riuscito o è in ritardo, una riga lo indica e mostra **Controlla ora**.

Le opzioni **Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. Il telefono e il computer mantengono la stessa scelta. Quando è selezionato Lavoro o Personale, **Mostra tutto** torna a tutte le attività. Un avviso sulla tua Machine, per esempio un componente che continua a riavviarsi, non è né di Lavoro né Personale e appare solo in Tutti.

La riga in cima all’elenco permette anche di passare direttamente all’altra vista: in **Solo personale**, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco mostra il riepilogo del mattino o della sera più recente e ciò che ha conteggiato, per esempio **Riepilogo di ieri sera** · 12 fatte, 3 aperte. Toccalo per rileggere il riepilogo, con **Copia** per incollarlo dove vuoi. Dopo che lo apri o tocchi la sua **×**, resta su tutti i tuoi dispositivi fino al riepilogo successivo.

Se non c’è un riepilogo recente, mostra **Oggi finora**: ciò che hai completato oggi e ciò che è ancora aperto, per Lavoro e Personale o solo per la vista selezionata.

Un’attività collegata a un progetto mostra il nome del progetto sotto il titolo. Toccalo per aprire il progetto. **Progetto** in **Dettagli** permette di cambiarlo o rimuoverlo. Vedi [le attività di un progetto](projects.md#a-project-s-to-dos).

**Area** in **Dettagli** sposta un’attività nell’altra area. Con essa si spostano anche le informazioni che può leggere e i messaggi che può inviare. **Annulla** nella nota la riporta indietro.

Se un’attività ha bisogno dell’altra area per proseguire e tutti i messaggi da cui proviene si trovano lì, si sposta da sola e continua. Altrimenti mostra **Sposta in Lavoro** e non viene spostata finché non lo tocchi. Un’attività che hai aggiunto senza scegliere Lavoro o Personale si sposta da sola appena trova l’area corretta. Fino ad allora non indica né Lavoro né Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui proviene. Se ha bisogno di altri messaggi dell’altra area, te lo chiede con **Usa questa email per questa attività**. Una casella di lavoro che hai etichettato Personale viene considerata Personale. Le email relative alle altre tue aziende finiscono nelle attività di quelle aziende. Un’attività sulla tua vita privata, per esempio un messaggio di famiglia arrivato al tuo indirizzo di lavoro, è Personale fin dall’inizio.

Il lavoro che ti arriva su un account personale, per esempio un cliente su WhatsApp, un ordine nella casella personale o una [promessa](promises.md) di lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato a un’area resta sempre dove l’hai messa. Lavoro o Personale determinano dove appare un’attività e con chi viene condivisa, mai dove risponde: la risposta va sempre nella conversazione d’origine, anche dopo uno spostamento, a meno che tu non scelga un altro modo.

Un’attività Personale di questo tipo risponde comunque dall’indirizzo di lavoro a cui è arrivata l’email e non appare mai in un Fleet di lavoro o nel Graph del team.

Se ci sono almeno due attività in attesa, **Scorri** nell’intestazione di Per te ti permette di esaminarle una alla volta nell’ordine dell’elenco, con ogni bozza per intero e le opzioni **Invia** o **Fallo**, **Chiedi modifiche**, **Fatto**, **Posticipa** e **Salta**.

Fatto la segna come completata e passa alla successiva, con Annulla. Sul computer, Invio invia ciò che è sullo schermo, `C` chiede modifiche, `D` la segna come completata, `S` la posticipa, `→` la salta ed Esc interrompe la sequenza. L’intestazione indica quanto tempo ci vorrà al tuo ritmo, per esempio «circa 2 min».

**Chiedi modifiche** apre una casella al posto dei pulsanti. Ctrl+Invio (⌘Invio su Mac) invia il testo che hai scritto, mentre Esc torna all’attività. L’attività mostra **Riscrittura…** insieme alle tue parole, e Invio passa alla successiva mentre la bozza viene riscritta. Quando la nuova bozza è pronta, torna alla fine della sequenza con l’etichetta **Nuova bozza**.

Anche un’attività che ti fa una domanda viene inclusa: **Rispondi** invia la tua risposta. Le attività ancora in preparazione si aggiungono appena sono pronte. Alla fine, il riepilogo conta ciò che è stato inviato o chiuso e ciò che è ancora in preparazione.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. I nuovi messaggi di WhatsApp, Telegram e Signal arrivano entro circa 15 secondi. Controlla i nuovi messaggi quando ne sono in attesa 40 oppure quando il messaggio più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, da 00:00 a 06:30, i controlli si fermano: i nuovi messaggi vengono comunque letti e conservati, poi controllati tutti insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Controlli, sotto Connessioni, trovi «In pausa per la notte, ripresa alle 06:30». Se di notte fai clic, scrivi o scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono normalmente finché non resti lontano per un’ora. **Controlla ora** avvia sempre subito un controllo.

**Controlla ora** legge subito tutte le fonti. Se non hai attività aperte, tocca la riga della tua Machine per vederla insieme a **Dettagli**, che apre Controlli in Connessioni. Se hai attività aperte, la trovi in cima alla pagina sul computer. Una breve riga appare solo durante un controllo o quando uno non è riuscito o è in ritardo. Puoi anche chiedere in chat.

LinkedIn, X e Salesflare seguono i propri tempi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, sopra le attività trovi una riga con i risultati di tutte le fonti lette, per esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» oppure «· 2 nuove attività». La riga riguarda solo quel controllo: le attività già nell’elenco restano in attesa come prima. Se una nuova attività viene rimandata a un momento più opportuno, per esempio al riepilogo del mattino, la riga indica fino a quando: «1 attività rimandata a domani alle 08:30».

Tocca la riga per vedere ogni conversazione email, chat e notifica, con l’icona della fonte: chi ha scritto, l’oggetto o le prime parole, e la nuova attività oppure il motivo per cui non serviva farne una, per esempio «Solo in Cc, risponde un collega» o «Riunione già fissata per giovedì». Se il controllo ha fornito solo un motivo generico, la conversazione non ne mostra uno. Tocca una conversazione per leggerla insieme ai messaggi che la circondano.

Vengono mostrate le prime 10 conversazioni. Tocca sotto per vedere le altre. Un numero dopo un nome, per esempio (3), indica quanti nuovi messaggi ci sono in quella chat. Una notifica Android per un messaggio già nell’elenco appare una sola volta. La riga resta visibile per 12 ore dopo il controllo.

Vengono conteggiate solo le email indirizzate a te. Le tue risposte vengono lette per fornire contesto e tenere traccia delle promesse, ma non sono nuove email. Le email della tua Machine, come il riepilogo del mattino o una notifica di correzione, non vengono mai lette né elencate. Le email sulla fatturazione, sulla prova o su un invito vengono lette normalmente.

## I pulsanti

Un’attività mostra il prossimo passaggio, per esempio **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Vedi [Fallo](do-it.md) e [Posticipa](snooze.md).

**Chiedi modifiche** indica cosa cambiare: come svolgere l’attività oppure, quando una bozza è pronta, cosa modificare al suo interno. Se lasci il testo a metà, lo ritrovi quando torni; **Annulla** lo elimina.

**Segna come fatto** indica che l’attività è stata gestita. Sul computer compare accanto agli altri pulsanti quando c’è spazio sulla stessa riga. Sul telefono è visibile nelle attività pronte senza bozza o in quelle che ti chiedono qualcosa; altrimenti si trova in cima al menu **…**. L’attività scompare subito dall’elenco e nel messaggio trovi **Annulla**. Scorri il messaggio per rimuoverlo oppure trascinalo fuori con il mouse per chiuderlo prima. La modifica viene mantenuta.

Hai gestito l’attività altrove, per esempio rispondendo in Gmail o Slack o partecipando a una riunione? Per un giorno dopo **Segna come fatto**, la tua Machine collega all’attività ciò che hai fatto altrove: la tua email o il tuo messaggio in chat alle persone coinvolte, oppure una riunione a cui hai partecipato con loro, sugli account dell’area Lavoro o Personale dell’attività. Non appare nell’attività. Fa parte della tua [esportazione dei dati](knowledge-export.md). **Annulla** o **Riapri** lo rimuove.

Per completare l’attività in un altro modo, scrivilo nella sua **Chat**. La risposta indica solo cosa è cambiato, per esempio il rinvio e fino a quando. Se non è stato possibile modificare qualcosa, come una scadenza, te lo dice.

Nel menu **…**:

- **Passa…**: assegnala a un collega, a [Claude Code o Codex](hand-to-agent.md), oppure [chiedi a qualcuno di rivederla](ask-to-review.md).
- **Ripeti…**: [ricompare secondo una frequenza](recurring.md). 
- **Non serve**: l’attività scompare. Puoi anche indicare il motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine impara dalla tua scelta.

Tocca il titolo o **Nome** in **Dettagli** per rinominare l’attività, oppure chiedilo nella chat, per esempio «Rinominala …». Il titolo che scegli resta invariato.

**Riapri** riporta un’attività chiusa tra quelle aperte. Può anche riaprire da sola quando succede qualcosa di nuovo, per esempio quando arriva un nuovo messaggio da quella persona, ma non dopo una tua risposta. In quel caso mostra quando è tornata e viene ordinata come nuova. La chat continua da dove era rimasta, anche dopo settimane.

Una fattura che devi pagare di persona, da qualunque paese, diventa un’attività con l’importo, la scadenza e i dettagli di pagamento indicati nella fattura. Non succede per quelle pagate automaticamente, per esempio con un addebito diretto o una carta registrata. Quando un’email successiva conferma il pagamento, per esempio con un messaggio del mittente che dice di averlo ricevuto, l’attività si chiude da sola. **Annulla** la riapre per un giorno.

Un’attività che serve solo fino a un momento preciso, per esempio una conferma da inviare prima di una riunione, si chiude da sola dopo quel momento. Passa a **Fatte / scartate** con la dicitura «Non serve più». **Annulla** la riapre per un giorno.

Prima che un messaggio o un passaggio a qualcun altro risultino pronti, la tua Machine controlla le chat recenti con le persone coinvolte, comprese quelle di gruppo, e aspetta che Slack le legga. Se un messaggio successivo mostra che l’attività è già stata completata, per esempio perché è stata fatta una richiesta e la risposta è stata sì, l’attività si chiude da sola. **Annulla** la riapre per un giorno.

Se qualcun altro scrive nella stessa conversazione dopo che è stata preparata la bozza, **Invia** la mette in attesa: «Non inviata: nuovo messaggio nella conversazione». L’attività mostra quel messaggio con **Leggila** e **Rifai per questo messaggio**. Premi di nuovo **Invia** per mandare la bozza così com’è.

Se un messaggio più recente cambia i piani, per esempio una festa si sposta in un’altra sede o una prenotazione viene annullata, The Machine aggiorna da sola le attività. Quelle ancora utili seguono i nuovi piani. Quelle che non richiedono più azioni passano a **Fatte / scartate** con la dicitura «Non serve», la chat spiega il motivo dopo «Aggiornamento:» e **Annulla** le riapre per un giorno.

Per le prime attività, un breve suggerimento mostra le azioni principali: **Chiedi modifiche** e **Non serve**, e ricorda che non viene inviato nulla finché non premi **Invia**. Il suggerimento scompare definitivamente dopo che usi il relativo pulsante o premi ×.

Il primo giorno, in cima alla pagina Attività trovi un saluto e il nome di chi aspetta da più tempo una tua risposta. La bozza per quella risposta viene preparata per prima, così è pronta quando arrivi.

Ogni attività inizia con il titolo. La riga sotto indica le persone coinvolte, l’organizzazione se pertinente e non solo perché una persona ci lavora, il progetto, Lavoro o Personale e quando è arrivata. Tocca un nome per aprire la relativa pagina in Graph.

Se Graph ha una foto o un logo, il nome della persona o dell’organizzazione li mostra; altrimenti mostra le iniziali. Se un logo non si leggerebbe a quelle dimensioni, per esempio perché è bianco su sfondo trasparente o è una scritta molto larga, al suo posto vengono mostrate le iniziali.

A volte una riga discreta indica cosa non si sa, per esempio «Ultimo contatto 12 giorni fa via email, nessuna novità». Appare quando l’ultimo messaggio con quella persona è vecchio o senza risposta, e indica i canali non collegati, come WhatsApp. La tua Machine dice ciò che non sa invece di tirare a indovinare.

Se viene indicato un canale non collegato, **Collega** accanto al suo nome apre la relativa connessione.

Il titolo indica cosa bisogna fare e cambia solo se cambia l’attività. Un’attività completata mantiene il titolo e mostra sotto come si è conclusa, per esempio «Fatto: Sam ha firmato martedì».

Sopra la bozza, una riga in colore tenue indica il messaggio da cui proviene e mostra il logo del servizio. Toccalo per aprire la conversazione nella stessa finestra della Posta in arrivo: una chat che puoi continuare direttamente, con la casella di testo, oppure un’email che si apre nella conversazione con **Rispondi** sotto. La bozza mostra il logo della destinazione, così capisci subito se è una risposta Slack o un’email.

Se la bozza si basa su un contributo ricevuto altrove, per esempio un suggerimento di un collega su Slack, una riga lo indica, per esempio «Basata sul messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. Scompare quando un aggiornamento sostituisce la bozza.

Una chat (Slack, WhatsApp, Telegram, Intercom…) mostra una sola conversazione, dalla più vecchia: i messaggi precedenti a quello a cui si riferisce l’attività e le risposte successive. In WhatsApp, Telegram o Signal, i tuoi messaggi sono a destra, come nell’app.

I messaggi dell’attività sono contrassegnati come «Questa attività» e si aprono nella vista, in una chat o in una conversazione email. **Mostra messaggi precedenti**, o scorrendo verso l’alto, aggiunge i messaggi più vecchi. In un’email, il resto della conversazione è raccolto sopra e sotto il messaggio. **Torna all’attività** nel menu **⋮** chiude la conversazione e mostra l’attività.

In un’email di solo testo, i messaggi precedenti citati sono raccolti dietro **•••**, come in Gmail. Toccalo per vederli. Link e indirizzi appaiono come link, mai come testo semplice `<mailto:…>`.

Un messaggio si apre allo stesso modo dalla ricerca, da Graph, dalle risposte di Ask o dall’ultimo controllo. È contrassegnato come «Questo messaggio» oppure «Nuovi messaggi».

**Apri in Gmail**, nel menu **⋮** in alto a destra, apre l’email nell’account Gmail a cui è arrivata. Su Android la apre nell’app Gmail, se è installata.

I **Dettagli** di un’email mostrano solo le informazioni che non compaiono nell’intestazione, come gli indirizzi Cc completi, Bcc o un indirizzo di risposta diverso. Se non c’è altro da aggiungere, non vengono mostrati.

Una risposta in una conversazione Slack mostra anche i messaggi precedenti all’inizio della conversazione. **Apri in Slack**, o l’app del messaggio, si trova nel menu **⋮**.

**Dettagli** mostra il nome, il progetto, l’area (tocca una voce per modificarla), l’ultima nota e il risultato di un agente di programmazione. Il titolo apre la chat. Un’attività completata resta breve; il messaggio da cui proviene si trova in **Dettagli**.

Un’attività «In attesa di» collega il tuo ultimo messaggio alla persona da cui aspetti una risposta, per esempio «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** sul computer, **+** sul telefono o `N`) crea un’attività per qualsiasi cosa. Crearla non invia nulla. Se non selezioni **Lavoro** o **Personale**, viene assegnata all’area giusta in base alle persone coinvolte e all’argomento. Trova anche l’email a cui dà seguito, comprese quelle meno recenti.

Se chiudi la finestra prima di aggiungere l’attività, ritrovi il testo e le scelte la volta successiva, ma non i file. **Scarta** nel messaggio li rimuove.

- **Scadenza**: inserisci un giorno o un orario, per esempio «domani», «ven prossimo», «3 nov», «14:00» o «tra 2 ore», anche nella tua lingua. L’icona del calendario mostra le opzioni rapide e **Scegli una data**.
- **Si ripete**: l’attività ricompare secondo una frequenza. Vedi [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende coinvolte, fino a 5.
- Icona del messaggio: allega il messaggio a cui si riferisce, per esempio un’email, un messaggio Slack, Teams, WhatsApp, Telegram o un altro messaggio disponibile su The Machine. Cerca per testo o mittente. Ogni risultato mostra la fonte, il mittente e la data.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file sul modulo. Sul telefono, la fotocamera accanto scatta una foto. Puoi allegare fino a 5 file, come nella chat (vedi [Aggiungi file](card-chat.md#add-files)). × rimuove un file.

I file restano allegati all’attività e la tua Machine li legge mentre ci lavora. Bastano anche i file: la tua Machine crea l’attività a partire da un PDF o da un file di testo. Una foto appare come una piccola immagine: toccala per vederla a grandezza naturale.
