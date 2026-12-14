---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per il tuo sì. Ecco cosa significano le varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 175705e6ca77ddb6
---
La tua Machine legge tutte le novità e crea un’attività solo quando serve il tuo intervento. Una sola attività per ogni questione, indipendentemente dal numero di messaggi.

## Dove trovi le attività

La pagina **Attività** le raggruppa:

- **Appena fatto**: in cima, l’ultimo passaggio che hai confermato, come un modulo o una segnalazione, è andato a buon fine mentre non c’eri. Resta qui finché non tocchi **Ho capito**, per un massimo di un giorno. Ricevi una notifica anche sul telefono.
- **Per te**: tutto quello che aspetta il tuo intervento, a partire da ciò che scade entro domani. Ogni attività indica **Preparata** (una bozza o un risultato è pronto e **Fallo** o **Invia** lo porta a termine), **Serve il tuo intervento** (prima serve una tua decisione o risposta; se il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi dare, come un prezzo, un dato o una scelta, una riga sotto il titolo spiega cosa serve), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per un briefing di riunione o il riepilogo giornaliero, una riga che indica che devi solo leggere, senza fare altro (**Fatto** la rimuove).
- **Più vecchie**: attività raccolte, senza novità da una settimana (vedi sotto).
- **In attesa di altri**: attività raccolte in cui il prossimo passaggio spetta a qualcun altro (vedi sotto).
- **Torna più tardi**: attività posticipate, messaggi che [verranno inviati più tardi](send-later.md) e attività senza risposta a **Serve ancora?** (vedi sotto).
- **Promesse**: ciò che hai promesso e ciò che gli altri hanno promesso a te. Vedi [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività completate, dalla più recente, con l’ora del completamento, per esempio «Fatto 5 minuti fa». Le attività che sembrano già completate sono contrassegnate con **Sembra fatto**.

A volte un’attività preparata include una breve nota su una scelta fatta dalla tua Machine, per esempio perché ha selezionato un orario diverso. Tocca la nota per leggere il messaggio precedente o vedere cosa ha imparato la tua Machine. I normali passaggi non hanno note. Usa le fonti dell’area a cui appartiene l’attività e non include quelle mantenute private.

Dopo l’invio, una breve nota indica dove è finita l’attività, per esempio «Inviata. Spostata in Fatte» o «Inviata. Spostata in Più tardi fino a lunedì». Una risposta che promette soltanto di fare il lavoro, come «Te lo invio entro martedì», lascia aperta l’attività: «Inviata. Lasciata aperta». **Apri** ti porta all’attività. La ricerca trova le attività per titolo o per destinatario, anche in Più tardi e Fatte.

**Per te** mostra prima le attività scadute o in scadenza entro domani, poi le domande del tuo Fleet, quindi i promemoria di una bacheca e infine il resto. All’interno di ogni gruppo, le più recenti vengono prima. Un’attività resta al suo posto mentre la tua Machine la prepara e quando è completata: cambia solo la sua indicazione di stato. Negli altri gruppi aperti, le attività scadute o in scadenza entro domani vengono prima, seguite dalle più recenti. La barra laterale mantiene lo stesso ordine.

Subito dopo le attività in scadenza a breve vengono quelle più importanti; per ultime, quelle che stanno perdendo rilevanza. La tua Machine lo stabilisce in base a ciò che già sa: quanto è importante, se hai fatto una promessa, se c’è una scadenza entro la settimana, quanto sei in contatto con le persone coinvolte e se l’attesa peggiora la situazione o rende l’attività meno rilevante. Non devi configurare nulla e non ci sono costi aggiuntivi per l’IA.

Con gli [obiettivi](dashboard.md) attivi, un’attività che ti aiuta a raggiungere un obiettivo viene prima delle altre che non sono in scadenza a breve. Sotto trovi **Aiuta:** e il nome dell’obiettivo.

**Sembra fatto** significa che la tua Machine ha trovato un indizio che il lavoro è stato completato. Finché l’attività è ancora aperta, **Riapri** la rimette nell’elenco e la tua Machine ne tiene conto. Queste attività non risultano mai in ritardo. Quando un messaggio indica che il lavoro è concluso, l’attività si chiude da sola dopo un giorno e puoi usare **Annulla**. Altrimenti, aspetta che tu selezioni **Segna come fatto**.

Se un messaggio indica che il lavoro era già stato completato prima della prima notifica programmata, l’attività si chiude con **Annulla** e la notifica viene annullata.

Anche un’attività che hai già gestito, per esempio rispondendo in Gmail o Slack, si chiude da sola. Se una risposta dice che è allegato un file, ma il file non c’è, l’attività non si chiude.

Se un messaggio proviene da un indirizzo che somiglia a quello di una persona che conosci, per esempio sam@acme-corp.example al posto di sam@acmecorp.example, l’attività lo segnala chiaramente: «Non è Sam Lee». La persona viene indicata con il suo indirizzo, mai con il nome che ha usato. La tua Machine verifica il messaggio con la persona all’indirizzo che hai già, mai con chi l’ha scritto.

Un’attività ancora in attesa di qualcun altro, per esempio una revisione o una risposta, indica il passaggio con **In attesa di:**. Resta raccolta in **In attesa di altri**, sopra Torna più tardi, finché un nuovo messaggio non la riporta tra le attività. Lo stesso vale dopo che hai risposto con una domanda: l’attività torna la mattina prima della scadenza, alla scadenza se è più tardi nella stessa giornata, oppure la mattina successiva se la scadenza è già passata. Indica anche chi deve ancora rispondere.

Se l’attività riguarda un risultato che deve fornire qualcun altro, come un contratto firmato, **Dettagli** lo indica alla voce **Fatto quando**. Inviare la tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non segnala il risultato. A quel punto si chiude da sola e mostra il risultato, con **Annulla**. Se non arriva nulla entro il momento in cui è ora di sollecitare, l’attività torna con **Scrivi un breve sollecito** nella chat. Per cambiare i criteri di completamento, scrivilo nella chat.

Prima di chiudersi, la tua Machine confronta il risultato con quanto concordato nella conversazione, per esempio il prezzo, il testo o il link che hai inviato. L’attività si chiude solo se corrispondono, e indica cosa ha controllato. Se qualcosa è diverso, se hanno saltato la tua approvazione o se una tua parte dello scambio è ancora in sospeso, l’attività torna e spiega il motivo.

Se la risposta è già presente in un’altra attività, per esempio una risposta a un messaggio inviato, si chiude quella in attesa e rimanda all’altra, con **Annulla**. Così una risposta corrisponde a una sola attività.

Se il risultato deve comparire su una pagina web pubblica indicata nei messaggi, per esempio un articolo che ti menziona, la tua Machine la legge quando arriva il momento di sollecitare. Se la pagina lo mostra e non lo mostrava quando l’attività è entrata in attesa, viene controllata allo stesso modo prima della chiusura. La tua Machine si limita a leggere la pagina, come farebbe chiunque, e non invia nulla.

Se la pagina non mostra il risultato e la scadenza non è ancora passata, la tua Machine la legge di nuovo la mattina dopo la scadenza. Altrimenti, l’attività torna come prima, con «Verificato» o «Impossibile aprire» e la pagina nella chat.

Un’attività senza novità da una settimana passa da Per te a **Più vecchie**, così dopo qualche giorno di assenza trovi prima quelle nuove. Non ci sono novità se non è arrivato un nuovo messaggio e non hai fatto nulla sull’attività, per esempio inviare un messaggio in chat, modificarla o posticiparla. Aprirla non conta.

Le attività urgenti, quelle in scadenza a breve e quelle con un invio in corso restano in Per te. Lo stesso vale per quelle importanti, che peggiorano con l’attesa, per cui hai fatto una promessa o che aiutano a raggiungere un obiettivo, a meno che non stiano perdendo rilevanza. **Scarta tutto** contrassegna come non necessarie tutte le attività in Più vecchie dopo una sola conferma. Puoi anche farlo una per volta con **Non serve**. In entrambi i casi puoi usare **Annulla**. Se arriva una novità, l’attività torna in Per te.

Se nessuno ha toccato un’attività per una settimana, compare una volta la domanda **Serve ancora?**. **Non serve** la chiude, con la possibilità di usare **Annulla**. **Tieni** la mantiene e la domanda non compare più. Se non rispondi per un’altra settimana, l’attività viene raccolta in Torna più tardi e non viene più conteggiata sul badge dell’app né nel riepilogo del mattino. Se la apri, invii un messaggio in chat, la modifichi, la posticipi o ricevi un nuovo messaggio, torna tra le attività.

Una volta alla settimana, un progetto rimasto inattivo e senza attività aperte può ricevere un’attività con un solo passaggio successivo specifico, per un massimo di tre a settimana. Vedi [Progetti](projects.md).

Quando non c’è nulla che richiede il tuo intervento, la tua Machine si riposa e l’elenco resta vuoto. Mentre controlla, si riattiva e te lo segnala. Se un controllo non è riuscito o è in ritardo, la riga lo indica e mostra **Controlla ora**.

Le voci **Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. Sul telefono e sul computer viene mantenuta la stessa scelta. Quando è attivo Lavoro o Personale, **Mostra tutto** torna alla vista completa. Un avviso sulla tua Machine, per esempio un componente che continua a riavviarsi, non è né di Lavoro né Personale e compare solo in Tutti.

Anche la riga in cima all’elenco passa direttamente all’altra vista: quando è attivo **Solo personale**, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco indica il tuo ultimo riepilogo del mattino o della sera e cosa conteggiava, per esempio **Riepilogo di ieri sera** · 12 completate, 3 aperte. Tocca la riga per rileggere il riepilogo, con **Copia** per incollarlo dove vuoi. Quando lo apri o tocchi la sua **×**, resta visibile su tutti i tuoi dispositivi fino al riepilogo successivo.

Se non c’è un riepilogo recente, compare **Oggi finora**: cosa è stato completato oggi e cosa è ancora aperto, per Lavoro e Personale oppure solo per la vista selezionata.

Un’attività di un progetto mostra il nome del progetto sotto il titolo. Toccalo per aprire il progetto. **Progetto** in **Dettagli** permette di cambiarlo o rimuoverlo. Vedi [Le attività di un progetto](projects.md#a-project-s-to-dos).

**Area** in **Dettagli** sposta un’attività nell’altra area. Con l’attività si spostano anche le fonti che può leggere e da cui può inviare messaggi. **Annulla** nella nota la riporta indietro.

Se per continuare un’attività serve l’altra area e tutti i messaggi da cui proviene sono già lì, viene spostata automaticamente e il lavoro prosegue. Altrimenti compare **Sposta in Lavoro** e nulla si sposta finché non lo tocchi. Un’attività che hai creato senza scegliere Lavoro o Personale viene spostata automaticamente quando trova la sua area. Fino ad allora non appartiene né a Lavoro né a Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui proviene. Quando ha bisogno di altri messaggi dell’altra area, chiede con **Usa questa email per questa attività**. Una casella di lavoro che hai etichettato come Personale viene considerata personale. Le email di un’altra tua azienda finiscono nelle attività di quell’azienda. Un’attività sulla tua vita privata, per esempio un messaggio di famiglia inviato al tuo indirizzo di lavoro, è Personale fin dall’inizio.

Il lavoro che ti arriva su un account personale, come un cliente su WhatsApp, un ordine nella casella personale o una [promessa](promises.md) di lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato tu resta sempre dove l’hai messa. Lavoro o Personale stabilisce dove viene mostrata e con chi è condivisa, mai dove risponde: la risposta va sempre nella conversazione di origine, anche dopo uno spostamento, a meno che tu non scelga un altro modo.

Un’attività Personale di questo tipo risponde comunque dall’indirizzo di lavoro che ha ricevuto l’email e non compare mai in un Fleet di lavoro né nel Graph del team.

Se ci sono due o più attività in attesa, **Scorri** nell’intestazione di Per te le mostra una alla volta, nell’ordine dell’elenco, con ogni bozza per intero e i pulsanti **Invia** o **Fallo**, **Chiedi modifiche**, **Fatto**, **Posticipa** e **Salta**.

Fatto la contrassegna come completata e passa alla successiva, con Annulla. Sul computer, Invio invia ciò che è sullo schermo, `C` chiede modifiche, `D` la contrassegna come completata, `S` la posticipa, `→` la salta ed Esc interrompe. L’intestazione indica quanto tempo serve al tuo ritmo, per esempio «circa 2 min».

**Chiedi modifiche** apre un campo al posto dei pulsanti. Ctrl+Invio (⌘Invio su Mac) invia il testo che hai scritto, mentre Esc torna all’attività. L’attività mostra **Riscrittura…** insieme alle tue parole; Invio passa alla successiva mentre il testo viene riscritto. Quando la nuova bozza è pronta, torna in fondo alla sequenza con l’etichetta **Nuova bozza**.

Se sotto il campo viene suggerita una modifica, toccala per richiederla subito.

Anche un’attività che ti fa una domanda compare nella sequenza: **Rispondi** invia la tua risposta. Le attività ancora in preparazione si aggiungono appena sono pronte. Alla fine, il conteggio indica cosa è stato inviato o chiuso e cosa è ancora in preparazione.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. I nuovi messaggi WhatsApp, Telegram e Signal arrivano in circa 15 secondi. La tua Machine controlla i nuovi messaggi quando ce ne sono 40 in attesa oppure quando il messaggio più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, da 00:00 a 06:30, i controlli si interrompono: i nuovi messaggi vengono comunque letti e salvati, poi controllati insieme alle 06:30. Così le attività sono pronte prima del riepilogo del mattino. In Connessioni, la voce Controlli indica «In pausa per la notte, recupero alle 06:30». Se di notte fai clic, scrivi o scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono come di consueto finché non resti inattivo per un’ora. **Controlla ora** avvia sempre un controllo immediato.

**Controlla ora** legge subito tutte le fonti. Se non hai attività aperte, tocca la riga della tua Machine per vederla, con **Dettagli**, che apre Controlli in Connessioni. Se hai attività aperte, trovi il controllo in cima alla pagina sul computer. La riga compare solo mentre è in corso un controllo, oppure se uno non è riuscito o è in ritardo. Puoi anche chiedere in chat.

LinkedIn, X e Salesflare seguono i propri ritmi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, sopra le attività compare una riga con i risultati di tutte le fonti lette, per esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» oppure «· 2 nuove attività». Si riferisce solo a quel controllo: le attività già presenti nell’elenco restano invariate. Se una nuova attività viene messa in attesa di un momento più adatto, per esempio il riepilogo del mattino, la riga indica fino a quando: «1 attività in attesa fino a domani alle 08:30».

Tocca la riga per vedere ogni conversazione email, chat e notifica, con l’icona del servizio di origine: chi ha scritto, l’oggetto o le prime parole e la nuova attività oppure il motivo per cui non ne serviva una, per esempio «Solo in Cc, risponde un collega» o «Riunione già fissata per giovedì». Una conversazione non mostra il motivo se il controllo ne ha indicato uno generico. Tocca un elemento per leggerlo e vedere il contesto.

Vengono mostrati i primi 10 elementi. Tocca sotto per vedere gli altri. Un numero dopo un nome, per esempio (3), indica quanti nuovi messaggi ha quella chat. Una notifica Android su un messaggio già presente nell’elenco compare una sola volta. La riga resta visibile per 12 ore dopo il controllo.

Vengono conteggiate solo le email che hai ricevuto. Le tue risposte vengono lette per avere contesto e registrare le promesse, ma non sono nuove email. Le email della tua Machine, come il riepilogo del mattino o un avviso di correzione, non vengono mai lette né mostrate. Le email sulla fatturazione, sulla prova o su un invito vengono lette come di consueto.

## I pulsanti

Un’attività mostra il prossimo passaggio, per esempio **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Vedi [Fallo](do-it.md) e [Posticipa](snooze.md).

Quando un’attività è collegata a una conversazione della [Posta in arrivo](inbox.md), posticiparla posticipa anche la conversazione. Contrassegnare come completata l’ultima attività aperta contrassegna come completata anche la conversazione. Riaprire o riprendere l’attività riporta anche la conversazione.

**Chiedi modifiche** indica cosa cambiare: come svolgere l’attività oppure, quando una bozza è pronta, cosa modificare al suo interno. Se lasci il testo a metà, lo ritrovi quando torni. **Annulla** lo elimina.

Una bozza preparata può mostrare **Altro approccio** sotto di sé. Aprilo per leggere la seconda bozza oppure tieni la prima. Vedi [Fallo](do-it.md) per sapere come usare la seconda bozza o chiedere una modifica.

**Segna come fatto** indica che l’attività è stata gestita. Sul computer compare con gli altri pulsanti quando c’è spazio su una riga. Sul telefono è visibile nelle attività pronte senza bozza o che ti fanno una domanda; altrimenti si trova in cima al menu **…**. L’attività scompare subito dall’elenco e compare un messaggio con **Annulla**. Scorri il messaggio per chiuderlo oppure trascinalo con il mouse. La modifica resta salvata.

L’hai fatto altrove, per esempio rispondendo in Gmail o Slack o partecipando a una riunione? Per un giorno dopo **Segna come fatto**, la tua Machine collega all’attività ciò che hai fatto altrove: un’email o un messaggio in chat che hai inviato alle persone coinvolte, oppure una riunione a cui hai partecipato con loro, sugli account del lato Lavoro o Personale. Non viene mostrato nell’attività. Fa parte della tua [esportazione delle conoscenze](knowledge-export.md). **Annulla** o **Riapri** lo rimuove.

Per farla completare in un altro modo, scrivilo nella **Chat** dell’attività. La risposta indica solo cosa è cambiato, per esempio un posticipo e fino a quando. Se non è stato possibile cambiare qualcosa, per esempio la scadenza, te lo dice.

Nel menu **…**:

- **Passa…**: affidala a un collega, a [Claude Code o Codex](hand-to-agent.md), oppure [chiedi a qualcuno di rivederla](ask-to-review.md).
- **Ripeti…**: l’attività [torna con una certa frequenza](recurring.md).
- **Non serve**: l’attività scompare. Se vuoi, puoi scegliere il motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine ne tiene conto.

Tocca il titolo o **Nome** in **Dettagli** per rinominarla, oppure chiedilo nella chat, per esempio: «Rinominala …». Il titolo che scegli resta invariato.

**Riapri** riporta un’attività chiusa tra quelle aperte. Può riaprirsi anche da sola quando succede qualcosa di nuovo, per esempio se ricevi un nuovo messaggio dalla persona coinvolta, ma non quando rispondi tu. In quel caso indica quando è tornata e viene ordinata come nuova. La chat riprende da dove si era interrotta, anche dopo settimane.

Una fattura che devi pagare tu, da qualunque paese provenga, diventa un’attività con l’importo, la data di scadenza e i dati di pagamento riportati nella fattura. Le fatture pagate automaticamente, per esempio con addebito diretto o una carta registrata, non diventano attività. Quando un’email successiva conferma il pagamento, per esempio perché il mittente dice di averlo ricevuto, l’attività si chiude da sola. **Annulla** la riapre per un giorno.

Un’attività utile solo fino a un certo momento, per esempio una conferma da inviare prima di una riunione, si chiude da sola dopo quel momento. Passa a **Fatte / scartate** con la dicitura «Non serve più». **Annulla** la riapre per un giorno.

Prima che un messaggio o un passaggio di consegne per qualcuno risulti pronto, la tua Machine controlla le chat recenti con le persone coinvolte, comprese le chat di gruppo, e aspetta che Slack le legga. Se un messaggio successivo mostra che l’attività è già stata completata, per esempio perché è stata fatta una richiesta e la risposta è stata sì, si chiude da sola. **Annulla** la riapre per un giorno.

Se qualcun altro scrive nella stessa conversazione dopo che la bozza è stata preparata, **Invia** la mette in attesa: «Non inviata: nuovo messaggio nella conversazione». L’attività mostra il messaggio con **Leggila** e **Rifai per questo messaggio**. Premi di nuovo **Invia** per inviare la bozza così com’è.

Quando un messaggio più recente cambia i piani, per esempio una festa si sposta in un’altra sede o una prenotazione viene annullata, The Machine aggiorna da sola le attività. Quelle ancora utili seguono i nuovi piani. Quelle che non richiedono più nulla passano a **Fatte / scartate** con la dicitura «Non serve». La chat spiega «Aggiornamento:» e il motivo. **Annulla** le riapre per un giorno.

Nelle prime attività compare un breve suggerimento con le azioni principali: **Chiedi modifiche** e **Non serve**, e un promemoria che nulla viene inviato finché non premi **Invia**. Il suggerimento scompare definitivamente quando usi il pulsante corrispondente o premi ×.

Il primo giorno, in cima ad Attività compare un saluto che indica chi aspetta da più tempo una tua risposta. La risposta viene preparata per prima, così è pronta al tuo arrivo.

Ogni attività inizia con il titolo. La riga sotto indica a chi si riferisce, l’organizzazione se pertinente (non solo perché una persona ci lavora), il progetto, Lavoro o Personale e quando è arrivata. Tocca un nome per aprire la relativa pagina in Graph.

Se Graph ha la foto o il logo di una persona o di un’organizzazione, lo mostra. Altrimenti mostra le iniziali. Se un logo è difficile da leggere in piccolo, per esempio perché è bianco su sfondo trasparente o è un marchio lungo, viene mostrata anche l’iniziale.

A volte una riga discreta indica cosa non si sa, per esempio «Ultimo contatto 12 giorni fa via email; nessun aggiornamento». Compare quando l’ultimo contatto risale a tempo fa o non ha ricevuto risposta, e indica i canali non collegati, come WhatsApp. La tua Machine dice cosa non sa invece di fare supposizioni.

Se viene indicato un canale non collegato, **Connetti** accanto al suo nome apre la connessione.

Il titolo spiega cosa bisogna fare e cambia solo quando cambia l’attività. Un’attività completata mantiene il titolo e mostra sotto come si è conclusa, per esempio «Fatto: Sam ha firmato martedì».

Sopra la bozza, una riga discreta indica il messaggio da cui proviene, con il logo del servizio. Tocca la riga per aprire la conversazione nella stessa finestra della Posta in arrivo: una chat a cui puoi rispondere direttamente, con il campo di testo, oppure un’email nella sua conversazione, con **Rispondi** sotto. La bozza mostra il logo del servizio a cui verrà inviata, così capisci subito se è una risposta su Slack o un’email.

Se la bozza riprende il contributo di qualcuno in un’altra conversazione, per esempio un suggerimento di un collega su Slack, una riga lo indica, per esempio «Basata sul messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. Scompare quando un aggiornamento sostituisce la bozza.

Una chat (Slack, WhatsApp, Telegram, Intercom…) mostra una conversazione intera, dalla più vecchia alla più recente: i messaggi precedenti a quello a cui si riferisce l’attività e le risposte successive. In WhatsApp, Telegram o Signal, i tuoi messaggi sono a destra, come nell’app.

I messaggi dell’attività sono contrassegnati con «Questa attività» e vengono aperti nella vista, nella chat e nella conversazione email. **Mostra messaggi precedenti**, o scorrendo verso l’alto, aggiunge i messaggi più vecchi. Un’email mostra il resto della conversazione raccolto sopra e sotto. **Torna all’attività**, contrassegnato da una freccia indietro nel menu **⋮**, chiude la conversazione e mostra l’attività.

In una conversazione email o WhatsApp, usa la graffetta, incolla uno screenshot nella risposta oppure trascina i file nella conversazione. Vedi [Posta in arrivo](inbox.md#open-and-reply).

Se la conversazione è nella Posta in arrivo, **Apri in Posta in arrivo** nel menu **⋮** la apre sullo stesso messaggio. Usa il pulsante Indietro del browser per tornare all’attività.

In un’email in testo semplice, i messaggi precedenti citati vengono raccolti dietro **•••**, come in Gmail. Toccalo per leggerli. I link e gli indirizzi vengono mostrati come link, mai come testo grezzo `<mailto:…>`.

Puoi leggere e scorrere un’email mentre le immagini si caricano.

Vedi [Posta in arrivo](inbox.md#open-and-reply) per i titoli lunghi delle conversazioni, i nomi dei mittenti e le tabelle larghe.

Puoi aprire un messaggio allo stesso modo dalla ricerca, da Graph, dalle risposte di Ask o dall’ultimo controllo. È contrassegnato con «Questo messaggio» (o «Nuovi messaggi»).

**Apri in Gmail**, nel menu **⋮** in alto a destra, apre l’email nell’account Gmail a cui è arrivata. Su Android, se hai l’app Gmail, la apre lì.

I **Dettagli** di un’email mostrano solo le informazioni che non compaiono nell’intestazione, come gli indirizzi Cc completi, Ccn o un indirizzo di risposta diverso. Se non c’è altro da aggiungere, la sezione non compare.

Una risposta in una conversazione Slack mostra anche i messaggi precedenti all’inizio della conversazione. **Apri in Slack** o l’app del messaggio si trova nel menu **⋮**.

**Dettagli** mostra il nome, il progetto e l’area (tocca una voce per cambiarla), la tua ultima nota e il risultato di un agente di programmazione. Il titolo apre la chat. Un’attività completata resta breve; il messaggio da cui proviene si trova in **Dettagli**.

Un’attività «In attesa di» collega il tuo ultimo messaggio alla persona da cui aspetti una risposta, per esempio: «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** sul computer, **+** sul telefono o `N`) crea un’attività per qualsiasi cosa. Crearla non invia nulla. Se non scegli **Lavoro** o **Personale**, viene assegnata all’area corretta in base a chi e a cosa riguarda. Trova anche l’email a cui fa seguito, comprese quelle più vecchie.

Se chiudi il modulo prima di aggiungere l’attività, ritrovi il testo e le scelte la volta successiva. I file non vengono conservati. **Scarta** nel messaggio li rimuove.

- **Scadenza**: inserisci un giorno o un orario, per esempio «domani», «ven prossimo», «3 nov», «14:00» o «tra 2 ore», anche nella tua lingua. L’icona del calendario mostra alcune scelte rapide e **Scegli una data**.
- **Si ripete**: l’attività torna con una certa frequenza. Vedi [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende a cui si riferisce, fino a un massimo di 5.
- Icona del messaggio: allega il messaggio a cui si riferisce, come un’email, un messaggio Slack, Teams, WhatsApp, Telegram o qualsiasi altro messaggio accessibile alla tua Machine. Cerca per testo o mittente. Ogni risultato mostra la fonte, il mittente e la data.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file nel modulo. Sul telefono, la fotocamera accanto scatta una foto. Puoi aggiungere fino a 5 file, come nella chat (vedi [Aggiungi file](card-chat.md#add-files)). × rimuove un file.

I file restano associati all’attività e The Machine li legge mentre ci lavora. Puoi aggiungere solo i file: la tua Machine crea l’attività in base a un PDF o a un file di testo. Una foto viene mostrata come immagine piccola. Tocca per vederla a grandezza naturale.
