---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per la tua conferma. Scopri cosa significano le varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 15ccb907ff5085ec
---
La tua Machine legge tutte le novità e crea un’attività solo quando serve il tuo intervento. Una sola attività per ogni questione, anche se coinvolge molti messaggi.

Una chat a cui hai già risposto, una conversazione con l’assistenza di cui si occupa il tuo team o una proposta che nessuno ha chiesto di solito non compare nell’elenco.

## Dove trovi le attività

La pagina **Attività** le raggruppa così:

- **Appena fatto**: in cima, trovi l’ultimo passaggio che hai confermato, per esempio l’invio di un modulo o la risoluzione di un problema, completato mentre eri via. Resta lì finché non tocchi **Ho capito**, al massimo per un giorno, e ricevi una notifica anche sul telefono.
- **Per te**: tutto quello che aspetta il tuo intervento, prima di tutto ciò che scade entro domani. Ogni attività ha uno di questi stati: **Preparata** (una bozza o un risultato è pronto e **Fallo** o **Invia** lo porta a termine), **Serve il tuo intervento** (prima serve una tua decisione o risposta; se il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi fornire, come un prezzo, un dato o una scelta, una riga sotto il titolo spiega cosa serve), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per il briefing di una riunione o il riepilogo quotidiano, una riga che indica che è solo da leggere, senza altre azioni da fare (**Fatto** la rimuove).
- **Più vecchie**: attività senza novità da una settimana, raccolte in un gruppo chiuso (vedi sotto).
- **In attesa di altri**: attività in cui il prossimo passo spetta a qualcun altro, raccolte in un gruppo chiuso (vedi sotto).
- **Torna più tardi**: attività posticipate, messaggi che [verranno inviati più tardi](send-later.md) e attività senza risposta a **Serve ancora?** (vedi sotto).
- **Promesse**: le promesse che hai fatto e quelle che ti hanno fatto. Vedi [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività completate, dalla più recente, con l’ora in cui sono state completate, per esempio «Fatto 5 minuti fa». Le attività che sembrano già completate sono contrassegnate con **Sembra fatto**.

A volte un’attività preparata include una breve nota su una scelta fatta dalla tua Machine, per esempio perché ha scelto un altro orario. Tocca la nota per leggere il messaggio precedente o scoprire cosa ha imparato la tua Machine. I normali passaggi non includono una nota. Usa le fonti dell’area a cui appartiene l’attività e omette quelle mantenute private.

Dopo l’invio, una breve nota indica dove è finita l’attività, per esempio «Inviato. Spostato in Fatto» o «Inviato. Spostato in Più tardi fino a lunedì». Se la tua risposta va verificata, l’attività mostra «Inviato. Verifico se è tutto fatto…» mentre la tua Machine la legge.

Una risposta che si limita a promettere di fare il lavoro, come «Te lo mando entro martedì», non chiude l’attività. La notifica di invio spiega il motivo. **Apri** ti porta all’attività. Puoi cercarla per titolo o per destinatario, anche in Più tardi e Fatto.

In **Per te**, prima vengono le attività scadute o in scadenza entro domani, poi le domande del tuo Fleet, quindi i promemoria di una bacheca e infine tutte le altre. All’interno di ogni gruppo, le più recenti compaiono per prime. Un’attività resta nella stessa posizione mentre la tua Machine la prepara e quando viene completata: cambia solo il contrassegno. Negli altri gruppi aperti, prima vengono le attività scadute o in scadenza entro domani, poi le altre in ordine dalla più recente. La barra laterale mantiene lo stesso ordine.

Subito dopo le attività in scadenza a breve vengono quelle più importanti; quelle che stanno perdendo rilevanza vanno in fondo. La tua Machine lo stabilisce in base a ciò che sa già: quanto è importante, se hai fatto una promessa, se c’è una scadenza questa settimana, quanto conosci le persone coinvolte e se aspettare peggiora la situazione o rende l’attività meno rilevante. Non devi impostare nulla e non ci sono costi aggiuntivi per l’IA.

Se hai attivato gli [obiettivi](dashboard.md), un’attività che fa avanzare uno dei tuoi obiettivi compare prima delle altre non in scadenza a breve, con **Aiuta a:** e l’obiettivo sotto.

**Sembra fatto** significa che la tua Machine ha trovato un indizio che il lavoro è terminato. Finché l’attività è ancora aperta, **Riapri** la rimette nell’elenco e aiuta la tua Machine a imparare. Queste attività non risultano mai in ritardo. Quando un messaggio conferma che il lavoro è terminato, l’attività si chiude da sola dopo un giorno, con **Annulla**. Altrimenti resta in attesa che tocchi **Segna come fatto**.

Se un messaggio mostra che il lavoro era già stato completato prima della prima notifica programmata, l’attività si chiude con **Annulla** e la notifica viene annullata.

Un’attività che richiede solo una risposta si chiude automaticamente quando la tua Machine legge la risposta che hai inviato, per esempio in Gmail o Slack. Una sola emoji o una risposta che dice di aver allegato un file quando non c’è nessun allegato non la chiudono.

Quando un messaggio arriva da un indirizzo che somiglia soltanto a quello di una persona che conosci, come sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo dice chiaramente: «Questo non è Sam Lee». La persona viene mostrata con il suo indirizzo, mai con il nome che ha usato. La tua Machine verifica il messaggio con la persona che usa l’indirizzo che hai già, mai con chi ha scritto.

Un’attività ancora in attesa di qualcun altro, per esempio una revisione o una risposta, indica il passaggio con **In attesa di:**. Resta in **In attesa di altri** finché un nuovo messaggio o l’ora del prossimo controllo non la riporta nell’elenco. Se vuoi aspettare solo la loro risposta, chiedi di non impostare un promemoria nella chat dell’attività.

Un’attività in attesa di una data finisce in **Torna più tardi** e indica quando ricomparirà. Se la tua Machine ha promesso di controllare, lo fa in quel momento e ti mostra il risultato. Vedi [Posticipare un’attività](snooze.md).

Lo stesso vale dopo che hai risposto con una domanda: l’attività torna la mattina prima della scadenza, alla scadenza se è più tardi nella stessa giornata oppure la mattina dopo se la scadenza è già passata. Indica chi sta ancora aspettando e il pulsante è **Scrivi una Sollecita**: una breve bozza da controllare e inviare. Il riepilogo precedente si trova in **Dettagli**.

Apri la conversazione dalla riga con la fonte dell’attività per scrivere una tua Sollecita. Dopo l’invio, l’attività torna in **In attesa di altri** fino al prossimo controllo. Se eri tu a dover rispondere, l’attività può passare a **Fatto** quando la risposta risolve la questione. Una risposta che si limita a promettere di fare il lavoro non la chiude.

Quando un’attività riguarda un risultato che deve fornire qualcun altro, come un contratto firmato, **Dettagli** lo mostra in **Fatto quando**. Inviare la tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non conferma il risultato, poi si chiude da sola mostrando il risultato e **Annulla**. Se non arriva nulla entro il momento in cui è il caso di sollecitare, l’attività torna con **Scrivi una Sollecita**. Per cambiare cosa conta come completamento, dillo nella chat.

Prima di chiudersi, la tua Machine confronta il risultato con quanto concordato nella conversazione, per esempio il prezzo, il testo o il link che hai inviato. L’attività si chiude solo se corrispondono e indica cosa ha controllato. Se qualcosa è diverso, hanno saltato la tua approvazione oppure la tua parte di uno scambio non è ancora conclusa, l’attività torna nell’elenco e spiega perché.

Se la loro risposta è già presente in un’altra attività, per esempio una risposta a un messaggio che hai inviato, si chiude l’attività in attesa e viene indicata l’altra, con **Annulla**, così una risposta corrisponde a una sola attività.

Se il risultato apparirà su una pagina web pubblica indicata nei messaggi, per esempio un articolo in cui comparirà il tuo nome, la tua Machine legge la pagina quando arriva il momento di sollecitare. Se la pagina mostra il risultato e non lo mostrava quando l’attività ha iniziato ad aspettare, lo verifica allo stesso modo prima di chiuderla. Legge solo la pagina, come farebbe chiunque, e non invia mai nulla.

Se la pagina non mostra il risultato e la scadenza non è ancora passata, la tua Machine la legge di nuovo la mattina dopo la scadenza. Altrimenti l’attività torna come prima, con «Controllato» o «Impossibile aprire» e la pagina nella chat.

Un’attività senza novità da una settimana passa da Per te a **Più vecchie**, così dopo qualche giorno di assenza trovi prima le attività nuove. Per «senza novità» si intende che non ci sono nuovi messaggi né azioni che hai fatto sull’attività, come un messaggio in chat, una modifica o un posticipo. Guardarla non conta.

Le attività urgenti, in scadenza a breve e con un invio in corso restano in Per te. Lo stesso vale per quelle importanti, che peggiorano se si aspetta, per cui hai fatto una promessa o che aiutano un obiettivo, a meno che stiano perdendo rilevanza. **Scarta tutto** contrassegna tutte le attività in Più vecchie come non necessarie dopo una sola conferma, come fa **Non serve** una alla volta, con **Annulla**. Se arriva una novità, l’attività torna in Per te.

Un’attività che nessuno ha toccato per una settimana chiede una volta: **Serve ancora?** **Non serve** la chiude, con **Annulla**. **Tieni** la mantiene e non lo chiede più. Se non rispondi per un’altra settimana, viene raccolta in Torna più tardi e non viene più conteggiata sul badge dell’app né nel riepilogo del mattino. Aprirla, inviare un messaggio in chat, modificarla, posticiparla o ricevere un nuovo messaggio la riporta nell’elenco.

Una volta a settimana, un progetto rimasto inattivo e senza attività aperte può generare un’attività con un prossimo passo specifico, al massimo tre a settimana. Vedi [Progetti](projects.md).

Quando nulla richiede il tuo intervento, la tua Machine si mette in pausa e l’elenco resta vuoto. Durante un controllo si riattiva e te lo dice. Se un controllo non è riuscito o è in ritardo, la riga lo indica e mostra **Controlla ora**.

I filtri **Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. Sul telefono e sul computer la selezione è la stessa. Quando è attivo Lavoro o Personale, **Mostra tutto** ti riporta a tutte le attività. Un avviso sulla tua Machine, per esempio un componente che continua a riavviarsi, non è né Lavoro né Personale e compare solo in Tutti.

La riga in cima all’elenco ti permette anche di passare direttamente all’altro filtro: in **Solo personale**, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco mostra il riepilogo più recente, del mattino o della sera, e cosa include, per esempio **Riepilogo di ieri sera** · 12 completate, 3 aperte. Tocca la riga per rileggere il riepilogo, con **Copia** per incollarlo dove vuoi. Dopo averlo aperto o aver toccato la sua **×**, resta visibile su tutti i tuoi dispositivi fino al riepilogo successivo.

Quando si accumulano più di tre elementi, come il riepilogo, i passaggi di configurazione, un traguardo, un’offerta o Appena fatto, vengono raccolti in una riga con i rispettivi nomi, prima quello che richiede più attenzione. Tocca un nome per aprire l’elemento oppure **Tutti** con il relativo numero per vederli tutti, compresi quelli il cui nome non trova spazio. Se sono tre o meno, restano visibili singolarmente. Un limite di utilizzo, **Serve il tuo intervento** e gli altri avvisi non vengono mai raccolti.

Se non c’è un riepilogo recente, compare **Oggi finora**: cosa è stato completato oggi e cosa è ancora aperto, per Lavoro e Personale oppure solo per il filtro selezionato.

Un’attività associata a un progetto mostra il nome del progetto sotto il titolo. Toccalo per aprire il progetto. **Progetto** in **Dettagli** ti permette di cambiarlo o rimuoverlo. Vedi [Le attività di un progetto](projects.md#a-project-s-to-dos).

**Area** in **Dettagli** sposta un’attività nell’altra area. Con essa si spostano anche le fonti da cui può leggere e a cui può inviare. **Annulla** nella nota la riporta nell’area precedente.

Se un’attività ha bisogno dell’altra area per proseguire e tutti i messaggi da cui proviene si trovano lì, si sposta e prosegue da sola. Altrimenti mostra **Sposta in Lavoro** e non sposta nulla finché non lo tocchi. Un’attività che hai aggiunto senza scegliere Lavoro o Personale si sposta da sola nell’area giusta quando la trova. Nel frattempo non è indicata come Lavoro o Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui proviene. Se ha bisogno di altri messaggi nell’altra area, ti chiede di usarli con **Usa questa email per questa attività**. Una casella di lavoro che hai etichettato come Personale viene considerata Personale. Le email relative a un’altra delle tue aziende finiscono nelle attività di quell’azienda, mentre un’attività sulla tua vita privata, come un messaggio di famiglia al tuo indirizzo di lavoro, è Personale fin dall’inizio.

Il lavoro che ti arriva su un account personale, come un cliente su WhatsApp, un ordine nella casella personale o una [promessa](promises.md) di lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato a un’area resta sempre dove l’hai messa. Lavoro o Personale stabilisce dove compare un’attività e con chi viene condivisa, mai dove risponde: la risposta va sempre nella conversazione di origine, anche dopo uno spostamento, a meno che tu scelga un altro modo.

Un’attività Personale di questo tipo risponde comunque dall’indirizzo di lavoro a cui è arrivata l’email e non compare mai in un Fleet di lavoro o nel Graph del team.

Se ci sono almeno due attività in attesa, **Scorri** nell’intestazione di Per te le mostra una alla volta, nell’ordine dell’elenco e con la bozza completa. Per ognuna puoi usare **Invia** o **Fallo**, **Chiedi modifiche**, **Fatto**, **Posticipa**, **Non serve** e **Salta**. Sul telefono, Posticipa e Non serve si trovano sotto **⋯**.

Fatto e Non serve chiudono l’attività e passano alla successiva, con Annulla. Sul computer, `O` la avvia, Invio invia ciò che è sullo schermo, `C` chiede modifiche, `D` la segna come completata, `S` la posticipa, `N` la segna come non necessaria, `→` la salta, `←` torna a un’attività saltata, `Z` annulla e Esc interrompe. Ogni pulsante mostra il relativo tasto. Il pulsante indica quanto tempo serve al tuo ritmo, per esempio «2 min». Non viene inviato nulla finché non lo approvi.

**Chiedi modifiche** apre una casella al posto dei pulsanti. Ctrl+Invio (⌘Invio su Mac) invia il testo che hai scritto e Esc torna all’attività. L’attività mostra quindi **Riscrittura…** con le tue parole; Invio passa all’attività successiva mentre la bozza viene riscritta. Quando la nuova bozza è pronta, torna in fondo al percorso con l’etichetta **Nuova bozza**.

Se sotto la casella viene suggerita una modifica, toccala per richiederla subito.

Anche un’attività che ti fa una domanda fa parte del percorso: **Rispondi** ti permette di dare la tua risposta. Le attività ancora in preparazione si aggiungono quando sono pronte. Alla fine, un conteggio indica cosa è stato inviato o chiuso e cosa è ancora in preparazione.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, di giorno e di notte. I nuovi messaggi su WhatsApp, Telegram e Signal arrivano in circa 15 secondi. Controlla i messaggi quando ce ne sono 40 in attesa oppure quando il messaggio più vecchio di una persona è rimasto in attesa per 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, da 00:00 a 06:30, i controlli si fermano: i nuovi messaggi vengono comunque letti e conservati, poi controllati tutti insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Controlli, sotto Connessioni, compare «In pausa per la notte, recupero alle 06:30». Se di notte fai clic, scrivi, scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono normalmente finché non resti inattivo per un’ora. **Controlla ora** avvia sempre un controllo immediato.

**Controlla ora** legge subito tutte le fonti. Se non hai attività aperte, tocca la riga della tua Machine per visualizzarla e seleziona **Dettagli**, che apre Controlli sotto Connessioni. Se hai attività aperte, tocca **Controllato alle 10:03** in cima: mostra cosa ha letto l’ultimo controllo e il risultato, con **Controlla ora**. In quella posizione trovi anche l’ora del prossimo controllo o l’indicazione che è in ritardo o non è riuscito. Puoi anche chiedere in chat.

LinkedIn, X e Salesflare seguono i propri tempi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, una riga sopra le attività indica cosa ha trovato in tutte le fonti lette, per esempio «Controllati 13 messaggi alle 16:11 · nessuna attività nuova» o «· 2 attività nuove». La riga riguarda solo quel controllo: le attività già presenti nell’elenco restano invariate. Se una nuova attività è in attesa di un momento più adatto, per esempio il riepilogo del mattino, indica fino a quando: «1 attività rimandata a domani alle 08:30».

Tocca la riga per vedere ogni thread email, chat e notifica, con l’icona del servizio di origine: chi ha scritto, l’oggetto o le prime parole e la nuova attività oppure il motivo per cui non serviva intervenire, per esempio «Solo in Cc, risponde un collega» o «Riunione già fissata per giovedì». Se il controllo ha fornito solo un motivo generico, il thread non ne mostra uno specifico. Tocca un elemento per leggerlo e vedere cosa è stato detto nel contesto.

Vengono mostrati i primi 10 elementi; tocca sotto per vedere gli altri. Un numero dopo un nome, come (3), indica quanti nuovi messaggi ci sono in quella chat. Una notifica Android relativa a un messaggio già presente nell’elenco viene mostrata una volta sola. La riga resta visibile per 12 ore dopo il controllo.

Vengono conteggiate solo le email che hai ricevuto. Le tue risposte vengono lette per capire il contesto e le promesse, ma non sono nuove email. Le email inviate dalla tua Machine, come il riepilogo del mattino o un avviso di correzione, non vengono mai lette né elencate. Le email relative alla fatturazione, al periodo di prova o a un invito vengono lette normalmente.

## I pulsanti

Un’attività mostra il prossimo passaggio, per esempio **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Vedi [Fallo](do-it.md) e [Posticipare un’attività](snooze.md).

In **Rivedi e invia**, la riga **A** indica a chi viene inviato un messaggio in chat. Se è un gruppo, lo specifica con nome e numero di persone, per esempio «Gruppo WhatsApp · Team · 5 persone». In un thread Slack di un canale, il canale è indicato sotto **Dove**. In una chat privata viene mostrata la persona.

Quando un’attività è collegata a una conversazione email nella [Posta in arrivo](inbox.md), segnare come completata l’ultima attività aperta segna come completata anche la conversazione, mentre riaprire l’attività la ripristina. Una chat resta nella Posta in arrivo finché non segni come completata la chat stessa. Posticipare un’attività non posticipa mai la conversazione.

**Chiedi modifiche** ti permette di indicare cosa cambiare: come svolgere l’attività oppure, una volta pronta la bozza, cosa modificarvi. Se lasci il testo a metà, lo ritrovi quando torni; **Annulla** lo elimina.

Dopo **Salva modifiche**, l’attività resta dov’è e mostra la bozza attuale, attenuata e aperta come l’avevi lasciata. La casella si chiude e la richiesta compare sotto **Applico la modifica…**. **Invia** ricompare con la nuova bozza, che sostituisce quella precedente. Se la modifica non riesce, resta la vecchia bozza con una breve spiegazione.

Una bozza preparata può mostrare **Altro approccio** sotto di sé. Aprilo per leggere la seconda bozza oppure tieni la prima. Vedi [Fallo](do-it.md) per sapere come usare la seconda bozza o richiedere una modifica.

**Segna come fatto** indica che l’attività è stata completata. Sul computer compare insieme agli altri pulsanti quando c’è spazio su una riga. Sul telefono è visibile per le attività pronte senza bozza o che ti fanno una domanda; negli altri casi si trova in cima al menu **…**. L’attività scompare subito dall’elenco e nel messaggio compare **Annulla**. Scorri il messaggio o trascinalo fuori con il mouse per chiuderlo prima. La modifica resta.

Hai completato il lavoro altrove, per esempio rispondendo in Gmail o Slack o partecipando a una riunione? Per un giorno dopo aver toccato **Segna come fatto**, la tua Machine collega all’attività ciò che hai fatto altrove: le email o i messaggi in chat che hai inviato alle persone coinvolte oppure una riunione a cui hai partecipato con loro, sugli account dell’area Lavoro o Personale dell’attività. Non viene mostrato nell’attività, ma fa parte della tua [esportazione delle conoscenze](knowledge-export.md). **Annulla** o **Riapri** lo rimuove.

Per completarla in un altro modo, dillo nella **Chat** dell’attività. La risposta indica solo cosa è cambiato, per esempio che è stata posticipata e fino a quando. Se non è stato possibile modificare qualcosa, come la scadenza, te lo dice.

Nel menu **…**:

- **Passa…**: assegnala a un collega, a [Claude Code o Codex](hand-to-agent.md), oppure [chiedi a qualcuno di rivederla](ask-to-review.md).
- **Ripeti…**: l’attività [si ripresenta con una certa frequenza](recurring.md).
- **Occupatene**: delega il risultato completo, non solo questo passaggio. Spiega come si presenta un buon risultato e quali sono i tuoi limiti; la tua Machine pianifica, prepara le attività e segue i progressi finché non raggiunge l’obiettivo o non la fermi. Continui ad approvare ogni invio. Vedi [Obiettivi](dashboard.md).
- **Non serve**: rimuove l’attività. Puoi scegliere un motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine impara dalla scelta.

Tocca il titolo o **Nome** in **Dettagli** per rinominare l’attività, oppure chiedilo nella chat, per esempio «Rinominala in …». Il titolo resta invariato.

**Riapri** ripristina un’attività chiusa. Può riapparire anche da sola quando succede qualcosa di nuovo, come un nuovo messaggio, ma non per una tua risposta. In quel caso indica quando è tornata e viene ordinata come nuova. La chat riprende da dove si era interrotta, anche dopo settimane.

Una fattura che devi pagare personalmente, da qualsiasi Paese, diventa un’attività con l’importo, la scadenza e i dati di pagamento indicati nella fattura. Le fatture pagate automaticamente, per esempio con un addebito diretto o una carta salvata, non lo diventano. Quando un’email successiva conferma il pagamento, per esempio con un messaggio del mittente che conferma di averlo ricevuto, l’attività si chiude da sola. **Annulla** la ripristina per un giorno.

Un’attività che serve solo fino a un momento specifico, come una conferma prima di una riunione, si chiude da sola dopo quell’ora. Passa in **Fatte / scartate** con la dicitura «Non serve più». **Annulla** la ripristina per un giorno.

Prima che un messaggio o un passaggio di consegne risulti pronto, la tua Machine controlla le chat recenti con le persone coinvolte, comprese quelle di gruppo, e aspetta che Slack le legga. Se un messaggio successivo mostra che l’attività è già stata completata, per esempio perché la richiesta è stata fatta e ha ricevuto una risposta affermativa, l’attività si chiude da sola. **Annulla** la ripristina per un giorno.

Se qualcun altro ha scritto nella stessa conversazione dopo la preparazione della bozza, **Invia** viene bloccato: «Non inviato: nuovo messaggio nel thread». L’attività mostra quel messaggio con **Leggila** e **Rifai per questo messaggio**. Una risposta inviata da **Leggila** viene associata alla stessa attività. Tocca di nuovo **Invia** per inviare la bozza così com’è.

Quando un messaggio più recente cambia i piani, per esempio una festa spostata in un altro locale o una prenotazione annullata, The Machine aggiorna le proprie attività. Quelle ancora utili seguono i nuovi piani. Se non resta nulla da fare, l’attività passa in **Fatte / scartate** con la dicitura «Non serve»; la chat mostra «Aggiornamento:» e il motivo. **Annulla** la ripristina per un giorno.

Le prime volte che usi le attività, un breve suggerimento mostra le azioni principali: **Chiedi modifiche** e **Non serve**, e ricorda che nulla viene inviato finché non tocchi **Invia**. Il suggerimento scompare definitivamente dopo aver usato il pulsante o aver premuto ×.

Il primo giorno, in cima ad Attività trovi un messaggio di benvenuto che indica chi aspetta da più tempo una tua risposta. La risposta viene preparata per prima, così è pronta quando arrivi.

Ogni attività inizia con il titolo. La riga sotto indica a che punto è, la scadenza, la frequenza, le persone coinvolte, l’organizzazione se pertinente (non solo perché qualcuno ci lavora), il progetto, la dicitura Personale quando visualizzi tutte le attività e quando è arrivata. Tocca un nome per aprire la relativa pagina nel Graph.

In **Dettagli** trovi anche se l’hai aggiunta tu, l’area a cui appartiene e la frequenza completa. Mentre The Machine ci sta ancora lavorando, per esempio «In preparazione…» o «Scrivo 3 promemoria…», un puntino accanto alle parole pulsa lentamente. Se il dispositivo ha impostato una preferenza per ridurre il movimento, resta fermo.

Un riepilogo o una bozza più lunga mostra le prime righe e termina con «…». **Mostra altro** apre il resto.

I nomi e le organizzazioni mostrano la foto o il logo, se disponibili nel Graph, altrimenti le iniziali. Se un logo non è leggibile in piccolo, per esempio perché è bianco su uno sfondo trasparente o è un marchio orizzontale, viene mostrata anche l’iniziale.

A volte una riga discreta indica cosa non si sa, per esempio «Ultimo contatto via email 12 giorni fa; nessun altro contatto». Compare quando l’ultimo scambio è vecchio o senza risposta e indica i canali non collegati, come WhatsApp. La tua Machine dice cosa non sa invece di tirare a indovinare.

Se viene indicato un canale non collegato, **Connetti** accanto al nome apre la relativa connessione.

Il titolo indica cosa c’è da fare e cambia solo se cambia l’attività. Un’attività completata mantiene il suo titolo, con sotto l’esito, per esempio «Fatto: Sam ha firmato martedì».

Sopra la bozza, una riga tenue indica il messaggio da cui proviene, con il logo del servizio. Tocca la riga per aprire la conversazione nella stessa finestra della Posta in arrivo: una chat mostra la conversazione e la casella di testo per rispondere; un’email mostra il thread e **Rispondi**. La bozza mostra il logo del servizio a cui verrà inviata, così puoi capire subito se si tratta di una risposta Slack o di un’email.

Se la bozza tiene conto di un contributo ricevuto altrove, per esempio un suggerimento di un collega su Slack, una riga lo indica, per esempio «In base al messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. Scompare quando un aggiornamento sostituisce la bozza.

Una chat (Slack, WhatsApp, Telegram, Intercom…) mostra una sola conversazione, dalla più vecchia alla più recente: i messaggi precedenti a quello a cui si riferisce l’attività e le risposte successive. In WhatsApp, Telegram o Signal, i tuoi messaggi compaiono a destra, come nell’app.

I messaggi collegati all’attività sono contrassegnati con «Questa attività» e si aprono in visualizzazione, in una chat o in un thread email. **Mostra messaggi precedenti**, oppure scorrere verso l’alto, aggiunge i messaggi più vecchi. In un’email, il resto del thread è raccolto sopra e sotto il messaggio. **Torna all’attività**, con una freccia indietro nel menu **⋮**, chiude la conversazione e mostra di nuovo l’attività.

In una conversazione email o WhatsApp, usa la graffetta, incolla uno screenshot nella risposta oppure trascina i file sulla conversazione. Vedi [Posta in arrivo](inbox.md#open-and-reply).

Se la conversazione si trova nella Posta in arrivo, **Apri in Posta in arrivo** nel menu **⋮** la apre sullo stesso messaggio. Usa il pulsante Indietro del browser per tornare all’attività.

In un’email in testo semplice, i messaggi precedenti citati si raccolgono dietro **•••**, come in Gmail. Selezionalo per mostrarli. Link e indirizzi vengono mostrati come collegamenti, mai come testo grezzo `<mailto:…>`.

Puoi leggere e scorrere un’email mentre le immagini sono ancora in caricamento.

Per i titoli lunghi delle conversazioni, i nomi dei mittenti e le tabelle larghe, vedi [Posta in arrivo](inbox.md#open-and-reply).

Un messaggio si apre allo stesso modo dalla ricerca, dal Graph, dalle risposte di Ask o dall’ultimo controllo, con l’etichetta «Questo messaggio» o «Nuovi messaggi».

**Apri in Gmail**, nel menu **⋮** in alto a destra, apre l’email nell’account Gmail che l’ha ricevuta. Su Android la apre nell’app Gmail, se è installata.

**Dettagli** di un’email mostra solo le informazioni non presenti nell’intestazione, come gli indirizzi completi in Cc, Bcc o un indirizzo di risposta diverso. Se non c’è altro da aggiungere, non mostra nulla.

Una risposta in un thread Slack mostra anche cosa è stato detto prima dell’inizio del thread. **Apri in Slack**, o il nome dell’app del messaggio, si trova nel menu **⋮**.

**Dettagli** mostra il nome, il progetto e l’area (tocca una voce per modificarla), la frequenza, quando è arrivata e chi l’ha aggiunta, la tua ultima nota e il risultato di un agente di programmazione. Il titolo apre la chat. Un’attività completata resta compatta; il messaggio da cui proviene si trova in **Dettagli**.

I valori mostrati in riquadri di codice hanno un pulsante **Copia**. Se l’attività è raccolta, tocca prima **Mostra altro**. Copia inserisce negli appunti solo il valore, comprese le interruzioni di riga.

Un’attività «In attesa di» collega il tuo ultimo messaggio alla persona e quello che stai aspettando, per esempio «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** sul computer, **+** sul telefono o `N`) crea un’attività per qualsiasi cosa. Crearla non invia nulla. Se non selezioni **Lavoro** o **Personale**, viene assegnata all’area appropriata in base a chi e a cosa riguarda. Trova anche l’email a cui si riferisce, incluse quelle più vecchie.

Se chiudi il modulo prima di aggiungere l’attività, ritrovi il testo e le opzioni la volta successiva, ma non i file. **Scarta** nel messaggio li rimuove.

- **Scadenza**: inserisci un giorno o un’ora, per esempio «domani», «ven prossimo», «3 nov», «14:00» o «tra 2 ore», anche nella tua lingua. L’icona del calendario mostra le opzioni rapide e **Scegli una data**.
- **Si ripete**: l’attività torna con una certa frequenza. Vedi [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende coinvolte, fino a 5.
- Icona del messaggio: allega il messaggio a cui si riferisce, per esempio un’email, un messaggio Slack, Teams, WhatsApp, Telegram o qualsiasi altro messaggio disponibile nella tua Machine. Cerca per testo o mittente. Ogni risultato indica la fonte, chi l’ha inviato e quando.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file sul modulo. Sul telefono puoi scattare una foto con la fotocamera accanto. Puoi aggiungere fino a 5 file, come nella chat (vedi [Aggiungere file](card-chat.md#add-files)). × rimuove un file.

I file restano associati all’attività e The Machine li legge mentre ci lavora. Puoi aggiungere anche solo dei file: ricava le informazioni necessarie dall’attività da un PDF o da un file di testo. Una foto compare come immagine piccola: toccala per vederla a grandezza naturale.
