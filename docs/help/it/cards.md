---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per il tuo sì. Ecco cosa significano le varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 6f74043e9d608e5b
---
La tua Machine legge tutto ciò che arriva e crea un’attività solo quando serve il tuo intervento. Una sola attività per ogni questione, anche se riguarda più messaggi.

## Dove trovi le attività

La pagina **Attività** le organizza così:

- **Appena fatto**: in cima trovi l’ultimo passaggio che hai confermato, come l’invio di un modulo o la risoluzione di un problema, completato mentre non c’eri. Resta lì finché non tocchi **Ho capito**, per non più di un giorno, e arriva anche una notifica sul telefono.
- **Per te**: tutto quello che aspetta una tua risposta, con prima ciò che scade entro domani. Ogni attività indica **Preparata** (una bozza o un risultato è pronto e **Fallo** o **Invia** lo porta a termine), **Serve il tuo intervento** (prima serve una tua decisione o una risposta; se il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi fornire, come un prezzo, un dato o una scelta, una riga sotto il titolo ti spiega cosa), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per il riepilogo di una riunione o il riepilogo giornaliero, una riga che dice che è solo da leggere e non c’è niente da fare (**Fatto** la rimuove).
- **Più vecchie**: attività senza novità da una settimana, raccolte in un gruppo chiuso (più avanti).
- **In attesa di altri**: attività in cui il prossimo passo spetta a qualcun altro, raccolte in un gruppo chiuso (più avanti).
- **Torna più tardi**: attività posticipate, messaggi che [partono più tardi](send-later.md) e attività senza risposta a **Serve ancora?** (più avanti).
- **Promesse**: ciò che hai promesso e ciò che gli altri hanno promesso a te. Vedi [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività completate, dalla più recente, con l’ora in cui sono state completate, per esempio «Fatto 5 minuti fa». Le attività che sembrano già completate sono contrassegnate con **Sembra fatto**.

Dopo l’invio, una breve nota indica dove è finita l’attività, per esempio «Inviato. Spostato in Fatto.» oppure «Inviato. Spostato in Più tardi fino a lunedì». Se la risposta promette solo di svolgere il lavoro, per esempio «Te lo mando entro martedì», l’attività resta aperta: «Inviato. Lasciato aperto». **Apri** ti porta all’attività. La ricerca trova le attività per titolo o per destinatario, anche in Più tardi e Fatto.

In **Per te** vengono prima le attività scadute o in scadenza entro domani, poi le domande del tuo Fleet, quindi i promemoria di una bacheca e infine il resto. All’interno di ogni gruppo, l’ordine è dalla più recente. Un’attività resta al suo posto mentre la tua Machine la prepara e quando è completata: cambia solo il contrassegno. Negli altri gruppi aperti, prima vengono quelle scadute o in scadenza entro domani, poi le più recenti. La barra laterale mantiene lo stesso ordine.

**Sembra fatto** significa che la tua Machine rileva che l’attività è stata completata, per esempio «PR #3451 unita», ma non è ancora stata chiusa. **Riapri** la rimette nell’elenco e la tua Machine ne tiene conto. Queste attività non risultano mai in ritardo. Se il contrassegno compare su un messaggio, l’attività si chiude automaticamente dopo un giorno e puoi usare **Annulla**. Negli altri casi resta in attesa che tu scelga **Segna come completata**.

Anche un’attività che hai già gestito tu, per esempio rispondendo in Gmail o Slack, si chiude automaticamente. Se una risposta dice che è allegato un file ma il file non c’è, l’attività non si chiude.

Se un messaggio arriva da un indirizzo che somiglia soltanto a quello di una persona che conosci, per esempio sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo dice chiaramente: «Non è Sam Lee». La persona viene mostrata con il suo indirizzo, mai con il nome che ha usato. La tua Machine verifica il messaggio con la persona associata all’indirizzo che hai già, mai con chi l’ha scritto.

Un’attività ancora in attesa di qualcun altro, per esempio una revisione o una risposta, indica il passaggio con **In attesa di:**. Rimane in **In attesa di altri**, nel gruppo chiuso sopra Torna più tardi, finché un nuovo messaggio non la riporta tra le attività aperte. Lo stesso succede dopo che hai risposto con una domanda: l’attività torna la mattina prima della scadenza, alla scadenza se è più tardi in giornata oppure la mattina successiva se la scadenza è già passata. Indica anche chi deve ancora rispondere.

Quando un’attività riguarda un risultato che deve fornire qualcun altro, per esempio un contratto firmato, in **Dettagli** trovi il risultato indicato in **Fatto quando**. L’invio della tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non conferma il risultato, poi si chiude automaticamente e mostra il risultato, con **Annulla**. Se non arriva nulla entro il momento in cui è il caso di sollecitare, l’attività riappare con **Scrivi un breve sollecito** nella chat. Per cambiare cosa conta come completamento, scrivilo nella chat.

Prima di chiuderla, la tua Machine confronta il risultato con quanto concordato nella conversazione, per esempio il prezzo, il testo o il link che hai inviato. La chiude solo se corrispondono e indica cosa ha verificato. Se qualcosa è diverso, se hanno saltato la tua approvazione o se la tua parte dello scambio è ancora aperta, l’attività riappare e spiega perché.

Se la risposta è già associata a un’altra attività, per esempio una risposta che hai ricevuto, si chiude invece l’attività in attesa e rimanda all’altra, con **Annulla**. Così una risposta genera una sola attività.

Quando il risultato deve comparire su una pagina web pubblica indicata nei messaggi, per esempio un articolo che ti menzionerà, la tua Machine legge quella pagina quando arriva il momento di sollecitare. Se il risultato è visibile e non lo era quando l’attività è entrata in attesa, lo verifica allo stesso modo prima di chiuderla. Legge soltanto la pagina, come farebbe chiunque, e non invia nulla.

Se il risultato non compare sulla pagina e la scadenza non è ancora passata, la pagina viene letta di nuovo la mattina successiva alla scadenza. Altrimenti l’attività torna come prima, con «Controllato» o «Impossibile aprire» e la pagina nella chat.

Un’attività senza novità per una settimana passa da Per te a **Più vecchie**, così dopo qualche giorno di assenza trovi prima quelle nuove. Per novità si intende un nuovo messaggio o qualcosa che hai fatto sull’attività, come scrivere in chat, modificarla o posticiparla. Aprirla soltanto non conta.

Le attività urgenti, quelle in scadenza a breve e quelle con un invio in corso restano in Per te. **Scarta tutto** contrassegna tutte le attività in Più vecchie come non necessarie con una sola conferma, proprio come fa **Non serve** per le singole attività. Puoi usare **Annulla**. Se arriva una novità, l’attività torna in Per te.

Se nessuno interviene su un’attività per una settimana, compare una volta la domanda **Serve ancora?**. **Non serve** la chiude, con **Annulla**. **Tieni** la lascia aperta e la domanda non ricompare. Se per un’altra settimana non arriva risposta, l’attività viene raccolta in Torna più tardi e non viene più conteggiata sul badge dell’app né nel riepilogo del mattino. Aprirla, scrivere un messaggio in chat, modificarla, posticiparla o ricevere un nuovo messaggio la riporta tra le attività aperte.

Una volta a settimana, un progetto rimasto fermo e senza attività aperte può generare un’attività con un prossimo passo preciso, al massimo tre volte a settimana. Vedi [Progetti](projects.md).

Quando niente richiede il tuo intervento, la tua Machine riposa e l’elenco resta vuoto. Durante un controllo si attiva e ti avvisa. Se un controllo non è riuscito o è in ritardo, la riga lo segnala e mostra **Controlla ora**.

Le opzioni **Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. Sul telefono e sul computer trovi la stessa scelta. Quando è selezionato Lavoro o Personale, **Mostra tutto** torna alla vista completa. Un avviso sulla tua Machine, per esempio un componente che continua a riavviarsi, non è né Lavoro né Personale e compare solo in Tutti.

La riga in cima all’elenco permette anche di passare direttamente all’altra vista: in **Solo personale**, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco mostra il nome dell’ultimo riepilogo del mattino o della sera e cosa ha conteggiato, per esempio **Riepilogo di ieri sera** · 12 completate, 3 aperte. Tocca la riga per rileggere il riepilogo, con **Copia** per incollarlo dove vuoi. Quando lo apri o tocchi la sua **×**, resta disponibile su tutti i tuoi dispositivi fino al riepilogo successivo.

Se non c’è un riepilogo recente, viene mostrato **Oggi finora**: cosa è stato completato oggi e cosa è ancora aperto, per Lavoro e Personale oppure solo per la vista selezionata.

Un’attività associata a un progetto mostra il nome del progetto sotto il titolo. Toccalo per aprire il progetto. **Progetto** in **Dettagli** permette di cambiarlo o rimuoverlo. Vedi [Le attività di un progetto](projects.md#a-project-s-to-dos).

**Area** in **Dettagli** sposta un’attività nell’altra area. Si spostano con lei anche le fonti da cui può leggere e a cui può inviare. **Annulla** nella nota la riporta indietro.

Se un’attività ha bisogno dell’altra area per proseguire e tutti i messaggi da cui proviene sono già lì, si sposta automaticamente e continua. Altrimenti mostra **Sposta in Lavoro** e non si sposta finché non la tocchi. Un’attività che hai aggiunto senza scegliere Lavoro o Personale si sposta da sola quando trova l’area giusta. Fino ad allora non è né Lavoro né Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui proviene. Se ha bisogno di altri messaggi dell’altra area, te lo chiede con **Usa questa email per questa attività**. Una casella di lavoro che hai contrassegnato come Personale conta come Personale. Le email di un’altra tua azienda finiscono nelle attività di quell’azienda, mentre un’attività che riguarda la tua vita privata, come un familiare che scrive al tuo indirizzo di lavoro, è Personale fin dall’inizio.

Il lavoro che ti arriva su un account personale, per esempio un cliente su WhatsApp, un ordine nella casella personale o una [promessa](promises.md) di lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato tu resta sempre dove l’hai messa. Lavoro o Personale determina dove compare l’attività e con chi viene condivisa, mai dove invia la risposta: la risposta va sempre nella conversazione originale, anche dopo uno spostamento, a meno che tu non scelga un altro modo.

Un’attività Personale di questo tipo risponde comunque dall’indirizzo di lavoro a cui è arrivata l’email e non compare mai in un Fleet di lavoro o nel Graph del team.

Se hai almeno due attività in attesa, **Scorri** nell’intestazione di Per te le mostra una alla volta, nell’ordine dell’elenco, con ogni bozza completa e le opzioni **Invia** o **Fallo**, **Chiedi modifiche**, **Posticipa** e **Salta**. Sul computer, Invio invia ciò che vedi, `S` posticipa, `→` salta e Esc interrompe. L’intestazione indica quanto tempo serve al tuo ritmo, per esempio «circa 2 min».

Alla fine viene conteggiato ciò che è stato inviato o chiuso e ciò che è ancora in preparazione.

Le attività che ti fanno una domanda sono escluse da entrambe le opzioni: aspettano una tua risposta, non un tocco.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. Controlla i nuovi messaggi quando ne sono in attesa 40 oppure quando il messaggio più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, dalle 00:00 alle 06:30, i controlli si fermano: i nuovi messaggi vengono comunque letti e conservati, poi controllati insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Connessioni, la sezione Controlli mostra «In pausa per la notte, recupera alle 06:30». Se di notte fai clic, scrivi o scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono normalmente finché non ti assenti per un’ora. **Controlla ora** avvia sempre un controllo immediato.

**Controlla ora** legge subito tutte le fonti. Se non hai attività aperte, tocca la riga della tua Machine per visualizzarla insieme a **Dettagli**, che apre Controlli in Connessioni. Se ci sono attività aperte, l’opzione si trova in cima alla pagina sul computer. La riga breve compare solo durante un controllo o quando uno non è riuscito o è in ritardo. Puoi anche chiederlo in chat.

LinkedIn, X e Salesflare seguono i propri tempi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, sopra le attività compare una riga che riassume cosa è stato trovato in tutte le fonti lette, per esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» oppure «· 2 nuove attività». Si riferisce solo a quel controllo: le attività già presenti nell’elenco restano invariate. Se una nuova attività viene tenuta da parte per un momento più adatto, come il riepilogo del mattino, la riga indica fino a quando: «1 attività in attesa fino a domani alle 08:30».

Tocca la riga per vedere ogni thread email, chat e notifica con l’icona della relativa fonte: chi ha scritto, l’oggetto o le prime parole e la nuova attività oppure il motivo per cui non serviva farne una, per esempio «Solo in Cc, risponde un collega» o «Riunione già fissata per giovedì». Se il controllo ha restituito solo un motivo generico, il thread non ne mostra uno specifico. Tocca un thread per leggerlo insieme ai messaggi della conversazione.

Vengono mostrati i primi 10 risultati. Toccando sotto, puoi vedere gli altri. Un numero dopo un nome, come (3), indica quanti nuovi messaggi ci sono in quella chat. Una notifica Android per un messaggio già nell’elenco compare una sola volta. La riga resta visibile per 12 ore dopo il controllo.

Vengono conteggiate solo le email che hai ricevuto. Le tue risposte vengono lette per fornire contesto e tenere traccia delle promesse, ma non sono nuove email. Le email che The Machine invia a te, come il riepilogo del mattino o una notifica di correzione, non vengono mai lette né elencate. Le email sulla fatturazione, sulla prova o su un invito vengono lette normalmente.

## I pulsanti

Un’attività mostra il prossimo passo, per esempio **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Vedi [Fallo](do-it.md) e [Posticipa](snooze.md).

**Chiedi modifiche** ti permette di indicare cosa cambiare: come svolgere l’attività oppure, quando la bozza è pronta, cosa cambiare al suo interno. Se lasci il testo a metà, lo ritrovi quando torni; **Annulla** lo elimina.

**Segna come completata** indica che hai finito. Sul computer appare insieme agli altri pulsanti, se c’è spazio su una riga. Sul telefono è visibile nelle attività pronte senza bozza o in quelle che ti chiedono qualcosa; altrimenti si trova in cima a **…**. L’attività esce subito dall’elenco e nel messaggio compare **Annulla**. Per chiuderla prima, scorri il messaggio via oppure trascinalo fuori con il mouse. La modifica resta.

Hai svolto l’attività altrove, per esempio rispondendo in Gmail o Slack o partecipando a una riunione? Per un giorno dopo **Segna come completata**, la tua Machine collega all’attività ciò che hai fatto altrove: le tue email o i tuoi messaggi in chat ai partecipanti oppure una riunione a cui hai partecipato con loro, sugli account dell’area Lavoro o Personale dell’attività. Non lo mostra sull’attività. Fa parte della tua [esportazione dei dati](knowledge-export.md). **Annulla** o **Riapri** lo rimuove.

Per completare l’attività in un altro modo, scrivilo nella sua **Chat**. La risposta indica solo cosa è cambiato, per esempio un rinvio e fino a quando. Se non è stato possibile cambiare qualcosa, come una scadenza, te lo dice.

In **…**:

- **Passa…**: assegnala a un collega, a [Claude Code o Codex](hand-to-agent.md) oppure [chiedi a qualcuno di rivederla](ask-to-review.md).
- **Ripeti…**: l’attività [torna con regolarità](recurring.md).
- **Non serve**: l’attività viene rimossa. Se vuoi, puoi indicare il motivo: **Non pertinente**, **Fatti sbagliati** oppure **Già gestito**. La tua Machine ne tiene conto.

Tocca il titolo o **Nome** in **Dettagli** per rinominarla, oppure chiedilo nella chat, per esempio «Rinominala in …». Il titolo che scegli resta.

**Riapri** riporta un’attività chiusa nell’elenco. Può anche riapparire automaticamente quando succede qualcosa di nuovo, per esempio quando ricevi un nuovo messaggio da qualcuno, ma non quando rispondi tu. In tal caso indica quando è tornata e viene ordinata come nuova. La chat riprende da dove si era interrotta, anche dopo settimane.

Una fattura che devi pagare personalmente, di qualsiasi paese, diventa un’attività con l’importo, la data di scadenza e i dati di pagamento riportati nella fattura. Non succede per le fatture pagate automaticamente, per esempio con addebito diretto o carta salvata. Se un’email successiva conferma il pagamento, per esempio perché il mittente conferma di averlo ricevuto, l’attività si chiude automaticamente. **Annulla** la ripristina per un giorno.

Un’attività che serve solo fino a un momento preciso, come una conferma prima di una riunione, si chiude automaticamente una volta passato quel momento. Passa in **Fatte / scartate** con la dicitura «Non serve più». **Annulla** la ripristina per un giorno.

Prima che un messaggio o un passaggio a qualcun altro risulti pronto, la tua Machine controlla le chat recenti con le persone coinvolte, comprese quelle di gruppo, e aspetta che Slack le legga. Se un messaggio successivo mostra che l’attività è già stata completata, per esempio perché qualcuno ha ricevuto una richiesta e ha risposto di sì, si chiude automaticamente. **Annulla** la ripristina per un giorno.

Se qualcun altro scrive nella stessa conversazione dopo la creazione della bozza, **Invia** la mette in attesa: «Non inviato: nuovo messaggio nel thread». L’attività mostra quel messaggio con **Leggila** e **Rifai per questo messaggio**. Premi di nuovo **Invia** per inviare la bozza così com’è.

Quando un messaggio più recente cambia i piani, per esempio una festa si sposta in un’altra sede o una prenotazione viene annullata, The Machine aggiorna le attività automaticamente. Quelle ancora utili seguono il nuovo piano. Quelle che non richiedono più alcuna azione passano in **Fatte / scartate** con la dicitura «Non serve»; la chat indica «Aggiornamento:» e il motivo. **Annulla** le ripristina per un giorno.

Nelle prime attività compare un breve suggerimento sulle azioni principali: **Chiedi modifiche** e **Non serve**, e sul fatto che nulla viene inviato finché non premi **Invia**. Il suggerimento scompare definitivamente quando usi il relativo pulsante o premi ×.

Il primo giorno, in cima ad Attività trovi un saluto e il nome della persona che aspetta da più tempo una tua risposta. La risposta viene preparata per prima, così è pronta quando arrivi.

Ogni attività inizia con il titolo. La riga sotto indica chi riguarda, l’organizzazione se è pertinente (non solo perché qualcuno ci lavora), il progetto, Lavoro o Personale e quando è arrivata. Tocca un nome per aprire la relativa pagina nel Graph.

Se nel Graph sono disponibili, i nomi e le organizzazioni mostrano una foto o un logo; altrimenti mostrano le iniziali. Se un logo è poco leggibile in piccolo, per esempio perché è bianco su sfondo trasparente o perché è un marchio con una scritta larga, viene mostrata anche l’iniziale.

A volte una riga discreta indica cosa non è noto, per esempio «Ultimo contatto 12 giorni fa via email; nessuna novità». Compare quando l’ultimo contatto è vecchio o senza risposta e indica i canali non collegati, come WhatsApp. La tua Machine dice cosa non sa invece di tirare a indovinare.

Se viene indicato un canale non collegato, tocca Connetti accanto per aprire la relativa connessione.

Il titolo spiega cosa c’è da fare e cambia solo se cambia l’attività. Un’attività completata mantiene il titolo e indica sotto come si è conclusa, per esempio «Fatto: Sam ha firmato martedì».

Sopra la bozza, una riga discreta indica da quale messaggio proviene, con il logo del servizio. Toccala per leggere il thread. La bozza mostra il logo della destinazione, così capisci subito se si tratta di una risposta su Slack o di un’email.

Se la bozza riprende un contributo inviato da qualcuno altrove, per esempio un suggerimento di un collega su Slack, una riga lo indica, per esempio «Basato sul messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. Scompare quando un aggiornamento sostituisce la bozza.

Una chat (Slack, WhatsApp, Telegram, Intercom…) mostra una conversazione unica, dalla più vecchia alla più recente: i messaggi precedenti a quello a cui si riferisce l’attività e le risposte successive. In WhatsApp, Telegram o Signal i tuoi messaggi appaiono a destra, come nell’app. Il messaggio dell’attività è contrassegnato con «Questa attività» e viene visualizzato direttamente. **Mostra messaggi precedenti** aggiunge i messaggi più vecchi. In un’email, il resto del thread è raccolto sopra e sotto il messaggio.

Puoi aprire un messaggio allo stesso modo dalla ricerca, dal Graph, dalle risposte di Ask o dall’ultimo controllo. È contrassegnato con «Questo messaggio» oppure «Nuovi messaggi».

**Apri in Gmail** apre l’email nell’account Gmail a cui è arrivata. Su Android, se hai l’app Gmail, l’email si apre lì.

I **Dettagli** di un’email mostrano solo le informazioni non presenti nell’intestazione, come gli indirizzi completi in Cc, i destinatari in Bcc o un indirizzo di risposta diverso. Se non c’è altro da aggiungere, non vengono mostrati.

Una risposta in un thread Slack mostra anche i messaggi inviati prima dell’inizio del thread. Il link dell’attività al messaggio originale apre anche qui la conversazione, con **Apri in Slack** in fondo.

**Dettagli** mostra il nome, il progetto e l’area (tocca uno di questi elementi per modificarlo), la tua ultima nota e il risultato di un agente di programmazione. Tocca il titolo per aprire la chat. Le attività completate restano compatte; il messaggio di origine si trova in **Dettagli**.

Un’attività «In attesa di» include il link all’ultimo messaggio che hai inviato alla persona, quello a cui aspetti risposta: «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** sul computer, **+** sul telefono o `N`) crea un’attività per qualsiasi cosa. Crearla non invia nulla. Se non scegli **Lavoro** o **Personale**, viene assegnata all’area giusta in base a chi riguarda e all’argomento. Trova anche l’email a cui fa seguito, comprese quelle più vecchie.

Se chiudi la schermata prima di aggiungerla, ritrovi il testo e le scelte la volta successiva; i file non vengono salvati. **Scarta** nel messaggio li elimina.

- **Scadenza**: inserisci un giorno o un orario, per esempio «domani», «ven prossimo», «3 nov», «14» o «tra 2 ore», anche nella tua lingua. L’icona del calendario mostra le scelte rapide e **Scegli una data**.
- **Si ripete**: l’attività torna con regolarità. Vedi [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende a cui si riferisce, fino a 5.
- Icona del messaggio: allega il messaggio a cui si riferisce, un’email, un messaggio Slack, Teams, WhatsApp, Telegram o qualsiasi altro messaggio disponibile nella tua Machine. Cerca per testo o mittente. Ogni risultato mostra la fonte, il mittente e la data.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file nel modulo. Sul telefono, la fotocamera accanto scatta una foto. Puoi aggiungere fino a 5 file, come in chat (vedi [Aggiungere file](card-chat.md#add-files)). Tocca × per rimuovere un file.

I file restano associati all’attività e la tua Machine li legge mentre ci lavora. Puoi creare un’attività anche solo con i file: la Machine la compila a partire da un PDF o da un file di testo. Una foto viene mostrata come immagine piccola; toccala per vederla a dimensione intera.
