---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per il tuo via. Ecco cosa significano le varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 22988daf81ab94ec
---
La tua Machine legge tutte le novità e crea un’attività solo quando qualcosa richiede il tuo intervento. Un’attività per ogni questione, anche se riguarda più messaggi.

## Dove si trovano le attività

La pagina **Attività** le raggruppa così:

- **Appena fatto**: in cima trovi l’ultimo passaggio che hai confermato, come l’invio di un modulo o la risoluzione di un problema mentre non c’eri. Resta lì finché non tocchi **Ho capito**, per un giorno al massimo. Ricevi una notifica anche sul telefono.
- **Per te**: tutto ciò che aspetta il tuo intervento, prima di tutto le attività in scadenza entro domani. Ognuna indica **Preparata** (è pronta una bozza o un risultato, e con **Fallo** o **Invia** puoi procedere), **Serve il tuo intervento** (prima serve una tua decisione o risposta; se il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi fornire, come un prezzo, un dato o una scelta, sotto il titolo trovi una nota), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per il riepilogo di una riunione o il riepilogo giornaliero, una nota che indica che devi solo leggere, senza fare altro (**Fatto** la rimuove).
- **Più vecchie**: attività senza novità da una settimana, raccolte in un gruppo chiuso (vedi sotto).
- **In attesa di altri**: attività per cui il prossimo passo spetta a qualcun altro, raccolte in un gruppo chiuso (vedi sotto).
- **Torna più tardi**: attività posticipate, messaggi che [verranno inviati più tardi](send-later.md) e attività senza risposta a **Serve ancora?** (vedi sotto).
- **Promesse**: quelle che hai fatto e quelle che ti hanno fatto. Vedi [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività completate, dalla più recente, con l’ora in cui sono state completate, per esempio «Fatto 5 minuti fa». Le attività che sembrano già completate sono contrassegnate con **Sembra fatto**.

Dopo l’invio, una breve nota indica dove è finita l’attività, per esempio «Inviata. Spostata in Fatte» o «Inviata. Spostata in Torna più tardi fino a lunedì». Se la risposta si limita a promettere che il lavoro verrà fatto, per esempio «Te lo invio entro martedì», l’attività resta aperta: «Inviata. Lasciata aperta». **Apri** ti porta all’attività. Puoi cercare un’attività per titolo o per destinatario, anche in Torna più tardi e Fatte.

In **Per te** compaiono prima le attività scadute o in scadenza entro domani, poi le domande del tuo Fleet, i promemoria della bacheca e infine tutto il resto. In ogni gruppo, le più recenti vengono prima. L’attività mantiene la sua posizione mentre la tua Machine la prepara e quando è completata: cambia solo il contrassegno. Negli altri gruppi aperti, quelle scadute o in scadenza entro domani vengono prima, poi le altre in ordine dalla più recente. Anche la barra laterale mantiene lo stesso ordine.

**Sembra fatto** significa che la tua Machine vede che l’attività è completata, per esempio «PR #3451 unita», ma non è ancora stata chiusa. **Riapri** la rimette nell’elenco e la tua Machine impara dalla tua scelta. Queste attività non risultano mai in ritardo. Se il messaggio segnala il completamento, l’attività si chiude da sola dopo un giorno e puoi usare **Annulla**. Altrimenti resta in attesa che tu selezioni **Segna come fatto**.

Anche un’attività che hai già gestito tu, per esempio rispondendo in Gmail o Slack, si chiude da sola. Una risposta che dice che un file è allegato, quando invece non lo è, non la chiude.

Se un messaggio arriva da un indirizzo che somiglia a quello di una persona che conosci, per esempio sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo indica chiaramente: «Questa persona non è Sam Lee». La persona viene mostrata con il proprio indirizzo, mai con il nome che ha usato. La tua Machine verifica il messaggio con la persona all’indirizzo che hai già, non con chi lo ha scritto.

Un’attività in attesa di qualcun altro, per esempio di una revisione o di una risposta, indica il passaggio con **In attesa di:**. Resta nel gruppo chiuso **In attesa di altri**, sopra Torna più tardi, finché un nuovo messaggio non la riporta nell’elenco. Lo stesso vale dopo che hai fatto una domanda: l’attività torna la mattina prima della scadenza, alla scadenza se è più tardi in giornata oppure la mattina seguente se la scadenza è passata. Indica anche chi deve ancora rispondere.

Se l’attività riguarda un risultato che deve fornire qualcun altro, come un contratto firmato, **Dettagli** lo mostra accanto a **Fatto quando**. L’invio della tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non segnala il risultato. A quel punto si chiude da sola, mostrando il risultato e **Annulla**. Se non arriva nulla entro il momento in cui è il caso di sollecitare, l’attività torna con **Scrivi un breve sollecito** nella chat. Per cambiare cosa conta come completamento, scrivilo nella chat.

Prima di chiuderla, la tua Machine confronta il risultato con quanto concordato nella conversazione, per esempio il prezzo, il testo o il link che hai inviato. La chiude solo se corrispondono e indica cosa ha controllato. Se qualcosa non corrisponde, se hanno saltato la tua approvazione o se la tua parte di uno scambio è ancora in sospeso, l’attività torna nell’elenco e spiega il motivo.

Se la risposta è già presente in un’altra attività, per esempio una risposta che aspettavi, si chiude quella in attesa e rimanda all’altra, con **Annulla**. Così una risposta genera una sola attività.

Se il risultato apparirà su una pagina web pubblica indicata nei messaggi, per esempio un articolo che ti menzionerà, al momento di sollecitare la tua Machine legge la pagina. Se il risultato è presente e non lo era quando l’attività è entrata in attesa, lo verifica nello stesso modo prima di chiudere l’attività. Si limita a leggere la pagina, come farebbe qualsiasi visitatore, e non invia nulla.

Se il risultato non compare nella pagina e la scadenza non è ancora passata, la tua Machine la legge di nuovo la mattina dopo la scadenza. Altrimenti l’attività torna come prima, con la nota «Controllata» o «Impossibile aprire» e la pagina nella chat.

Se un’attività non ha novità da una settimana, passa da Per te a **Più vecchie**, così al tuo ritorno dopo qualche giorno trovi prima le novità. Per novità si intende un nuovo messaggio o un’azione che hai eseguito, come un messaggio in chat, una modifica o un posticipo. Aprire l’attività non conta.

Le attività urgenti, in scadenza a breve o con un invio in corso restano in Per te. **Scarta tutto** contrassegna come non necessarie tutte le attività in Più vecchie dopo una sola conferma. **Non serve** fa lo stesso per una singola attività. Puoi usare **Annulla** per annullare l’azione. Se un’attività riceve una novità, torna in Per te.

Se nessuno interviene su un’attività per una settimana, la tua Machine ti chiede una volta: **Serve ancora?** Se selezioni **Non serve**, la chiude, con la possibilità di usare **Annulla**. Se selezioni **Tieni**, la mantiene e non te lo chiede più. Se non rispondi per un’altra settimana, l’attività passa nel gruppo Torna più tardi e non viene più conteggiata sul badge dell’app né nel riepilogo del mattino. Se la apri, invii un messaggio in chat, la modifichi, la posticipi o ricevi un nuovo messaggio, torna nell’elenco.

Una volta alla settimana, un progetto rimasto inattivo senza attività aperte può generare un’attività con un prossimo passo specifico, fino a tre alla settimana. Vedi [Progetti](projects.md).

Quando nulla richiede il tuo intervento, la tua Machine si mette a riposo e l’elenco resta vuoto. Durante un controllo si riattiva e te lo segnala. Se un controllo non è riuscito o è in ritardo, la nota lo indica e mostra **Controlla ora**.

I filtri **Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. La scelta è la stessa sul telefono e sul computer. Quando è attivo Lavoro o Personale, **Mostra tutto** torna alla vista completa. Un avviso sulla tua Machine, come un componente che continua a riavviarsi, non è né Lavoro né Personale e compare solo in Tutti.

La riga in cima all’elenco ti permette anche di passare direttamente all’altra vista: in **Solo personale**, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco indica l’ultimo riepilogo del mattino o della sera e cosa includeva, per esempio **Riepilogo di ieri sera** · 12 completate, 3 aperte. Tocca la riga per rileggere il riepilogo, con **Copia** per copiarlo e incollarlo dove vuoi. Dopo averlo aperto o aver toccato la **×**, sarà disponibile su tutti i tuoi dispositivi fino al riepilogo successivo.

Se non c’è un riepilogo recente, viene mostrato **Oggi finora**: cosa è stato completato oggi e cosa è ancora aperto, per Lavoro e Personale oppure solo per il filtro selezionato.

Un’attività associata a un progetto mostra il nome del progetto sotto il titolo. Toccalo per aprire il progetto. Da **Progetto** in **Dettagli** puoi cambiarlo o rimuoverlo. Vedi [Le attività di un progetto](projects.md#a-project-s-to-dos).

Con **Area** in **Dettagli** puoi spostare un’attività nell’altra area. Si spostano con lei anche i contenuti che può leggere e da cui può inviare messaggi. **Annulla** nella nota la riporta dov’era.

Se un’attività ha bisogno dell’altra area per proseguire e tutti i messaggi da cui proviene si trovano lì, si sposta da sola e continua. Altrimenti mostra **Sposta in Lavoro** e non sposta nulla finché non la tocchi. Un’attività che hai creato senza selezionare Lavoro o Personale si sposta da sola quando trova l’area corretta. Fino ad allora non appartiene né a Lavoro né a Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui proviene. Se ha bisogno di altri messaggi nell’altra area, te lo chiede con **Usa questa email per questa attività**. Una casella di lavoro che hai contrassegnato come Personale viene considerata Personale. Le email destinate a un’altra delle tue aziende finiscono nelle attività di quell’azienda. Un’attività sulla tua vita privata, per esempio un messaggio della famiglia al tuo indirizzo di lavoro, è Personale fin dall’inizio.

Il lavoro che ti arriva su un account personale, per esempio un cliente su WhatsApp, un ordine nella casella personale o una [promessa](promises.md) di lavoro, è considerato Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato a un’area resta sempre dove l’hai messa. Lavoro o Personale determina dove appare e con chi è condivisa, mai dove invia la risposta: questa va sempre nella conversazione originale, anche dopo uno spostamento, a meno che tu non scelga un altro modo.

Un’attività Personale di questo tipo risponde comunque dall’indirizzo di lavoro a cui è arrivata l’email e non compare mai in un Fleet di lavoro o nel Graph del team.

Se hai almeno due attività in attesa, **Scorri** nell’intestazione di Per te ti permette di esaminarle una per volta, nell’ordine dell’elenco, con ogni bozza completa e i pulsanti **Invia** o **Fallo**, **Chiedi modifiche**, **Fatto**, **Posticipa** e **Salta**.

**Fatto** contrassegna l’attività come completata e passa alla successiva. Puoi annullare con Annulla. Su un computer, Invio invia ciò che è visualizzato, `C` chiede modifiche, `D` la contrassegna come completata, `S` la posticipa, `→` la salta ed Esc interrompe la sequenza. Nell’intestazione trovi la durata stimata in base al tuo ritmo, per esempio «circa 2 min».

**Chiedi modifiche** apre un campo al posto dei pulsanti. Ctrl+Invio (⌘Invio su Mac) invia il testo; Esc torna all’attività. A quel punto l’attività mostra **Riscrittura…** insieme alle tue parole. Puoi premere Invio per passare alla successiva mentre la bozza viene riscritta. Quando la nuova bozza è pronta, ricompare in fondo alla sequenza con l’etichetta **Nuova bozza**.

Nella sequenza compaiono anche le attività che ti fanno una domanda: **Rispondi** invia la tua risposta. Le attività ancora in preparazione si aggiungono non appena sono pronte. Alla fine, un riepilogo indica quante sono state inviate o chiuse e quante sono ancora in preparazione.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. I nuovi messaggi su WhatsApp, Telegram e Signal arrivano in circa 15 secondi. Controlla i nuovi messaggi quando ce ne sono 40 in attesa o quando il più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, dalle 00:00 alle 06:30, i controlli si interrompono. I nuovi messaggi vengono comunque letti e conservati, poi controllati tutti insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Connessioni, la sezione Controlli indica «In pausa per la notte, riprende alle 06:30». Se di notte fai clic, digiti o scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono normalmente finché non resti inattivo per un’ora. **Controlla ora** avvia sempre un controllo immediato.

**Controlla ora** legge subito tutte le fonti. Se non hai attività aperte, tocca la riga della tua Machine per visualizzarla, con **Dettagli** che apre Controlli in Connessioni. Se hai attività aperte, su computer trovi l’opzione in cima. Una breve nota compare solo durante un controllo o se un controllo non è riuscito o è in ritardo. Puoi anche chiedere in chat.

LinkedIn, X e Salesflare seguono i propri ritmi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, sopra le attività compare una riga con i risultati di tutte le fonti lette, per esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» oppure «· 2 nuove attività». La riga riguarda solo quel controllo: le attività già presenti nell’elenco restano invariate. Se una nuova attività viene messa in attesa del momento giusto, per esempio del riepilogo del mattino, viene indicato fino a quando: «1 attività in attesa fino a domani alle 08:30».

Tocca la riga per vedere ogni conversazione email, chat e notifica con l’icona della fonte: chi ha scritto, l’oggetto o le prime parole e la nuova attività oppure il motivo per cui non ne serviva una, per esempio «Sei solo in Cc, risponde una persona del team» o «Riunione già fissata per giovedì». Se il controllo ha fornito solo un motivo generico, la conversazione non ne mostra uno specifico. Tocca una conversazione per leggerla, insieme ai messaggi correlati.

Vengono mostrati i primi 10 risultati. Tocca sotto per vedere gli altri. Il numero dopo un nome, per esempio (3), indica quanti nuovi messaggi ci sono in quella chat. Una notifica Android relativa a un messaggio già nell’elenco viene mostrata una sola volta. La riga resta visibile per 12 ore dopo il controllo.

Vengono conteggiate solo le email che ricevi. Le tue risposte vengono lette per avere contesto e tenere traccia delle promesse, ma non sono nuove email. Le email che la tua Machine invia a te, come il riepilogo del mattino o un avviso di correzione, non vengono mai lette né elencate. Le email relative alla fatturazione, al periodo di prova o a un invito vengono lette normalmente.

## I pulsanti

Un’attività mostra il prossimo passaggio, per esempio **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Vedi [Fallo](do-it.md) e [Posticipa](snooze.md).

**Chiedi modifiche** permette di indicare cosa cambiare: come svolgere l’attività oppure, quando una bozza è pronta, cosa modificare al suo interno. Se lasci il testo a metà, lo ritrovi quando torni. **Annulla** lo elimina.

**Segna come fatto** indica che l’attività è stata gestita. Su computer appare insieme agli altri pulsanti, se c’è spazio su una riga. Sul telefono è visibile nelle attività pronte senza bozza o in quelle che ti fanno una domanda. Negli altri casi si trova in cima al menu **…**. L’attività sparisce subito dall’elenco e nel messaggio compare **Annulla**. Puoi chiuderla prima scorrendo via il messaggio o trascinandolo con il mouse. La modifica resta.

Hai già gestito la cosa altrove, per esempio rispondendo in Gmail o Slack o partecipando a una riunione? Per un giorno dopo **Segna come fatto**, la tua Machine collega all’attività ciò che hai fatto altrove: la tua email o il tuo messaggio in chat alle persone coinvolte, oppure una riunione a cui hai partecipato con loro, sugli account della relativa area Lavoro o Personale. Non compare nell’attività. Fa parte della tua [esportazione delle informazioni](knowledge-export.md). **Annulla** o **Riapri** lo rimuove.

Per completarla in un altro modo, scrivilo nella **Chat** dell’attività. La risposta indica solo cosa è cambiato, per esempio il posticipo e fino a quando. Se non è stato possibile modificare qualcosa, come una scadenza, te lo dice.

Nel menu **…**:

- **Passa…**: assegnala a una persona del team, a [Claude Code o Codex](hand-to-agent.md), oppure [chiedi a qualcuno di rivederla](ask-to-review.md).
- **Ripeti…**: l’attività [si ripresenta con una certa frequenza](recurring.md).
- **Non serve**: la rimuove. Se vuoi, puoi indicare un motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine impara dalla tua scelta.

Tocca il titolo o **Nome** in **Dettagli** per rinominarla. Puoi anche chiedere nella chat, per esempio «Rinominala …». Il titolo scelto resta invariato.

**Riapri** riporta nell’elenco un’attività chiusa. Torna anche da sola quando succede qualcosa di nuovo, come un nuovo messaggio, ma non quando rispondi tu. In quel caso mostra quando è tornata e viene ordinata come nuova. La chat riprende da dove era rimasta, anche dopo settimane.

Una fattura che devi pagare tu, da qualsiasi paese, diventa un’attività con l’importo, la scadenza e i dati di pagamento indicati nella fattura. Non succede per le fatture pagate automaticamente, per esempio con addebito diretto o carta memorizzata. Quando un’email successiva conferma il pagamento, per esempio una conferma di avvenuta ricezione, l’attività si chiude da sola. Puoi usare **Annulla** per ripristinarla per un giorno.

Un’attività che ha senso solo fino a un certo momento, per esempio una conferma da inviare prima di una riunione, si chiude da sola dopo quell’ora. Passa in **Fatte / scartate** con l’indicazione «Non serve più». Puoi usare **Annulla** per ripristinarla per un giorno.

Prima che un messaggio o un passaggio assegnato a qualcun altro risulti pronto, la tua Machine controlla le chat recenti con le persone coinvolte, comprese quelle di gruppo, e aspetta che Slack le legga. Se un messaggio successivo mostra che la cosa è già stata fatta, per esempio perché è stato chiesto e hanno risposto di sì, l’attività si chiude da sola. Puoi usare **Annulla** per ripristinarla per un giorno.

Se qualcun altro scrive nella stessa conversazione dopo la creazione della bozza, **Invia** la blocca: «Non inviata: nuovo messaggio nella conversazione». L’attività mostra quel messaggio con **Leggila** e **Rifai per questo messaggio**. Premi di nuovo **Invia** per mandare la bozza così com’è.

Quando un messaggio più recente cambia i piani, per esempio una festa spostata in un’altra sede o una prenotazione annullata, The Machine aggiorna autonomamente le attività. Se un’attività serve ancora, segue i nuovi piani. Se non c’è più nulla da fare, passa in **Fatte / scartate** con l’indicazione «Non serve». Nella chat compare «Aggiornamento:» con il motivo. Puoi usare **Annulla** per ripristinarla per un giorno.

Alla prima visita delle attività, un breve suggerimento mostra le azioni principali: **Chiedi modifiche** e **Non serve**. Ti ricorda anche che nulla viene inviato finché non premi **Invia**. Il suggerimento scompare definitivamente dopo che usi il relativo pulsante o premi ×.

Il primo giorno, in cima ad Attività trovi un messaggio di benvenuto che indica chi aspetta da più tempo una tua risposta. La risposta viene preparata per prima, così la trovi pronta al tuo arrivo.

Ogni attività inizia con il titolo. La riga sottostante indica a chi si riferisce, l’organizzazione se pertinente, il progetto, Lavoro o Personale e quando è arrivata. Tocca un nome per aprire la relativa pagina nel Graph.

Se nel Graph sono disponibili, accanto ai nomi e alle organizzazioni vengono mostrate le foto o i loghi. Altrimenti compaiono le iniziali. Se un logo è illeggibile in piccolo, per esempio perché è bianco su sfondo trasparente o perché è un marchio tipografico largo, viene mostrata anche l’iniziale.

A volte una nota discreta indica cosa non si sa, per esempio «Ultimo contatto 12 giorni fa via email, nessuna novità da allora». Compare se l’ultimo contatto è remoto o senza risposta e indica i canali non collegati, come WhatsApp. La tua Machine dice cosa non sa invece di tirare a indovinare.

Se viene indicato un canale non collegato, tocca **Connetti** accanto al nome per aprire la relativa connessione.

Il titolo indica cosa c’è da fare e cambia solo se cambia l’attività. Un’attività completata mantiene il titolo e mostra sotto come è terminata, per esempio «Fatto: Sam l’ha firmato martedì».

Sopra la bozza, una nota in grigio indica il messaggio da cui proviene e mostra il logo del servizio. Toccalo per aprire la conversazione nella stessa finestra di Posta in arrivo: una chat si apre nella conversazione, con il campo per rispondere; un’email si apre nel thread, con **Rispondi** sotto. La bozza mostra il logo della destinazione, così capisci subito se si tratta di una risposta Slack o di un’email.

Se la bozza tiene conto di un contributo ricevuto altrove, per esempio il suggerimento di una persona del team su Slack, una nota lo indica, per esempio «In base al messaggio di Sam in #ops». Tocca la nota per leggere il messaggio. Scompare quando un aggiornamento sostituisce la bozza.

Una chat, per esempio Slack, WhatsApp, Telegram o Intercom, viene mostrata come un’unica conversazione, dalla più vecchia alla più recente: i messaggi precedenti a quello a cui si riferisce l’attività e le risposte successive. In WhatsApp, Telegram o Signal, i tuoi messaggi sono a destra, come nell’app.

I messaggi dell’attività sono contrassegnati con «Questa attività» e vengono aperti in primo piano, in una chat o in un thread email. **Mostra messaggi precedenti** o lo scorrimento verso l’alto aggiunge i messaggi più vecchi. Il resto del thread email è raccolto sopra e sotto il messaggio. **Torna all’attività**, contrassegnato da una freccia indietro nel menu **⋮**, lo chiude e mostra di nuovo l’attività.

Se la conversazione è in Posta in arrivo, **Apri in Posta in arrivo** nel menu **⋮** la apre sullo stesso messaggio. Usa il pulsante Indietro del browser per tornare all’attività.

In un’email di testo semplice, i messaggi precedenti citati sono raccolti dietro **•••**, come in Gmail. Premi per mostrarli. I link e gli indirizzi vengono visualizzati come link, mai come testo `<mailto:…>` semplice.

Puoi aprire un messaggio nello stesso modo dalla ricerca, dal Graph, dalle risposte di Chiedi o dall’ultimo controllo. È contrassegnato con «Questo messaggio» o «Nuovi messaggi».

**Apri in Gmail**, nel menu **⋮** in alto a destra, apre l’email nell’account Gmail a cui è arrivata. Su Android si apre nell’app Gmail, se è installata.

In **Dettagli** di un’email trovi solo le informazioni che non compaiono nell’intestazione, per esempio gli indirizzi completi in Cc, Bcc o un indirizzo di risposta diverso. Se non c’è altro da aggiungere, la sezione non compare.

Una risposta in un thread Slack mostra anche i messaggi precedenti all’inizio del thread. **Apri in Slack** o l’app usata per il messaggio si trova nel menu **⋮**.

**Dettagli** mostra il nome, il progetto, l’area (tocca un elemento per modificarlo), la tua ultima nota e il risultato dell’agente di programmazione. Tocca il titolo per aprire la chat. Un’attività completata resta sintetica; il messaggio di origine si trova in **Dettagli**.

Un’attività con stato «In attesa di» rimanda al tuo ultimo messaggio e a quello che stai aspettando: «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** su computer, **+** su telefono o `N`) crea un’attività per qualsiasi cosa. La creazione non invia nulla. Se non selezioni **Lavoro** o **Personale**, l’attività viene assegnata all’area giusta in base alle persone coinvolte e all’argomento. Trova anche l’email a cui si riferisce, comprese quelle più vecchie.

Se chiudi il modulo prima di aggiungere l’attività, il testo e le scelte vengono conservati per la volta successiva; i file no. **Scarta** nel messaggio li elimina.

- **Scadenza**: inserisci un giorno o un orario, per esempio «domani», «ven prossimo», «3 nov», «14» o «tra 2 ore». Puoi scriverlo anche nella tua lingua. L’icona del calendario contiene alcune opzioni rapide e **Scegli una data**.
- **Si ripete**: l’attività torna con una certa frequenza. Vedi [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende a cui si riferisce, fino a 5.
- Icona del messaggio: allega il messaggio a cui si riferisce, come un’email, un messaggio Slack, Teams, WhatsApp, Telegram o qualsiasi altro messaggio disponibile nella tua Machine. Cerca per testo o mittente. Ogni risultato indica la fonte, il mittente e la data.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file sul modulo. Sul telefono puoi scattare una foto con l’icona della fotocamera accanto. Puoi aggiungere fino a 5 file, come in chat (vedi [Aggiungere file](card-chat.md#add-files)). Tocca × per rimuoverne uno.

I file restano associati all’attività e la tua Machine li legge mentre ci lavora. Puoi creare un’attività anche solo da un file: ricava le informazioni da un PDF o da un file di testo. Una foto viene mostrata in piccolo. Toccarla la apre a grandezza naturale.
