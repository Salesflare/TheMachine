---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per il tuo via libera. Ecco cosa significano le varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 3e651ce2a1df592a
---
La tua Machine legge tutto ciò che arriva di nuovo e crea un’attività solo quando serve il tuo intervento. Un’attività per ogni questione, anche se riguarda più messaggi.

Una chat a cui hai già risposto, una conversazione con l’assistenza gestita dal tuo team o una proposta che nessuno ha chiesto di solito non compaiono nell’elenco.

## Dove trovi le attività

La pagina **Attività** le raggruppa:

- **Appena fatto**: in alto trovi un ultimo passaggio che hai confermato, come l’invio di un modulo o la chiusura di un problema, completato mentre non c’eri. Rimane lì finché non tocchi **Ho capito**, per un giorno al massimo. Lo vedi anche sul telefono.
- **Per te**: tutto quello che aspetta il tuo intervento, prima le scadenze entro domani. Ogni attività indica **Preparata** (una bozza o un risultato è pronto e **Fallo** o **Invia** lo porta a termine), **Serve il tuo intervento** (prima serve una tua decisione o risposta; se il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi fornire, come un prezzo, un dato o una scelta, una riga sotto il titolo spiega cosa serve), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per un riepilogo di una riunione o il riepilogo giornaliero, una riga che dice che è solo da leggere, senza altre azioni da fare (**Fatto** la rimuove).
- **Più vecchie**: attività raccolte, senza novità da una settimana (vedi sotto).
- **In attesa di altri**: attività raccolte in cui il prossimo passo spetta a qualcun altro (vedi sotto).
- **Torna più tardi**: attività posticipate, messaggi che [arrivano più tardi](send-later.md) e attività senza risposta a **Serve ancora?** (vedi sotto).
- **Promesse**: quello che hai promesso e quello che ti hanno promesso. Vedi [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività concluse, dalla più recente, con l’ora in cui sono state completate, per esempio «Fatto 5 minuti fa». Le attività che sembrano già concluse riportano **Sembra fatto**.

A volte un’attività preparata include una breve nota su una scelta della tua Machine, per esempio perché ha scelto un altro orario. Tocca la nota per leggere il messaggio precedente o vedere cosa ha imparato la tua Machine. I passaggi normali non hanno note. La tua Machine usa le fonti dell’area a cui appartiene l’attività e non include quelle private.

Dopo l’invio, una breve nota dice dove è finita l’attività, per esempio «Inviata. Spostata in Fatte.» o «Inviata. Spostata in Più tardi fino a lunedì». Una risposta che si limita a promettere il lavoro, come «Te lo mando entro martedì», lascia l’attività aperta: «Inviata. Lasciata aperta». **Apri** ti porta all’attività. La ricerca trova un’attività dal titolo o dal destinatario, anche in Più tardi e Fatte.

In **Per te** trovi prima le attività scadute o in scadenza entro domani, poi le domande del tuo Fleet, i promemoria di una bacheca e infine tutto il resto. All’interno di ogni gruppo, le più recenti vengono prima. Un’attività mantiene la stessa posizione mentre la tua Machine la prepara e quando è fatta: cambia solo il suo contrassegno. Negli altri gruppi aperti vengono prima quelle scadute o in scadenza entro domani, poi le altre dalla più recente. Anche la barra laterale mantiene lo stesso ordine.

Subito dopo le attività in scadenza a breve vengono quelle più importanti, mentre quelle che stanno perdendo rilevanza finiscono in fondo. La tua Machine lo stabilisce in base a ciò che sa già: quanto è importante, se hai fatto una promessa, se c’è una scadenza questa settimana, quanto sei in contatto con le persone e se aspettare peggiora le cose o le rende meno rilevanti. Non devi configurare nulla e non comporta costi aggiuntivi per l’IA.

Con gli [obiettivi](dashboard.md) attivi, un’attività che fa avanzare uno dei tuoi obiettivi precede le altre che non sono in scadenza a breve e mostra **Aiuta:** con il nome dell’obiettivo sotto.

**Sembra fatto** significa che la tua Machine ha trovato un indizio che indica che il lavoro è concluso. Finché l’attività è aperta, **Riapri** la rimette nell’elenco e aiuta la tua Machine a imparare. Queste attività non risultano mai in ritardo. Quando un messaggio indica che il lavoro è concluso, l’attività si chiude da sola dopo un giorno e mostra **Annulla**. Altrimenti aspetta che tu selezioni **Segna come fatto**.

Se un messaggio indica che il lavoro era già stato completato prima della prima notifica programmata, l’attività si chiude con **Annulla** e la notifica viene annullata.

Un’attività che richiede solo una risposta si chiude da sola quando la tua Machine legge la risposta che hai inviato, per esempio in Gmail o Slack. Una sola emoji o una risposta che dice che è allegato un file, quando non lo è, non la chiudono.

Quando un messaggio arriva da un indirizzo che assomiglia soltanto a quello di una persona che conosci, per esempio sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo segnala chiaramente: «Questo non è Sam Lee». La persona viene mostrata con il suo indirizzo, mai con il nome che ha usato. La tua Machine verifica il messaggio con la persona associata all’indirizzo che hai già, mai con chi l’ha scritto.

Un’attività ancora in attesa di qualcun altro, per esempio di una revisione o di una risposta, indica **In attesa di:** quel passaggio. Si trova in **In attesa di altri**, raccolta sopra «Torna più tardi», finché un nuovo messaggio non la riporta nell’elenco.

Lo stesso vale dopo che hai risposto con una domanda: l’attività ricompare la mattina prima della scadenza, alla scadenza se è più tardi nella stessa giornata oppure la mattina dopo se la scadenza è passata. Indica chi deve ancora rispondere e ha il pulsante **Scrivi una Sollecita**, che prepara un breve messaggio da controllare e inviare. Il riepilogo precedente si trova in **Dettagli**.

Quando l’attività riguarda un risultato che deve fornire qualcun altro, come un contratto firmato, in **Dettagli** lo trovi indicato in **Fatto quando**. Inviare la tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non conferma il risultato, poi si chiude da sola mostrando il risultato e **Annulla**. Se non arriva nulla entro il momento in cui è opportuno sollecitare, ricompare con **Scrivi una Sollecita**. Per cambiare i criteri di completamento, dillo nella chat.

Prima di chiudersi, la tua Machine verifica il risultato rispetto a quanto concordato nella conversazione, come il prezzo, il testo o il link che hai inviato. La chiude solo se corrisponde e indica cosa ha controllato. Se qualcosa non corrisponde, non hanno aspettato il tuo OK o una parte dello scambio che dovevi fare è ancora aperta, l’attività ricompare e spiega il motivo.

Se la risposta è già presente in un’altra attività, per esempio una risposta a un messaggio che hai inviato, si chiude l’attività in attesa e viene indicata l’altra, con **Annulla**. Così una risposta corrisponde a una sola attività.

Quando il risultato deve comparire su una pagina web pubblica indicata nei messaggi, per esempio un articolo che ti menziona, la tua Machine controlla la pagina quando è il momento di sollecitare. Se il risultato è visibile e non lo era quando l’attività è entrata in attesa, la verifica viene fatta nello stesso modo prima di chiudere l’attività. La tua Machine si limita a leggere la pagina, come farebbe qualsiasi visitatore, e non invia mai nulla.

Se il risultato non compare nella pagina e la scadenza non è ancora passata, la tua Machine la ricontrolla la mattina successiva alla scadenza. Altrimenti l’attività ricompare come prima, con «Controllato» o «Impossibile aprire» e la pagina nella chat.

Un’attività senza novità da una settimana passa da Per te a **Più vecchie**, così al tuo ritorno dopo qualche giorno trovi prima quelle nuove. Per novità si intende un nuovo messaggio o qualcosa che hai fatto sull’attività, come un messaggio in chat, una modifica o un posticipo. Aprirla e basta non conta.

Le attività urgenti, in scadenza a breve o con un invio in corso restano in Per te. Lo stesso vale per quelle importanti, che peggiorano se si aspetta, per le promesse che hai fatto e per quelle che aiutano un obiettivo, a meno che stiano perdendo rilevanza. **Scarta tutto** segna come non necessarie tutte le attività in Più vecchie, dopo una sola conferma, proprio come **Non serve** fa una per volta, con **Annulla**. Se arriva una novità, l’attività torna in Per te.

Un’attività che nessuno ha toccato per una settimana chiede una volta: **Serve ancora?** **Non serve** la chiude, con **Annulla**. **Tieni** la lascia aperta e non lo chiede più. Se per un’altra settimana non arriva risposta, viene raccolta in Torna più tardi e non viene più conteggiata nel numero sull’icona dell’app né nel riepilogo del mattino. Aprirla, scrivere un messaggio in chat, modificarla, posticiparla o ricevere un nuovo messaggio la fa ricomparire.

Una volta alla settimana, un progetto rimasto inattivo e senza attività aperte può generare un’attività con un prossimo passo specifico, fino a tre a settimana. Vedi [Progetti](projects.md).

Quando non c’è nulla che richiede il tuo intervento, la tua Machine si riposa e l’elenco resta vuoto. Mentre controlla, si riattiva e te lo segnala. Se un controllo non è riuscito o è in ritardo, la riga lo indica e sotto trovi **Controlla ora**.

**Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. Sul telefono e sul computer viene mantenuta la stessa scelta. Quando è attivo Lavoro o Personale, **Mostra tutto** torna alla visualizzazione completa. Un avviso sulla tua Machine, per esempio un componente che continua a riavviarsi, non è né di Lavoro né Personale e compare solo in Tutti.

La riga in cima all’elenco permette anche di passare direttamente all’altra visualizzazione: con **Solo personale**, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco indica l’ultimo riepilogo del mattino o della sera e cosa include, per esempio **Riepilogo di ieri sera** · 12 fatte, 3 aperte. Tocca la riga per rileggere il riepilogo, con **Copia** per incollarlo dove vuoi. Dopo averlo aperto o aver toccato la **×**, resta visibile su tutti i tuoi dispositivi fino al riepilogo successivo.

Quando in alto si accumulano più di tre elementi extra, come il riepilogo, i passaggi di configurazione, una tappa importante, un’offerta o Appena fatto, vengono raccolti in una riga con i rispettivi nomi, iniziando da quello che richiede più attenzione. Tocca un nome per aprirlo oppure **Tutti** con il numero per mostrarli tutti, anche quelli il cui nome non entra nella riga. Se sono tre o meno, vengono mostrati direttamente. Un limite di utilizzo, **Serve il tuo intervento** e gli altri avvisi non vengono mai raccolti.

Se non c’è un riepilogo recente, viene mostrato **Oggi finora**: cosa è stato completato oggi e cosa è ancora aperto, per Lavoro e Personale oppure solo per il tipo selezionato.

Un’attività collegata a un progetto ne mostra il nome sotto il titolo. Toccalo per aprire il progetto. **Progetto** in **Dettagli** permette di modificarlo o rimuoverlo. Vedi [le attività di un progetto](projects.md#a-project-s-to-dos).

**Area** in **Dettagli** sposta un’attività nell’altra area. Con l’attività si spostano anche le fonti che può leggere e da cui può inviare. **Annulla** nella nota la riporta indietro.

Quando un’attività ha bisogno dell’altra area per proseguire e i messaggi da cui proviene sono tutti lì, si sposta e continua da sola. Altrimenti mostra **Sposta in Lavoro** e non si sposta finché non lo tocchi. Un’attività che hai aggiunto senza scegliere Lavoro o Personale viene assegnata automaticamente quando la tua Machine capisce a quale area appartiene. Fino ad allora non è assegnata né a Lavoro né a Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui proviene. Se ha bisogno di altri messaggi dell’altra area, te lo chiede con **Usa questa email per questa attività**. Una casella di lavoro che hai contrassegnato come Personale viene considerata personale. La posta di un’altra tua azienda viene associata alle attività di quell’azienda. Un’attività che riguarda la tua vita privata, per esempio un messaggio della famiglia arrivato al tuo indirizzo di lavoro, è Personale fin dall’inizio.

Il lavoro che ti arriva su un account personale, per esempio un cliente su WhatsApp, un ordine nella tua casella personale o una [promessa](promises.md) di lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato tu rimane sempre dove l’hai messa. Lavoro o Personale stabilisce dove compare un’attività e con chi viene condivisa, mai da dove risponde: una risposta viene sempre inviata nel luogo della conversazione, anche dopo uno spostamento, a meno che tu non scelga un’altra modalità.

Anche se è Personale, un’attività di questo tipo risponde comunque dall’indirizzo di lavoro a cui è arrivata l’email e non compare mai in un Fleet di lavoro né nel Graph del team.

Con almeno due attività in attesa, **Scorri** nell’intestazione di Per te ti permette di esaminarle una per volta, nell’ordine dell’elenco, con la bozza completa e i pulsanti **Invia** o **Fallo**, **Chiedi modifiche**, **Fatto**, **Posticipa** e **Salta**.

Fatto la segna come completata e passa alla successiva, con Annulla. Sul computer, Invio invia ciò che è sullo schermo, `C` chiede modifiche, `D` la segna come completata, `S` la posticipa, `→` la salta ed Esc interrompe. Il pulsante indica quanto tempo serve al tuo ritmo, per esempio «2 min». Non viene inviato nulla finché non lo approvi.

**Chiedi modifiche** apre una casella al posto dei pulsanti. Ctrl+Invio (⌘Invio su Mac) invia ciò che hai scritto ed Esc torna all’attività. A quel punto l’attività mostra **Riscrittura…** insieme alle tue parole. Premi Invio per passare alla successiva mentre la bozza viene riscritta. Quando la nuova bozza è pronta, ricompare alla fine dell’elenco con l’etichetta **Nuova bozza**.

Se sotto la casella viene suggerita una modifica, toccala per richiederla subito.

Anche le attività che ti fanno una domanda vengono incluse: **Rispondi** invia la tua risposta. Le attività ancora in preparazione si aggiungono quando sono pronte. Alla fine viene indicato quante sono state inviate o chiuse e quante sono ancora in preparazione.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. I nuovi messaggi su WhatsApp, Telegram e Signal arrivano in circa 15 secondi. Il controllo parte quando ci sono 40 messaggi in attesa oppure quando il messaggio più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, dalle 00:00 alle 06:30, i controlli si interrompono: i nuovi messaggi vengono comunque letti e conservati, poi controllati insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Connessioni, la voce Controlli indica «In pausa per la notte, recupero alle 06:30». Se di notte fai clic, scrivi o scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono normalmente finché non resti inattivo per un’ora. **Controlla ora** avvia sempre un controllo immediato.

**Controlla ora** legge subito tutte le fonti. Se non hai attività aperte, tocca la riga della tua Machine per visualizzarla insieme a **Dettagli**, che apre Controlli in Connessioni. Se hai attività aperte, tocca **Controllato 10:03** in cima: mostra cosa ha letto l’ultimo controllo e cosa ne è seguito, con **Controlla ora**. Nello stesso punto trovi anche l’orario del prossimo controllo e gli eventuali controlli non riusciti o in ritardo. Puoi anche chiedere in chat.

LinkedIn, X e Salesflare seguono i propri tempi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, una riga sopra le attività indica cosa ha trovato in tutte le fonti controllate, per esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» oppure «· 2 nuove attività». Si riferisce solo a quel controllo: le attività già presenti nell’elenco restano invariate. Quando una nuova attività viene messa da parte per un momento più adatto, per esempio il riepilogo del mattino, viene indicato fino a quando: «1 attività in attesa fino a domani alle 08:30».

Tocca la riga per vedere ogni conversazione email, chat e notifica, con l’icona della relativa fonte: chi ha scritto, l’oggetto o le prime parole, e la nuova attività o il motivo per cui non ne serviva una, per esempio «Solo in Cc, risponde un collega» oppure «Riunione già fissata per giovedì». Una conversazione non mostra il motivo se il controllo ha dato una spiegazione vaga. Toccala per leggerla e vedere cosa è stato detto nel contesto.

Vengono mostrati i primi 10 risultati; tocca sotto per vedere gli altri. Un numero dopo un nome, per esempio (3), indica quanti nuovi messaggi ha quella chat. Una notifica Android relativa a un messaggio già presente nell’elenco viene mostrata una sola volta. La riga resta visibile per 12 ore dopo il controllo.

Viene conteggiata solo la posta che hai ricevuto. Le tue risposte vengono lette per il contesto e per le promesse, ma non sono nuova posta. Le email che The Machine invia a te, come il riepilogo del mattino o un avviso di correzione, non vengono mai lette né elencate. Le email relative alla fatturazione, alla prova gratuita o a un invito vengono lette normalmente.

## I pulsanti

Un’attività mostra il passaggio successivo, per esempio **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Vedi [Fallo](do-it.md) e [Posticipa](snooze.md).

In **Rivedi e invia**, la riga **A** indica dove viene inviato un messaggio in chat. Per prima cosa viene indicato se si tratta di un gruppo, con il nome e il numero di persone, per esempio «Gruppo WhatsApp · Team · 5 persone». In un thread Slack di un canale, sotto **Dove** compare il canale. In una chat privata compare la persona.

Quando un’attività è collegata a una conversazione di [Posta in arrivo](inbox.md), posticiparla posticipa anche la conversazione. Segnare come fatta l’ultima attività aperta segna come fatta anche la conversazione. Riaprire o riprendere l’attività annulla il posticipo della conversazione.

**Chiedi modifiche** indica cosa cambiare: come svolgere l’attività oppure, quando la bozza è pronta, cosa modificare al suo interno. Se lasci il testo a metà, lo ritrovi quando torni. **Annulla** lo elimina.

Dopo aver selezionato **Salva modifiche**, l’attività rimane dov’è e mostra la bozza attuale, sbiadita e aperta come l’hai lasciata. La modifica richiesta compare sotto **Applico la modifica…**, nel punto in cui l’hai scritta. **Invia** ricompare con la nuova bozza, che sostituisce quella precedente. Se la modifica non riesce, resta la vecchia bozza con una breve spiegazione.

Una bozza preparata può includere **Altro approccio** sotto. Aprilo per leggere una seconda bozza oppure mantieni la prima. Per sapere come usare la seconda bozza o chiedere una modifica, vedi [Fallo](do-it.md).

**Segna come fatto** indica che l’attività è stata gestita. Sul computer appare insieme agli altri pulsanti quando entrano su una riga. Sul telefono è visibile nelle attività pronte senza bozza o che ti fanno una domanda. Negli altri casi si trova in cima al menu **…**. L’attività viene rimossa subito dall’elenco e nel messaggio compare **Annulla**. Scorri via il messaggio oppure trascinalo fuori con il mouse per chiuderlo prima. La modifica resta.

Hai svolto l’attività altrove, per esempio rispondendo in Gmail o Slack o partecipando a una riunione? Per un giorno dopo **Segna come fatto**, la tua Machine collega all’attività ciò che hai fatto altrove: le tue email o i tuoi messaggi in chat alle persone coinvolte, oppure una riunione con loro a cui hai partecipato, sugli account dell’area Lavoro o Personale dell’attività. Non viene mostrato nell’attività. Fa parte della tua [esportazione delle informazioni](knowledge-export.md). **Annulla** o **Riapri** lo rimuove.

Per completarla in un altro modo, dillo nella **Chat** dell’attività. La risposta indica solo cosa è cambiato, per esempio il posticipo e fino a quando. Se non è stato possibile modificare qualcosa, come una scadenza, te lo dice.

Nel menu **…**:

- **Passa…**: affidala a un collega, a [Claude Code o Codex](hand-to-agent.md), oppure [chiedi a qualcuno di rivederla](ask-to-review.md).
- **Ripeti…**: l’attività [si ripresenta a intervalli regolari](recurring.md).
- **Non serve**: l’attività scompare. Se vuoi, puoi indicare il motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine ne tiene conto.

Tocca il titolo o **Nome** in **Dettagli** per rinominare l’attività. Puoi anche chiederlo nella chat, per esempio: «Rinominala …». Il titolo che scegli rimane.

**Riapri** ripristina un’attività chiusa. Può anche ricomparire da sola quando succede qualcosa di nuovo, per esempio quando arriva un nuovo messaggio, ma non dopo una tua risposta. In quel caso indica quando è ricomparsa e viene ordinata come nuova. La chat riprende dal punto in cui si era interrotta, anche dopo settimane.

Una bolletta che devi pagare tu, da qualsiasi paese, diventa un’attività con l’importo, la scadenza e i dati di pagamento indicati nella bolletta. Le bollette pagate automaticamente, per esempio con un addebito diretto o una carta registrata, non diventano attività. Se un’email successiva indica che è stata pagata, per esempio una conferma del mittente, l’attività si chiude da sola. **Annulla** la ripristina per un giorno.

Un’attività rilevante solo fino a un momento preciso, come una conferma da inviare prima di una riunione, si chiude da sola dopo quel momento. Passa a **Fatte / scartate** con la dicitura «Non serve più». **Annulla** la ripristina per un giorno.

Prima che un messaggio o un passaggio di consegne per qualcuno risulti pronto, la tua Machine controlla le chat recenti con le persone coinvolte, comprese quelle di gruppo, e aspetta che Slack le legga. Se un messaggio successivo indica che è già stato fatto, per esempio perché hai chiesto qualcosa e ti hanno risposto di sì, l’attività si chiude da sola. **Annulla** la ripristina per un giorno.

Se qualcun altro scrive nella stessa conversazione dopo la preparazione della bozza, **Invia** la blocca: «Non inviata: nuovo messaggio nella conversazione». L’attività mostra quel messaggio con **Leggila** e **Rifai per questo messaggio**. Premi di nuovo **Invia** per inviare la bozza così com’è.

Quando un messaggio più recente cambia i piani, per esempio una festa si sposta in un altro luogo o una prenotazione viene annullata, The Machine aggiorna le attività da sola. Quelle ancora rilevanti seguono il nuovo piano. Quelle che non richiedono più alcuna azione passano a **Fatte / scartate** con la dicitura «Non serve». La chat indica «Aggiornamento:» e spiega il motivo. **Annulla** le ripristina per un giorno.

La prima volta che usi le attività, un breve suggerimento mostra le azioni principali: **Chiedi modifiche** e **Non serve**, e ricorda che non viene inviato nulla finché non premi **Invia**. Il suggerimento scompare definitivamente dopo che usi il relativo pulsante o premi ×.

Il primo giorno, in cima ad Attività trovi un saluto e il nome della persona che aspetta da più tempo una tua risposta. La sua risposta viene preparata per prima, così è pronta quando arrivi.

Ogni attività inizia con il titolo. La riga sotto indica a chi si riferisce, l’organizzazione se pertinente (non solo perché qualcuno ci lavora), il progetto, Lavoro o Personale e quando è arrivata. Tocca un nome per aprire la pagina della persona nel Graph.

Se il Graph ha una foto o un logo, viene mostrato accanto al nome o all’organizzazione; altrimenti compaiono le iniziali. I loghi difficili da leggere in piccolo, per esempio bianchi su sfondo trasparente o con una scritta larga, vengono sostituiti dall’iniziale.

A volte una riga discreta indica cosa non si sa, per esempio «Ultimo contatto 12 giorni fa via email; nessuna novità». Compare se l’ultimo contatto è vecchio o senza risposta e indica i canali non collegati, come WhatsApp. La tua Machine dice cosa non sa invece di tirare a indovinare.

Quando viene indicato un canale non collegato, accanto compare Connetti per aprire la relativa connessione.

Il titolo descrive cosa bisogna fare e cambia solo se cambia l’attività. Un’attività completata mantiene il titolo e indica sotto come si è conclusa, per esempio «Fatto: Sam l’ha firmato martedì».

Sopra la bozza, una riga in grigio indica il messaggio da cui proviene, con il logo del servizio. Toccalo per aprire la conversazione nella stessa finestra di Posta in arrivo: una chat a cui puoi rispondere come chat, usando il campo di testo, oppure un’email visualizzata come thread con **Rispondi** sotto. La bozza mostra il logo della destinazione, così capisci subito se si tratta di una risposta Slack o di un’email.

Se la bozza tiene conto di un contributo ricevuto altrove, per esempio il suggerimento di un collega su Slack, una riga lo segnala, per esempio «Basata sul messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. Scompare quando un aggiornamento sostituisce la bozza.

Una chat (Slack, WhatsApp, Telegram, Intercom…) mostra un’unica conversazione, dalla più vecchia alla più recente: prima i messaggi precedenti a quello a cui si riferisce l’attività, poi le risposte. In WhatsApp, Telegram o Signal i tuoi messaggi sono sulla destra, come nell’app.

I messaggi relativi all’attività sono contrassegnati con «Questa attività» e si aprono nella vista, in una chat o in un thread email. **Mostra messaggi precedenti** o lo scorrimento verso l’alto aggiunge i messaggi più vecchi. Il resto di un’email viene raccolto sopra e sotto il messaggio. **Torna all’attività**, nel menu **⋮** e contrassegnato da una freccia indietro, chiude la conversazione e riporta all’attività.

In una conversazione email o WhatsApp, usa la graffetta, incolla uno screenshot nella risposta o trascina i file nella conversazione. Vedi [Posta in arrivo](inbox.md#open-and-reply).

Se la conversazione è in Posta in arrivo, **Apri in Posta in arrivo** nel menu **⋮** la apre sullo stesso messaggio. Usa il pulsante Indietro del browser per tornare all’attività.

In un’email di solo testo, i messaggi più vecchi citati vengono raccolti sotto **•••**, come in Gmail. Premilo per mostrarli. I link e gli indirizzi vengono visualizzati come link, mai come testo grezzo `<mailto:…>`.

Puoi leggere e scorrere un’email mentre le immagini sono ancora in caricamento.

Per i titoli lunghi delle conversazioni, i nomi dei mittenti e le tabelle larghe, vedi [Posta in arrivo](inbox.md#open-and-reply).

Un messaggio si apre nello stesso modo dalla ricerca, dal Graph, dalle risposte di Ask o dall’ultimo controllo, con l’etichetta «Questo messaggio» o «Nuovi messaggi».

**Apri in Gmail**, nel menu **⋮** in alto a destra, apre l’email nell’account Gmail a cui è arrivata. Su Android si apre nell’app Gmail, se è installata.

I **Dettagli** di un’email mostrano solo le informazioni non presenti nell’intestazione, come gli indirizzi Cc completi, Bcc o un indirizzo diverso per le risposte. Se non c’è altro da aggiungere, non vengono mostrati.

Una risposta in un thread Slack mostra anche cosa è stato detto prima dell’inizio del thread. **Apri in Slack** o l’app usata per il messaggio si trova nel menu **⋮**.

**Dettagli** mostra il nome, il progetto e l’area, che puoi modificare toccandoli, la tua ultima nota e il risultato di un agente di programmazione. Il titolo apre la chat. Un’attività completata rimane compatta; il messaggio da cui proviene si trova in **Dettagli**.

Un’attività «In attesa di» collega il tuo ultimo messaggio alla persona da cui aspetti una risposta, per esempio «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** sul computer, **+** sul telefono oppure `N`) aggiunge un’attività per qualsiasi cosa. La creazione non invia nulla. Se non selezioni **Lavoro** o **Personale**, l’attività viene assegnata all’area giusta in base alle persone coinvolte e all’argomento. Cerca anche l’email a cui fa seguito, comprese quelle meno recenti.

Se chiudi la finestra prima di aggiungerla, il testo e le scelte ti aspettano la prossima volta. I file non vengono conservati. **Scarta** nel messaggio li rimuove.

- **Scadenza**: scrivi un giorno o un orario, per esempio «domani», «ven prossimo», «3 nov», «14» o «tra 2 ore». Puoi usare anche la tua lingua. L’icona del calendario offre alcune scelte rapide e **Scegli una data**.
- **Si ripete**: l’attività si ripresenta a intervalli regolari. Vedi [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende interessate, fino a un massimo di 5.
- Icona del messaggio: allega il messaggio a cui si riferisce l’attività: un’email, un messaggio di Slack, Teams, WhatsApp, Telegram o qualsiasi altro messaggio presente in The Machine. Cerca per testo o mittente. Ogni risultato indica la fonte, il mittente e l’ora.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file nel modulo. Sul telefono, tocca la fotocamera accanto per scattare una foto. Puoi aggiungere fino a 5 file, come nella chat (vedi [Aggiungere file](card-chat.md#add-files)). Tocca × per rimuovere un file.

I file restano associati all’attività e The Machine li legge mentre ci lavora. Puoi aggiungere solo i file: The Machine crea l’attività a partire da un PDF o da un file di testo. Una foto appare come immagine in miniatura. Tocca l’immagine per vederla a grandezza naturale.
