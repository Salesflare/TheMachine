---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per il tuo sì. Ecco cosa significano le varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: a73eddb3a3be4e59
---
La tua Machine legge tutto ciò che arriva di nuovo e crea un’attività solo quando qualcosa richiede il tuo intervento. Un’attività per ogni questione, indipendentemente dal numero di messaggi coinvolti.

Una chat a cui hai già risposto, una conversazione con l’assistenza gestita dal tuo team o una proposta che nessuno ha chiesto di solito non compare nell’elenco.

## Dove trovi le attività

La pagina **Attività** le raccoglie:

- **Appena fatto**: in alto, trovi un ultimo passaggio che hai confermato, come l’invio di un modulo o la risoluzione di un problema mentre eri via. Resta lì finché non tocchi **Ho capito**, per un massimo di un giorno, e ricevi una notifica anche sul telefono.
- **Per te**: tutto ciò che aspetta il tuo intervento, con prima le attività in scadenza entro domani. Ognuna indica **Preparata** (una bozza o un risultato è pronto e **Fallo** o **Invia** lo porta a termine), **Serve il tuo intervento** (prima serve una tua decisione o una risposta; se il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi fornire, come un prezzo, un dato o una scelta, sotto il titolo trovi una nota che lo spiega), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per un promemoria di riunione o il riepilogo giornaliero, una nota che indica che devi solo leggere, senza fare nulla (**Fatto** la rimuove).
- **Più vecchie**: attività raccolte in una sezione chiusa, senza novità da una settimana (vedi sotto).
- **In attesa di altri**: attività raccolte in una sezione chiusa, in cui il prossimo passo spetta a qualcun altro (vedi sotto).
- **Torna più tardi**: attività posticipate, messaggi che [arrivano più tardi](send-later.md) e attività senza risposta a **Serve ancora?** (vedi sotto).
- **Promesse**: le promesse che hai fatto e quelle che altri hanno fatto a te. Vedi [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività completate, dalla più recente, con l’ora in cui sono state completate, per esempio «Fatto 5 minuti fa». Le attività che sembrano già completate sono contrassegnate con **Sembra fatto**.

A volte un’attività preparata include una breve nota su una scelta fatta dalla tua Machine, per esempio perché ha scelto un orario diverso. Tocca la nota per leggere il messaggio precedente o vedere cosa ha imparato la tua Machine. I passaggi ordinari non hanno note. Usa le fonti dell’area a cui appartiene l’attività e non mostra quelle che hai mantenuto private.

Dopo l’invio, una breve nota indica dove è finita l’attività, per esempio «Inviata. Spostata in Fatte» o «Inviata. Spostata in Torna più tardi fino a lunedì». Se la risposta si limita a promettere che il lavoro sarà fatto, per esempio «Te lo mando entro martedì», l’attività resta aperta: «Inviata. Lasciata aperta». **Apri** ti porta all’attività. La ricerca trova le attività in base al titolo o al destinatario, anche in Torna più tardi e Fatte.

**Per te** mostra prima ciò che è scaduto o in scadenza entro domani, poi le domande del tuo Fleet, i promemoria di una bacheca e infine il resto. All’interno di ogni gruppo, le attività più recenti vengono prima. Un’attività mantiene la sua posizione mentre la tua Machine la prepara e quando è completata: cambia solo il contrassegno. Negli altri gruppi aperti, le attività scadute o in scadenza entro domani vengono prima, poi le altre in ordine dalla più recente. La barra laterale mantiene lo stesso ordine.

Subito dopo le attività in scadenza a breve compaiono quelle più importanti. Quelle che stanno perdendo rilevanza sono in fondo. La tua Machine valuta ciò che già sa: quanto è importante, se hai fatto una promessa, se c’è una scadenza questa settimana, quanto sei in contatto con le persone e se aspettare peggiora le cose o le rende meno rilevanti. Non devi configurare nulla e non ci sono costi aggiuntivi per l’IA.

Se hai attivato gli [obiettivi](dashboard.md), un’attività che contribuisce a uno dei tuoi obiettivi viene mostrata prima delle altre non in scadenza a breve, con **Contribuisce a:** e il nome dell’obiettivo sotto.

**Sembra fatto** significa che la tua Machine ha trovato un indizio che il lavoro è terminato. Finché l’attività è aperta, **Riapri** la rimette nell’elenco e la tua Machine impara da questa scelta. Queste attività non risultano mai in ritardo. Quando un messaggio mostra che il lavoro è terminato, l’attività si chiude automaticamente dopo un giorno e puoi usare **Annulla**. Altrimenti resta in attesa di **Segna come fatto**.

Se un messaggio mostra che il lavoro era terminato prima della prima notifica programmata, l’attività si chiude con **Annulla** e la notifica viene annullata.

Un’attività che richiede solo una risposta si chiude automaticamente quando la tua Machine legge la risposta che hai inviato, per esempio in Gmail o Slack. Una sola emoji o una risposta che dice che è allegato un file quando non lo è non la chiude.

Se un messaggio proviene da un indirizzo che assomiglia soltanto a quello di una persona che conosci, per esempio sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo dice chiaramente: «Non è Sam Lee». Mostra la persona con il suo indirizzo, mai con il nome che ha usato. La tua Machine verifica il messaggio con la persona all’indirizzo che hai già, mai con chi l’ha scritto.

Un’attività ancora in attesa di qualcun altro, per esempio una revisione o una risposta, indica **In attesa di:** e il passaggio. Si trova in **In attesa di altri**, in una sezione chiusa sopra Torna più tardi, finché un nuovo messaggio non la riporta nell’elenco.

Lo stesso succede dopo che hai risposto con una domanda: l’attività ricompare la mattina prima della scadenza, alla scadenza se è più tardi oggi, oppure la mattina successiva se la scadenza è passata. Indica chi sta ancora aspettando e il pulsante è **Scrivi una Sollecita**, una breve bozza da controllare e inviare. Il riepilogo precedente si trova in **Dettagli**.

Se l’attività riguarda un risultato che deve fornire qualcun altro, per esempio un contratto firmato, **Dettagli** lo mostra in **Fatto quando**. Inviare la tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non mostra il risultato, poi si chiude automaticamente con il risultato e **Annulla**. Se non arriva nulla entro il momento in cui è il caso di sollecitare, ricompare con **Scrivi una Sollecita**. Per cambiare cosa conta come completamento, scrivilo nella chat.

Prima di chiuderla, la tua Machine confronta il risultato con quanto concordato nella conversazione, per esempio il prezzo, il testo o il link che hai inviato. La chiude solo se corrispondono e indica cosa ha controllato. Se qualcosa è diverso, se hanno saltato la tua approvazione o se la tua parte di uno scambio è ancora in sospeso, l’attività ricompare e spiega il motivo.

Se la risposta è già presente in un’altra attività, per esempio una risposta a loro, si chiude invece l’attività in attesa e rimanda a quella con la risposta, con **Annulla**. Così una risposta corrisponde a una sola attività.

Se il risultato sarà visibile su una pagina web pubblica citata nei messaggi, per esempio un articolo in cui comparirà il tuo nome, la tua Machine leggerà la pagina quando sarà il momento di sollecitare. Se la pagina mostra il risultato e non lo mostrava quando l’attività è entrata in attesa, lo verifica allo stesso modo prima di chiuderla. La legge soltanto, come farebbe un visitatore, e non invia mai nulla.

Se la pagina non mostra il risultato e la scadenza non è ancora passata, la tua Machine la legge di nuovo la mattina dopo la scadenza. Altrimenti l’attività ricompare come prima, con «Controllata» o «Impossibile aprire» e la pagina nella chat.

Dopo una settimana senza novità, un’attività passa da Per te a **Più vecchie**, così dopo qualche giorno di assenza trovi prima quelle nuove. Non ci sono novità quando non arrivano nuovi messaggi e tu non fai nulla sull’attività, per esempio non scrivi in chat, non la modifichi e non la posticipi. Aprirla e basta non conta.

Le attività urgenti, in scadenza a breve o con un invio in corso restano in Per te. Lo stesso vale per quelle importanti, che peggiorano con l’attesa, per cui hai fatto una promessa o che contribuiscono a un obiettivo, a meno che non stiano perdendo rilevanza. **Scarta tutto** contrassegna come non necessarie, dopo una sola conferma, tutte le attività in Più vecchie. Puoi farlo anche una alla volta con **Non serve**. In entrambi i casi puoi usare **Annulla**. Se arriva una novità, l’attività torna in Per te.

Dopo una settimana senza che nessuno abbia interagito con un’attività, compare una volta la domanda **Serve ancora?**. **Non serve** la chiude, con **Annulla**. **Tieni** la mantiene e non verrà più chiesto. Se non rispondi per un’altra settimana, l’attività passa nella sezione chiusa Torna più tardi e il numero sull’icona dell’app e sul riepilogo del mattino non la include più. Aprirla, scrivere un messaggio in chat, modificarla, posticiparla o ricevere un nuovo messaggio la fa ricomparire.

Una volta alla settimana, un progetto rimasto inattivo e senza attività aperte può ricevere un’attività con un prossimo passo specifico, fino a tre a settimana. Vedi [Progetti](projects.md).

Quando nulla richiede il tuo intervento, la tua Machine si riposa e l’elenco resta vuoto. Mentre controlla, si riattiva e te lo comunica. Se un controllo non è riuscito o è in ritardo, lo indica e mostra **Controlla ora**.

Le opzioni **Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo un tipo. Sul telefono e sul computer viene applicata la stessa scelta. Se hai selezionato Lavoro o Personale, **Mostra tutto** torna alla visualizzazione completa. Un avviso relativo alla tua Machine, per esempio il riavvio continuo di un componente, non è né Lavoro né Personale e compare solo in Tutti.

La barra in cima all’elenco permette anche di passare direttamente all’altra visualizzazione: quando è selezionato **Solo personale**, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco mostra il nome dell’ultimo riepilogo del mattino o della sera e cosa include, per esempio **Riepilogo di ieri sera** · 12 completate, 3 aperte. Tocca la riga per rileggere il riepilogo e usare **Copia** per incollarlo dove vuoi. Dopo averlo aperto o aver toccato la sua **×**, resta visibile su tutti i tuoi dispositivi fino al riepilogo successivo.

Quando in cima all’elenco si accumulano più di tre elementi extra, per esempio il riepilogo, i passaggi di configurazione, un traguardo, un’offerta o Appena fatto, vengono raccolti in una riga con i rispettivi nomi, a partire da quello che richiede più attenzione. Tocca un nome per aprire l’elemento oppure **Tutti** con il numero per mostrarli tutti, compresi quelli il cui nome non è visibile. Tre elementi o meno vengono mostrati direttamente. I limiti di utilizzo, **Serve il tuo intervento** e gli altri avvisi non vengono mai raccolti.

Se non c’è un riepilogo recente, compare **Oggi finora**: cosa è stato fatto oggi e cosa è ancora aperto, per Lavoro e Personale oppure solo per l’area selezionata.

Un’attività collegata a un progetto mostra il nome del progetto sotto il titolo. Toccalo per aprire il progetto. **Progetto** in **Dettagli** permette di cambiarlo o rimuoverlo. Vedi [Le attività di un progetto](projects.md#a-project-s-to-dos).

**Area** in **Dettagli** sposta un’attività nell’altra area. L’accesso ai contenuti che può leggere e da cui può inviare si sposta insieme. **Annulla** sulla nota la riporta dov’era.

Se per proseguire un’attività ha bisogno dell’altra area e tutti i messaggi da cui proviene si trovano lì, si sposta e continua automaticamente. Altrimenti mostra **Sposta in Lavoro** e non si sposta finché non lo tocchi. Un’attività che hai aggiunto senza scegliere Lavoro o Personale si sposta automaticamente nell’area corretta non appena la individua. Nel frattempo non indica né Lavoro né Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui proviene. Se per proseguire ha bisogno di altri messaggi dell’altra area, chiede con **Usa questa email per questa attività**. Una casella di lavoro che hai contrassegnato come Personale conta come Personale. La posta relativa a un’altra delle tue aziende va nelle attività di quell’azienda. Un’attività sulla tua vita privata, come un messaggio di famiglia al tuo indirizzo di lavoro, è Personale fin dall’inizio.

Il lavoro che ti arriva su un account personale, per esempio un cliente su WhatsApp, un ordine nella tua casella personale o una [promessa](promises.md) di lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato tu resta sempre dov’è. Lavoro o Personale stabilisce dove compare un’attività e con chi è condivisa, ma non dove risponde: la risposta viene sempre inviata nella conversazione originale, anche dopo uno spostamento, a meno che tu non scelga un altro modo.

Un’attività Personale di questo tipo risponde comunque dall’indirizzo di lavoro a cui è arrivata l’email e non compare mai in un Fleet di lavoro o nel Graph del team.

Se hai due o più attività in attesa, **Scorri** nell’intestazione di Per te le mostra una alla volta, nell’ordine dell’elenco. Ogni bozza viene visualizzata per intero, con **Invia** o **Fallo**, **Chiedi modifiche**, **Fatto**, **Posticipa**, **Non serve** e **Salta**. Sul telefono, Posticipa e Non serve si trovano sotto **⋯**.

Fatto e Non serve chiudono l’attività e passano alla successiva, con Annulla. Su un computer, `O` la avvia, Invio invia ciò che è sullo schermo, `C` chiede modifiche, `D` la segna come completata, `S` la posticipa, `N` la segna come non necessaria, `→` la salta, `←` torna a un’attività saltata, `Z` annulla e Esc interrompe. Ogni pulsante mostra il tasto corrispondente. Il pulsante indica quanto tempo richiedono le attività al tuo ritmo, per esempio «2 min». Non viene inviato nulla finché non lo approvi.

**Chiedi modifiche** apre una casella al posto dei pulsanti. Ctrl+Invio (⌘Invio su Mac) invia il testo che hai scritto e Esc torna all’attività. A questo punto l’attività mostra **Riscrittura…** con le tue parole e Invio passa alla successiva mentre la bozza viene riscritta. Quando la nuova bozza è pronta, ricompare in fondo alla sessione con l’etichetta **Nuova bozza**.

Se sotto la casella viene suggerita una modifica, toccala per richiederla subito.

Anche un’attività che ti fa una domanda entra nella sessione: **Rispondi** invia la tua risposta. Le attività ancora in preparazione si aggiungono quando sono pronte. Alla fine, il riepilogo indica cosa è stato inviato o chiuso e cosa è ancora in preparazione.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. I nuovi messaggi su WhatsApp, Telegram e Signal arrivano in circa 15 secondi. Controlla i nuovi messaggi una volta che ne sono in attesa 40 o quando il messaggio più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, dalle 00:00 alle 06:30, i controlli sono in pausa: i nuovi messaggi vengono comunque letti e conservati, poi controllati insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Connessioni, sotto Controlli, compare «In pausa per la notte, recupero alle 06:30». Se di notte fai clic, scrivi o scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono normalmente finché non resti inattivo per un’ora. **Controlla ora** avvia sempre un controllo immediato.

**Controlla ora** legge subito tutte le fonti. Se non ci sono attività aperte, tocca la riga della tua Machine per visualizzare **Dettagli**, che apre Controlli in Connessioni. Se ci sono attività aperte, tocca **Controllata alle 10:03** in alto: vedrai cosa ha letto l’ultimo controllo e cosa ne è risultato, con **Controlla ora**. In quella posizione viene indicato anche quando un controllo è in corso, non è riuscito o è in ritardo. Puoi anche chiederlo in chat.

LinkedIn, X e Salesflare seguono i propri tempi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, sopra le attività compare una riga con il risultato di tutte le fonti lette, per esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» oppure «· 2 nuove attività». La riga riguarda solo quel controllo: le attività già presenti nell’elenco restano invariate. Se una nuova attività viene tenuta in attesa di un momento migliore, per esempio il riepilogo del mattino, la riga indica fino a quando: «1 attività in attesa fino a domani alle 08:30».

Tocca la riga per vedere ogni conversazione email, chat e notifica con l’icona della fonte: chi ha scritto, l’oggetto o le prime parole, e la nuova attività o il motivo per cui non ne serviva una, per esempio «Solo in Cc, risponde un collega» o «Riunione già fissata per giovedì». Se il controllo ha restituito solo un motivo generico, la conversazione non ne mostra uno specifico. Tocca un elemento per leggerlo e vedere il contesto.

Vengono mostrati i primi 10 elementi. Tocca sotto per vedere gli altri. Un numero accanto a un nome, per esempio (3), indica quanti nuovi messaggi ci sono in quella chat. Una notifica Android relativa a un messaggio già nell’elenco viene mostrata una sola volta. La riga resta visibile per 12 ore dopo il controllo.

Vengono conteggiate solo le email che hai ricevuto. Le tue risposte vengono lette per capire il contesto e le promesse, ma non sono nuove email. Le email inviate dalla tua Machine, come il riepilogo del mattino o un avviso di correzione, non vengono mai lette né elencate. Le email su fatturazione, periodo di prova o inviti vengono lette normalmente.

## I pulsanti

Un’attività mostra il prossimo passaggio, per esempio **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Vedi [Fallo](do-it.md) e [Posticipa](snooze.md).

In **Rivedi e invia**, la riga **A** mostra a chi viene inviato un messaggio in chat. Se si tratta di un gruppo, lo indica per primo, con nome e numero di persone, per esempio «Gruppo WhatsApp · Team · 5 persone». In un thread Slack in un canale, sotto **Dove** compare il canale. In una chat privata, compare la persona.

Quando un’attività è collegata a una conversazione email nella [Posta in arrivo](inbox.md), segnare come completata l’ultima attività aperta segna come completata anche la conversazione. Riaprendo l’attività, la conversazione torna nella posta in arrivo. Una chat resta nella posta in arrivo finché non la segni come completata. Posticipare un’attività non posticipa mai la conversazione.

**Chiedi modifiche** indica cosa vuoi cambiare: come svolgere l’attività oppure, se una bozza è già pronta, cosa cambiare al suo interno. Se lasci il testo a metà, lo ritroverai quando torni. **Annulla** lo elimina.

Dopo **Salva modifiche**, l’attività resta dov’è e la bozza attuale rimane visibile, sbiadita e aperta così com’era. La richiesta compare sotto **Applico la modifica…**, nel punto in cui l’hai scritta. **Invia** ricompare con la nuova bozza, che sostituisce quella precedente. Se la modifica non riesce, la vecchia bozza resta e viene mostrato un breve motivo.

Una bozza preparata può mostrare **Altro approccio** sotto di sé. Aprilo per leggere la seconda bozza oppure tieni la prima. Vedi [Fallo](do-it.md) per sapere come usare la seconda bozza o chiedere una modifica.

**Segna come fatto** indica che l’attività è stata gestita. Sul computer compare insieme agli altri pulsanti quando c’è spazio su una riga. Sul telefono resta in vista per un’attività pronta senza bozza o che ti fa una domanda; altrimenti si trova in cima a **…**. L’attività scompare subito dall’elenco e nel messaggio compare **Annulla**. Scorri il messaggio per chiuderlo prima oppure trascinalo fuori con il mouse. La modifica resta salvata.

Hai svolto l’attività altrove, per esempio rispondendo in Gmail o Slack o partecipando a una riunione? Per un giorno dopo **Segna come fatto**, la tua Machine collega all’attività quello che hai fatto altrove: una tua email o un messaggio in chat alle persone coinvolte oppure una riunione a cui hai partecipato con loro, negli account dell’area Lavoro o Personale. Non compare nell’attività. Fa parte della tua [esportazione dei dati](knowledge-export.md). **Annulla** o **Riapri** la rimuove.

Per farla completare in un altro modo, scrivilo nella **Chat** dell’attività. La risposta indica solo cosa è cambiato, per esempio il rinvio e fino a quando. Se non è stato possibile modificare qualcosa, per esempio la data di scadenza, te lo dice.

Nel menu **…**:

- **Passa…**: assegnala a un collega, a [Claude Code o Codex](hand-to-agent.md), oppure [chiedi una revisione](ask-to-review.md).
- **Ripeti…**: [ricompare a intervalli regolari](recurring.md).
- **Non serve**: la rimuove. Se vuoi, indica il motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine impara dalla scelta.

Tocca il titolo o **Nome** in **Dettagli** per rinominarla, oppure chiedilo nella chat, per esempio «Rinominala …». Il titolo che scegli resta invariato.

**Riapri** riporta nell’elenco un’attività chiusa. Ricompare automaticamente anche quando succede qualcosa di nuovo, per esempio quando arriva un nuovo messaggio da loro, ma non dopo una tua risposta. In quel caso mostra quando è ricomparsa e viene ordinata come nuova. La chat riprende da dove si era interrotta, anche dopo settimane.

Una fattura che devi pagare tu, da qualsiasi paese, diventa un’attività con l’importo, la data di scadenza e i dati di pagamento indicati nella fattura. Le fatture pagate automaticamente, per esempio con addebito diretto o carta registrata, non diventano attività. Se un’email successiva mostra che è stata pagata, per esempio una conferma del mittente, l’attività si chiude automaticamente. **Annulla** la riporta indietro per un giorno.

Un’attività che serve solo fino a un determinato momento, per esempio una conferma prima di una riunione, si chiude automaticamente dopo quell’ora. Passa in **Fatte / scartate** con l’indicazione «Non serve più». **Annulla** la riporta indietro per un giorno.

Prima che un messaggio o un passaggio di consegne per qualcun altro risulti pronto, la tua Machine controlla le chat recenti con le persone coinvolte, comprese le chat di gruppo, e aspetta che Slack le legga. Se un messaggio successivo mostra che l’attività è già stata completata, per esempio perché qualcuno ha ricevuto una richiesta e ha risposto di sì, si chiude automaticamente. **Annulla** la riporta indietro per un giorno.

Se qualcuno scrive nella stessa conversazione dopo la creazione della bozza, **Invia** la mette in pausa: «Non inviata: nuovo messaggio nella conversazione». L’attività mostra il messaggio con **Leggila** e **Rifai per questo messaggio**. Premi di nuovo **Invia** per inviare la bozza così com’è.

Quando un messaggio più recente cambia i piani, per esempio una festa si sposta in un’altra sede o una prenotazione viene annullata, The Machine aggiorna direttamente le attività. Se è ancora necessaria, segue i nuovi piani. Se non c’è più nulla da fare, passa in **Fatte / scartate** con l’indicazione «Non serve», la chat mostra «Aggiornamento:» e il motivo, e **Annulla** la riporta indietro per un giorno.

Le prime attività includono un breve suggerimento sulle azioni principali: **Chiedi modifiche** e **Non serve**, e sul fatto che non viene inviato nulla finché non premi **Invia**. Il suggerimento scompare definitivamente dopo aver usato il pulsante o premuto ×.

Il primo giorno, in cima alla pagina Attività trovi un saluto e il nome della persona che aspetta da più tempo una tua risposta. La risposta viene preparata per prima, così è pronta quando arrivi.

Ogni attività inizia con il titolo. La riga sotto indica a chi si riferisce, l’organizzazione se pertinente, mai solo perché qualcuno ci lavora, il progetto, Lavoro o Personale e quando è arrivata. Tocca un nome per aprire la relativa pagina nel Graph.

Quando il Graph ha una foto o un logo, mostra quello accanto al nome e all’organizzazione; altrimenti mostra le iniziali. Se un logo non si legge bene in piccolo, per esempio perché è bianco su uno sfondo trasparente o è una scritta larga, viene mostrata anche l’iniziale.

A volte una riga discreta indica cosa non si sa, per esempio «Ultimo contatto 12 giorni fa via email, poi più nulla». Compare quando l’ultimo contatto è vecchio o senza risposta e segnala i canali non collegati, per esempio WhatsApp. La tua Machine dice ciò che non sa invece di fare supposizioni.

Quando viene indicato un canale non collegato, tocca **Connetti** accanto al suo nome per collegarlo.

Il titolo indica cosa bisogna fare e cambia solo se cambia l’attività. Un’attività completata mantiene il titolo e mostra sotto come si è conclusa, per esempio «Fatto: Sam l’ha firmato martedì».

Sopra la bozza, una riga chiara indica il messaggio da cui proviene e mostra il logo del servizio. Toccalo per aprire la conversazione nella stessa finestra della Posta in arrivo: le chat si aprono come conversazioni a cui puoi rispondere nella casella di testo; le email si aprono nel thread con **Rispondi** sotto. La bozza mostra il logo della destinazione, così puoi capire subito se si tratta di una risposta su Slack o di un’email.

Se la bozza si basa su un contributo ricevuto altrove, per esempio un suggerimento di un collega su Slack, una riga lo indica, per esempio «Basata sul messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. Scompare quando un aggiornamento sostituisce la bozza.

Una chat, per esempio Slack, WhatsApp, Telegram o Intercom, mostra un’unica conversazione in ordine cronologico, dai messaggi precedenti a quello a cui si riferisce l’attività fino alle risposte successive. In WhatsApp, Telegram o Signal i tuoi messaggi compaiono a destra, come nell’app.

I messaggi collegati all’attività sono contrassegnati con «Questa attività» e vengono aperti in primo piano, in una chat o in un thread email. **Mostra messaggi precedenti** o lo scorrimento verso l’alto aggiunge i messaggi più vecchi. Le altre email del thread sono raccolte sopra e sotto. **Torna all’attività**, contrassegnato da una freccia indietro nel menu **⋮**, chiude la conversazione e riporta all’attività.

In una conversazione email o WhatsApp, usa la graffetta, incolla uno screenshot nella risposta o trascina i file nella conversazione. Vedi [Posta in arrivo](inbox.md#open-and-reply).

Se la conversazione si trova nella Posta in arrivo, **Apri in Posta in arrivo** nel menu **⋮** la apre sullo stesso messaggio. Usa il pulsante Indietro del browser per tornare all’attività.

In un’email di testo semplice, i messaggi precedenti citati vengono raccolti dietro **•••**, come in Gmail. Premilo per mostrarli. I link e gli indirizzi vengono visualizzati come link, non come testo grezzo `<mailto:…>`.

Puoi leggere e scorrere un’email mentre le immagini sono ancora in caricamento.

Vedi [Posta in arrivo](inbox.md#open-and-reply) per informazioni sui titoli lunghi delle conversazioni, sui nomi dei mittenti e sulle tabelle larghe.

Da una ricerca, dal Graph, dalle risposte di Ask o dall’ultimo controllo, un messaggio si apre allo stesso modo con l’etichetta «Questo messaggio» o «Nuovi messaggi».

**Apri in Gmail**, nel menu **⋮** in alto a destra, apre l’email nell’account Gmail a cui è arrivata. Su Android, se hai l’app Gmail, la apre nell’app.

I **Dettagli** di un’email mostrano solo le informazioni non presenti nell’intestazione, per esempio gli indirizzi completi in Cc, Bcc o un indirizzo diverso per le risposte. Se non c’è altro da aggiungere, non vengono mostrati.

Una risposta in un thread Slack mostra anche i messaggi precedenti all’inizio del thread. **Apri in Slack**, o l’app del messaggio, si trova nel menu **⋮**.

**Dettagli** mostra il nome, il progetto e l’area dell’attività, che puoi cambiare toccandoli, la tua ultima nota e il risultato di un agente di programmazione. Tocca il titolo per aprire la chat. Un’attività completata resta sintetica; il messaggio da cui proviene si trova in **Dettagli**.

Un’attività in attesa mostra il link al tuo ultimo messaggio e a quello che aspetti: «Email a Pat · mar».

## Crea un’attività

**Nuova attività**, sotto **Cerca** sul computer, **+** sul telefono o `N`, aggiunge un’attività per qualsiasi cosa. Crearla non invia nulla. Se non selezioni **Lavoro** o **Personale**, l’attività viene assegnata all’area corretta in base alla persona e all’argomento. Trova anche l’email a cui dà seguito, comprese quelle più vecchie.

Se chiudi il modulo prima di aggiungere l’attività, il testo e le scelte restano disponibili la prossima volta. I file no. **Scarta** nel messaggio li rimuove.

- **Scadenza**: scrivi un giorno o un orario, per esempio «domani», «ven prossimo», «3 nov», «14» o «tra 2 ore», anche nella tua lingua. L’icona del calendario mostra alcune opzioni rapide e **Scegli una data**.
- **Si ripete**: l’attività ricompare a intervalli regolari. Vedi [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende a cui si riferisce, fino a 5.
- Icona del messaggio: allega il messaggio a cui si riferisce, per esempio un’email, un messaggio su Slack, Teams, WhatsApp, Telegram o qualsiasi altro messaggio presente nella tua Machine. Cerca per testo o mittente. Ogni risultato mostra la fonte, il mittente e la data.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file nel modulo. Sul telefono puoi scattare una foto con la fotocamera accanto. Puoi aggiungere fino a 5 file, come nella chat (vedi [Aggiungere file](card-chat.md#add-files)). Tocca × per rimuoverne uno.

I file restano associati all’attività e The Machine li legge mentre ci lavora. Puoi anche allegare solo i file: ricava l’attività da un PDF o da un file di testo. Una foto viene mostrata come immagine piccola; toccala per vederla a dimensione intera.
