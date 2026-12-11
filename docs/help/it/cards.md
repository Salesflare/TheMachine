---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per il tuo via libera. Ecco cosa significano le varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: a2eab6dd955c0f8f
---
La tua Machine legge tutto ciò che arriva e crea un’attività solo quando qualcosa richiede il tuo intervento. Un’attività per ogni questione, anche se riguarda più messaggi.

## Dove trovi le attività

La pagina **Attività** le raggruppa così:

- **Appena fatto**: in cima, l’ultimo passaggio che hai confermato, come l’invio di un modulo o la risoluzione di un problema, è andato a buon fine mentre eri via. Resta lì finché non tocchi **Ho capito**, per non più di un giorno, e ricevi una notifica anche sul telefono.
- **Per te**: tutto ciò che aspetta il tuo intervento, prima le attività in scadenza entro domani. Ognuna indica **Preparata** (una bozza o un risultato è pronto, e **Fallo** o **Invia** lo porta a termine), **Serve il tuo intervento** (prima serve una tua decisione o una risposta; se il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi fornire, come un prezzo, un’informazione o una scelta, sotto il titolo trovi una riga che spiega cosa manca), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per un briefing di una riunione o il riepilogo giornaliero, una riga che indica che è solo da leggere e non c’è nulla da fare (**Fatto** la rimuove).
- **Più vecchie**: attività senza novità da una settimana, raccolte in un gruppo chiuso (più avanti).
- **In attesa di altri**: attività il cui prossimo passaggio spetta a qualcun altro, raccolte in un gruppo chiuso (più avanti).
- **Torna più tardi**: attività posticipate, messaggi [da inviare più tardi](send-later.md) e attività senza risposta a **Serve ancora?** (più avanti).
- **Promesse**: ciò che hai promesso e ciò che gli altri hanno promesso a te. Vedi [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività concluse, dalla più recente, con l’orario di completamento, per esempio «Fatto 5 minuti fa». Le attività che sembrano già concluse sono contrassegnate con **Sembra fatto**.

Dopo l’invio, una breve nota indica dove è finita l’attività, per esempio «Inviato. Spostata in Fatte.» oppure «Inviato. Spostata in Più tardi fino a lunedì». Se la risposta si limita a promettere di fare il lavoro, come «Te lo invio entro martedì», l’attività resta aperta: «Inviato. Lasciata aperta». **Apri** ti porta all’attività. Cerca un’attività per titolo o per destinatario, anche in Più tardi e Fatte.

In **Per te** compaiono prima le attività scadute o in scadenza entro domani, poi le domande del tuo Fleet, quindi i promemoria di una bacheca e infine il resto. All’interno di ogni gruppo, le più recenti compaiono per prime. Un’attività mantiene la sua posizione mentre la tua Machine la prepara e quando è completata: cambia solo il contrassegno. Negli altri gruppi aperti, compaiono prima le attività scadute o in scadenza entro domani, poi le altre dalla più recente. Anche la barra laterale mantiene lo stesso ordine.

**Sembra fatto** significa che la tua Machine vede l’attività come completata, per esempio «PR #3451 integrata», ma non è ancora stata chiusa. **Riapri** la rimette nell’elenco e la tua Machine ne fa tesoro. Queste attività non risultano mai in ritardo. Se un messaggio ne conferma il completamento, si chiude da sola dopo un giorno e mostra **Annulla**. Altrimenti resta in attesa che tu scelga **Segna come fatto**.

Anche un’attività che hai già gestito tu, per esempio rispondendo in Gmail o Slack, si chiude da sola. Una risposta che dice che un file è allegato quando non lo è, invece, non la chiude.

Se un messaggio arriva da un indirizzo che somiglia a quello di una persona che conosci, per esempio sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo segnala chiaramente: «Questo non è Sam Lee». Mostra la persona con il suo indirizzo, mai con il nome usato nel messaggio. La tua Machine verifica il messaggio con la persona all’indirizzo che hai già, mai con chi l’ha scritto.

Un’attività che aspetta ancora qualcun altro, per esempio una revisione o una risposta, indica il passaggio con **In attesa di:**. Si trova in **In attesa di altri**, in un gruppo chiuso sopra Torna più tardi, finché un nuovo messaggio non la riporta nell’elenco. Lo stesso vale dopo che hai fatto una domanda: l’attività torna la mattina prima della scadenza, alla scadenza se è più tardi oggi oppure la mattina successiva se la scadenza è già passata. Indica anche chi deve ancora rispondere.

Quando un’attività riguarda un risultato che deve fornire qualcun altro, come un contratto firmato, **Dettagli** lo mostra alla voce **Fatto quando**. Inviare la tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non conferma il risultato. A quel punto si chiude da sola e mostra il risultato e **Annulla**. Se non arriva nulla entro il momento in cui è ora di sollecitare, l’attività torna con **Scrivi un breve sollecito** nella chat. Per modificare cosa conta come completamento, scrivilo nella chat.

Prima di chiudersi, la tua Machine confronta il risultato con quanto concordato nella conversazione, per esempio il prezzo, il testo o il link che hai inviato. L’attività si chiude solo se corrispondono, e la tua Machine indica cosa ha controllato. Se qualcosa non corrisponde, se hanno saltato la tua approvazione o se una tua parte dello scambio è ancora aperta, l’attività torna nell’elenco e spiega il motivo.

Se la risposta è già presente in un’altra attività, per esempio una risposta che stavi aspettando, si chiude invece l’attività in attesa, che rimanda all’altra e mostra **Annulla**. Così una risposta corrisponde a una sola attività.

Se il risultato sarà pubblicato su una pagina web pubblica indicata nei messaggi, come un articolo che riporta il tuo nome, al momento di sollecitare la tua Machine controlla quella pagina. Se il risultato è presente e non lo era quando l’attività ha iniziato ad aspettare, lo verifica allo stesso modo prima di chiudere l’attività. Si limita a leggere la pagina, come farebbe chiunque, e non invia mai nulla.

Se il risultato non compare sulla pagina e la scadenza è ancora futura, la tua Machine controlla di nuovo la pagina la mattina dopo la scadenza. Altrimenti l’attività torna come prima, con la dicitura «Controllata» o «Impossibile aprire» e la pagina nella chat.

Un’attività senza novità da una settimana passa da Per te a **Più vecchie**, così, dopo qualche giorno di assenza, trovi prima quelle nuove. Per novità si intende un nuovo messaggio o un’azione che hai fatto sull’attività, come un messaggio in chat, una modifica o un posticipo. Aprirla e basta non conta.

Le attività urgenti, in scadenza a breve o con un invio in corso restano in Per te. **Scarta tutto** contrassegna come non necessarie tutte le attività in Più vecchie dopo una sola conferma, come fa **Non serve** una alla volta, e mostra **Annulla**. Se arriva una novità su un’attività, torna in Per te.

Un’attività che nessuno ha toccato per una settimana chiede una volta: **Serve ancora?** **Non serve** la chiude e mostra **Annulla**. **Tieni** la mantiene e non lo chiederà più. Se non rispondi per un’altra settimana, l’attività viene raccolta in Torna più tardi e non viene più conteggiata sul numero dell’icona dell’app né nel riepilogo del mattino. Aprirla, inviare un messaggio in chat, modificarla, posticiparla o ricevere un nuovo messaggio la fa tornare nell’elenco.

Una volta a settimana, un progetto inattivo e senza attività aperte può generare un’attività con un prossimo passaggio specifico, fino a tre a settimana. Vedi [Progetti](projects.md).

Quando nulla richiede il tuo intervento, la tua Machine si riposa e l’elenco resta vuoto. Durante un controllo si riattiva e te lo segnala. Se un controllo non è riuscito o è in ritardo, la riga lo indica e mostra **Controlla ora**.

I filtri **Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. Sul telefono e sul computer trovi la stessa selezione. Quando è attivo Lavoro o Personale, **Mostra tutto** torna a tutte le attività. Un avviso sulla tua Machine, per esempio un componente che continua a riavviarsi, non è né Lavoro né Personale e compare solo in Tutti.

La riga in cima all’elenco passa direttamente anche all’altro filtro: in **Solo personale**, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco indica il tuo ultimo riepilogo del mattino o della sera e cosa conteggia, per esempio **Riepilogo di ieri sera** · 12 fatte, 3 aperte. Tocca la riga per rileggere il riepilogo, con **Copia** per copiarlo dove vuoi. Dopo averlo aperto o aver toccato la sua **×**, resta disponibile su tutti i tuoi dispositivi fino al riepilogo successivo.

Se non c’è un riepilogo recente, compare **Oggi finora**: cosa è stato completato oggi e cosa è ancora aperto, per Lavoro e Personale o solo per il filtro selezionato.

Un’attività di un progetto mostra il nome del progetto sotto il titolo. Toccalo per aprire il progetto. **Progetto** in **Dettagli** permette di cambiarlo o rimuoverlo. Vedi [Le attività di un progetto](projects.md#a-project-s-to-dos).

**Area** in **Dettagli** sposta un’attività nell’altra area. Si spostano anche i contenuti che può leggere e da cui può inviare. **Annulla** sulla nota la riporta dov’era.

Quando un’attività ha bisogno dell’altra area per proseguire e tutti i messaggi da cui proviene si trovano lì, si sposta e prosegue da sola. Altrimenti mostra **Sposta in Lavoro** e non sposta nulla finché non lo tocchi. Un’attività che hai aggiunto senza scegliere Lavoro o Personale viene spostata da sola quando trova la sua area. Fino ad allora non è assegnata né a Lavoro né a Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui proviene. Se ha bisogno di altri messaggi dell’altra area, te lo chiede con **Usa questa email per questa attività**. Una casella di lavoro che hai etichettato come Personale conta come Personale. Le email di un’altra delle tue aziende finiscono nelle attività di quell’azienda. Un’attività che riguarda la tua vita privata, per esempio un familiare che scrive al tuo indirizzo di lavoro, è Personale fin dall’inizio.

Un’attività di lavoro che arriva su un account personale, per esempio un cliente su WhatsApp, un ordine nella tua casella personale o una [promessa](promises.md) di lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato tu resta sempre dove l’hai messa. Lavoro o Personale stabilisce dove compare l’attività e con chi viene condivisa, mai dove risponde: la risposta va sempre nella conversazione originale, anche dopo uno spostamento, a meno che tu non scelga un altro modo.

Un’attività Personale di questo tipo risponde comunque dall’indirizzo di lavoro che ha ricevuto l’email e non compare mai in un Fleet di lavoro o nel Graph del team.

Se ci sono due o più attività in attesa, **Scorri** nell’intestazione di Per te le mostra una alla volta, nell’ordine dell’elenco, con ogni bozza per intero e le opzioni **Invia** o **Fallo**, **Chiedi modifiche**, **Fatto**, **Posticipa** e **Salta**.

Fatto la contrassegna come completata e passa alla successiva, con Annulla. Su un computer, Invio invia ciò che è sullo schermo, `C` chiede modifiche, `D` la contrassegna come completata, `S` la posticipa, `→` la salta ed Esc interrompe. Nell’intestazione trovi una stima della durata al tuo ritmo, per esempio «circa 2 min».

**Chiedi modifiche** apre un campo al posto dei pulsanti. Ctrl+Invio (⌘Invio su Mac) invia il testo che hai scritto, mentre Esc torna all’attività. A quel punto l’attività mostra **Riscrittura…** insieme alle tue indicazioni. Puoi premere Invio per passare oltre mentre viene riscritta. Quando la nuova bozza è pronta, torna in fondo al percorso e mostra **Nuova bozza**.

Anche un’attività che ti fa una domanda fa parte del percorso: **Rispondi** invia la tua risposta. Le attività ancora in preparazione si aggiungono quando sono pronte. Alla fine trovi il conteggio di ciò che è stato inviato o chiuso e di ciò che è ancora in preparazione.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. I nuovi messaggi di WhatsApp, Telegram e Signal arrivano entro circa 15 secondi. Controlla i messaggi ricevuti quando ce ne sono 40 in attesa o quando il messaggio più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, da 00:00 a 06:30, i controlli si fermano. I nuovi messaggi vengono comunque letti e conservati, poi controllati tutti insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Connessioni, sotto Controlli, compare «Controlli in pausa per la notte, ripresa alle 06:30». Se di notte fai clic, scrivi o scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono normalmente finché non ti assenti per un’ora. **Controlla ora** avvia sempre un controllo immediato.

**Controlla ora** legge subito tutte le fonti. Se non ci sono attività aperte, tocca la riga della tua Machine per visualizzare **Dettagli**, che apre Controlli sotto Connessioni. Se ci sono attività aperte, su computer trovi l’opzione in cima. La riga breve compare solo mentre è in corso un controllo o quando un controllo non è riuscito o è in ritardo. Puoi anche chiedere in chat.

LinkedIn, X e Salesflare seguono i propri tempi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, sopra le attività compare una riga con ciò che ha trovato in tutte le fonti lette, per esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» oppure «· 2 nuove attività». La riga riguarda solo quel controllo: le attività già presenti nell’elenco restano invariate. Se una nuova attività viene tenuta in attesa di un momento più adatto, per esempio il riepilogo del mattino, la riga indica fino a quando: «1 attività in attesa fino a domani alle 08:30».

Tocca la riga per vedere ogni conversazione email, chat e notifica, con l’icona della fonte: chi ha scritto, l’oggetto o le prime parole e la nuova attività oppure il motivo per cui non ne serviva una, per esempio «Solo in Cc, risponde un collega» o «Riunione già fissata per giovedì». Una conversazione non mostra il motivo se il controllo ha restituito solo una spiegazione generica. Tocca un elemento per leggerlo insieme al contesto.

Vengono mostrati i primi 10 elementi. Tocca sotto per visualizzare gli altri. Un numero dopo un nome, come (3), indica quanti nuovi messaggi ci sono in quella chat. Una notifica Android relativa a un messaggio già elencato compare una sola volta. La riga resta visibile per 12 ore dopo il controllo.

Vengono conteggiate solo le email che hai ricevuto. Le tue risposte vengono lette per il contesto e per le promesse, ma non sono considerate nuove email. Le email che la tua Machine invia a te, come il riepilogo del mattino o un avviso di correzione, non vengono mai lette né elencate. Le email sulla fatturazione, sulla prova o su un invito vengono lette normalmente.

## I pulsanti

Un’attività mostra il prossimo passaggio, come **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Vedi [Fallo](do-it.md) e [Posticipa](snooze.md).

**Chiedi modifiche** ti permette di indicare cosa cambiare: come svolgere l’attività oppure, quando una bozza è pronta, cosa modificare nella bozza. Se lasci il testo a metà, lo ritrovi quando torni. **Annulla** lo elimina.

**Segna come fatto** indica che l’attività è stata gestita. Su computer compare insieme agli altri pulsanti, se c’è spazio su una sola riga. Sul telefono è visibile per un’attività pronta senza bozza o che ti fa una domanda; negli altri casi si trova in cima al menu **…**. L’attività lascia subito l’elenco e il messaggio mostra **Annulla**. Per chiuderla prima, scorri via il messaggio o trascinalo fuori con il mouse. La modifica resta salvata.

Hai già fatto il lavoro altrove, per esempio rispondendo in Gmail o Slack o partecipando a una riunione? Per un giorno dopo **Segna come fatto**, la tua Machine collega all’attività ciò che hai fatto altrove: la tua email o il tuo messaggio in chat alle persone coinvolte oppure una riunione a cui hai partecipato, sugli account della sezione Lavoro o Personale. Non compare nell’attività. Fa parte della tua [esportazione delle conoscenze](knowledge-export.md). **Annulla** o **Riapri** lo rimuove.

Per completarla in un altro modo, scrivilo nella **Chat** dell’attività. La risposta indica solo cosa è cambiato, per esempio il posticipo e fino a quando. Se non è stato possibile modificare qualcosa, come una scadenza, te lo dice.

Nel menu **…**:

- **Passa…**: assegna l’attività a un collega, a [Claude Code o Codex](hand-to-agent.md) oppure [chiedi a qualcuno di rivederla](ask-to-review.md).
- **Ripeti…**: l’attività [torna con regolarità](recurring.md).
- **Non serve**: l’attività viene rimossa. Se vuoi, puoi indicare il motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine ne fa tesoro.

Tocca il titolo o **Nome** in **Dettagli** per rinominare l’attività, oppure chiedilo nella chat, per esempio «Rinominala …». Il titolo che scegli resta invariato.

**Riapri** rimette nell’elenco un’attività chiusa. Può tornare anche da sola quando succede qualcosa di nuovo, per esempio un nuovo messaggio da parte loro, ma non quando rispondi tu. In quel caso mostra quando è tornata e viene ordinata come nuova. La chat riprende da dove si era interrotta, anche dopo settimane.

Una bolletta che devi pagare tu, da qualsiasi paese, diventa un’attività con importo, scadenza e dati di pagamento riportati nella bolletta. Non succede con le bollette pagate automaticamente, per esempio con un addebito diretto o una carta salvata. Quando un’email successiva conferma il pagamento, per esempio un messaggio del mittente che conferma di aver ricevuto il pagamento, l’attività si chiude da sola. **Annulla** la riapre per un giorno.

Un’attività che serve solo fino a un certo momento, per esempio una conferma prima di una riunione, si chiude da sola una volta passato quel momento. Viene spostata in **Fatte / scartate** con la dicitura «Non serve più». **Annulla** la riapre per un giorno.

Prima di indicare come pronta una risposta o un passaggio di consegne, la tua Machine controlla le chat recenti che hai con le persone coinvolte, comprese le chat di gruppo, e aspetta che Slack le legga. Se un messaggio successivo mostra che l’attività è già stata completata, per esempio perché qualcuno ha ricevuto una richiesta e ha risposto di sì, si chiude da sola. **Annulla** la riapre per un giorno.

Se qualcun altro ha scritto nella stessa conversazione dopo la creazione della bozza, **Invia** la mette in attesa: «Non inviata: nuovo messaggio nella conversazione». L’attività mostra quel messaggio con **Leggila** e **Rifai per questo messaggio**. Premi di nuovo **Invia** per inviare la bozza così com’è.

Quando un messaggio più recente cambia i piani, per esempio una festa viene spostata in un altro locale o una prenotazione viene annullata, The Machine aggiorna da sola le attività. Se un’attività serve ancora, segue i nuovi piani. Se non resta nulla da fare, viene spostata in **Fatte / scartate** con la dicitura «Non serve». La chat mostra «Aggiornamento:» e il motivo, mentre **Annulla** la riapre per un giorno.

Nelle prime attività compare un breve suggerimento con le azioni principali: **Chiedi modifiche** e **Non serve**. Ti ricorda anche che non parte nulla finché non premi **Invia**. Il suggerimento scompare definitivamente quando usi il relativo pulsante o premi ×.

Il primo giorno, in cima ad Attività trovi un messaggio di benvenuto che indica chi aspetta da più tempo una tua risposta. La risposta viene preparata per prima, così è pronta al tuo arrivo.

Ogni attività inizia con il titolo. La riga sotto indica chi riguarda, l’organizzazione se pertinente (non solo perché una persona ci lavora), il progetto, Lavoro o Personale e quando è arrivata. Tocca un nome per aprire la relativa pagina nel Graph.

Se nel Graph è disponibile, accanto al nome di una persona o di un’organizzazione compare la foto o il logo; altrimenti compaiono le iniziali. Se un logo è poco leggibile in piccolo, per esempio perché è bianco su sfondo trasparente o perché è un logotipo largo, al suo posto compare l’iniziale.

A volte una riga discreta indica cosa non si sa, per esempio «Ultimo contatto 12 giorni fa via email, nessun aggiornamento da allora». Compare quando l’ultimo contatto con la persona è vecchio o senza risposta, e indica i canali non collegati, come WhatsApp. La tua Machine dice cosa non sa invece di tirare a indovinare.

Quando viene indicato un canale non collegato, tocca **Connetti** accanto al suo nome per aprire la connessione.

Il titolo indica cosa c’è da fare e cambia solo se cambia l’attività. Un’attività completata mantiene il titolo e mostra sotto come si è conclusa, per esempio «Fatto: Sam l’ha firmato martedì».

Sopra la bozza, una riga in caratteri chiari indica il messaggio da cui proviene, con il logo del servizio. Tocca la riga per aprire la conversazione nella stessa finestra di Posta in arrivo: una chat che puoi continuare direttamente nella chat, con il campo di testo, oppure un’email aperta nella conversazione, con **Rispondi** sotto. La bozza mostra il logo della destinazione, così vedi subito se è una risposta Slack o un’email.

Se la bozza tiene conto del contributo di qualcuno altrove, per esempio un suggerimento di un collega su Slack, una riga lo indica, per esempio «In base al messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. Scompare quando un aggiornamento sostituisce la bozza.

Una chat (Slack, WhatsApp, Telegram, Intercom…) mostra un’unica conversazione, dalla più vecchia: prima i messaggi precedenti a quello a cui si riferisce l’attività, poi le risposte. In WhatsApp, Telegram o Signal i tuoi messaggi compaiono a destra, come nell’app.

I messaggi dell’attività sono contrassegnati con «Questa attività» e si aprono nella vista, nella chat e nella conversazione email. **Mostra messaggi precedenti** o lo scorrimento verso l’alto aggiunge i messaggi più vecchi. In un’email, il resto della conversazione è raccolto sopra e sotto il messaggio. **Torna all’attività**, indicato da una freccia indietro nel menu **⋮**, chiude la conversazione e mostra l’attività.

In una conversazione email o WhatsApp, usa la graffetta, incolla uno screenshot nella risposta oppure trascina i file nella conversazione. Vedi [Posta in arrivo](inbox.md#open-and-reply).

Se la conversazione è in Posta in arrivo, **Apri in Posta in arrivo** nel menu **⋮** la apre sullo stesso messaggio. Usa il pulsante Indietro del browser per tornare all’attività.

In un’email di testo semplice, i messaggi precedenti citati vengono raccolti dietro **•••**, come in Gmail. Toccalo per mostrarli. I link e gli indirizzi si leggono come link, mai come testo `<mailto:…>` non formattato.

Puoi leggere e scorrere un’email mentre le immagini sono ancora in caricamento.

Puoi aprire un messaggio allo stesso modo dalla ricerca, dal Graph, dalle risposte di Chiedi o dall’ultimo controllo. È contrassegnato con «Questo messaggio» oppure «Nuovi messaggi».

**Apri in Gmail**, nel menu **⋮** in alto a destra, apre l’email nell’account Gmail a cui è arrivata. Su Android si apre nell’app Gmail, se è installata.

I **Dettagli** di un’email mostrano solo le informazioni non presenti nell’intestazione, come gli indirizzi completi in Cc, i destinatari in Ccn o un indirizzo di risposta diverso. Se non c’è altro da aggiungere, non compare nulla.

Una risposta in un thread Slack mostra anche cosa è stato detto prima dell’inizio del thread. **Apri in Slack** o l’app del messaggio si trovano nel menu **⋮**.

**Dettagli** mostra il nome, il progetto, l’area (tocca uno di questi elementi per modificarlo), la tua ultima nota e il risultato di un agente di programmazione. Tocca il titolo per aprire la chat. Un’attività completata resta breve; il messaggio da cui proviene si trova in **Dettagli**.

Un’attività «In attesa di» rimanda al tuo ultimo messaggio alla persona, quello a cui stai aspettando risposta: «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** su computer, **+** sul telefono o `N`) aggiunge un’attività per qualsiasi cosa. Crearla non invia nulla. Se non selezioni **Lavoro** o **Personale**, viene assegnata all’area giusta in base a chi riguarda e all’argomento. Trova anche l’email a cui fa seguito, comprese quelle più vecchie.

Se chiudi il modulo prima di aggiungere l’attività, ritrovi il testo e le scelte la volta successiva, ma non i file. **Scarta** nel messaggio li rimuove.

- **Scadenza**: inserisci un giorno o un orario, per esempio «domani», «ven prossimo», «3 nov», «14» o «tra 2 ore», anche nella tua lingua. L’icona del calendario offre alcune opzioni rapide e **Scegli una data**.
- **Si ripete**: l’attività torna con regolarità. Vedi [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende a cui si riferisce, fino a 5.
- Icona del messaggio: allega il messaggio a cui si riferisce, come un’email, un messaggio Slack, Teams, WhatsApp, Telegram o qualsiasi altro messaggio disponibile nella tua Machine. Cerca per testo o mittente. Ogni risultato mostra la fonte, il mittente e la data.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file nel modulo. Sul telefono, la fotocamera accanto scatta una foto. Puoi aggiungere fino a 5 file, come nella chat (vedi [Aggiungi file](card-chat.md#add-files)). Tocca × per rimuovere un file.

I file restano nell’attività e la tua Machine li legge mentre ci lavora. Puoi aggiungere anche solo dei file: ricava l’attività da un PDF o da un file di testo. Una foto viene mostrata come anteprima: toccala per vederla a dimensione intera.
