---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola, con regolarità, come un riepilogo del lunedì delle trattative aperte. Si limita a leggere.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, routine_changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: af2b203f2cc05f8c
---
## Creane una

Apri **Routine** nella barra laterale e scrivi in una riga cosa deve fare e quando: «ogni lunedì alle 9, riepiloga le mie trattative aperte» oppure «ogni mattina dei giorni feriali, elenca le email a cui devo ancora rispondere». Poi tocca **Aggiungi**.

Se non indichi un orario, viene eseguita alle 8:00. L’orario si basa sull’orologio della tua Machine. La prima esecuzione le assegna un nome breve.

Con **Aggiungi** viene prima eseguita una prova, così puoi vedere il risultato prima di salvarla. Non viene inviato né salvato nulla. Poi **Aggiungi** la attiva con la frequenza scelta, **Cambia** prova parole diverse o un nuovo nome e **Annulla** la elimina.

## Chiedine una in una chat

Nella chat di un’attività, nella chat con The Machine o in [Talk](talk-live.md), chiedi semplicemente: «possiamo ripeterlo ogni settimana?», «tienilo d’occhio», «fallo ogni primo lunedì fino al 15 giugno». Si attiva subito, senza una prova, e nella chat ne vedi il nome, la frequenza e la prossima esecuzione, con **Apri** e **Cambia**.

Se la chiedi per un’attività, la routine si basa su quell’attività: a ogni esecuzione legge il risultato dell’attività e le persone a cui hai già scritto, così nessuno riceve due volte lo stesso messaggio. L’attività mostra «Si ripete ogni mercoledì», anche quando è completata. Toccala per aprire la routine.

Quando un’esecuzione prevede messaggi da scrivere, fino a tre vengono raccolti in un’attività, pronti da leggere e **Invia**. Non parte nulla da solo. Se il risultato non contiene messaggi, ricevi una notifica; se non trova nulla di nuovo, non ricevi notifiche.

Chiedi informazioni sulle routine allo stesso modo: «cosa fai per me ogni settimana?», «impostala alle 9», «mettila in pausa», «eseguila ora», «smetti di ripeterla». Quando una risposta dice che qualcosa è programmato, lo è davvero: prima di mostrarti la risposta, The Machine la confronta con le tue routine.

## Quando succede qualcosa

Una routine può essere eseguita anche quando arriva un messaggio. Inizia con «ogni volta che», poi indica cosa succede, una virgola e cosa fare: «ogni volta che un cliente segnala un bug, controlla su GitHub se ci sono segnalazioni e prepara una risposta». Puoi aggiungere una condizione con «solo se»: «ogni volta che arriva una fattura, solo se supera 1.000, aggiungila al mio foglio».

La prova è una **Verifica con la cronologia**: elenca i messaggi degli ultimi 14 giorni che l’avrebbero attivata, senza eseguire nulla. Se la posta in arrivo è molto attiva, controlla gli ultimi messaggi, fino a qualche centinaio, e indica quanto indietro è arrivata. Se invece i messaggi iniziano più tardi, per esempio perché hai appena collegato una casella, indica da quando iniziano. **Verifica con la cronologia** sulla scheda ripete il controllo. Sulla scheda compaiono **Quando** e la condizione, al posto della frequenza.

Con **Provala sull’ultima** la routine viene eseguita davvero sul messaggio più recente trovato. Vedrai il risultato, cosa ha letto e cosa ha escluso. Non invia né salva nulla. **Provalo sul prossimo** la esegue su un altro messaggio.

Per eseguire una skill in questo modo, seleziona **Esegui quando…** sulla skill in Apprendimento > Skills. Sulla scheda compare il nome della skill.

La routine controlla email e chat, a meno che tu non indichi un servizio («su Slack», «via email») o una riunione («un invito a una riunione»). Indica un indirizzo o un dominio («chiunque abbia un indirizzo acme.com») per controllare solo quelli. Indica un’azienda, Lavoro o Personale per limitare il controllo a quell’area.

Controlla solo i messaggi ricevuti dopo che l’hai aggiunta o riattivata. Non viene mai eseguita sulla cronologia importata, sui primi messaggi importati quando colleghi un account, sui tuoi messaggi o su contenuti creati da The Machine, come una bozza di una routine.

Ogni esecuzione resta nell’area dei messaggi che l’hanno attivata: legge solo i messaggi di quell’area e usa solo ciò che The Machine ha imparato lì. Le bozze restano in un’attività, come per qualsiasi routine.

Prima vengono eseguiti i controlli semplici: tipo di messaggio, mittente e area. Solo se le tue istruzioni richiedono una valutazione, per esempio «segnala un bug», un piccolo modello di IA legge i nuovi messaggi, a gruppi e con un limite giornaliero, così i costi restano contenuti.

I messaggi di una conversazione avviano una sola esecuzione. Una conversazione che ne ha già avviata una non ne avvia un’altra per 12 ore. Un messaggio diretto su Slack conta come una conversazione; per un canale si considerano le discussioni. Una nuova risposta del cliente in una conversazione su Intercom conta come un nuovo messaggio, che viene letto dal modello più piccolo. Se un’esecuzione è ancora in attesa, include anche i nuovi messaggi.

La scheda indica quante esecuzioni avvia al giorno: fino a 50, a meno che tu non scelga un altro numero. In **Cambia quando** trovi Esecuzioni al giorno: 20, 50, 100 o Nessun limite. Quando esaurisci le esecuzioni del giorno, la scheda mostra In pausa per oggi e conta i messaggi esclusi. Se alzi il limite, la routine riparte subito.

Anche con Nessun limite restano validi il limite giornaliero ai messaggi controllati dal modello più piccolo, il tuo budget di utilizzo e il budget giornaliero di ogni routine. Quando il budget di una routine si esaurisce, viene messa in pausa fino al giorno dopo.

**Cambia quando** passa da una frequenza alle istruzioni «ogni volta che…» e viceversa. **Metti in pausa** interrompe i controlli. Dopo averla **Riprendi**, riparte dai nuovi messaggi in arrivo.

## Modelli

In fondo a Routine, nella sezione **Modelli**, **Aggiungi** attiva una routine già pronta. Viene eseguita subito una volta, poi ogni mattina alle 7:30 (Pulizia spam ogni ora, Occasioni di seconda mano ogni 3 ore, Unire i puntini, Cos’è cambiato? e Scoperte una volta a settimana, Abbonamenti e prove una volta al mese). La scheda ne mostra le istruzioni, come per ogni routine, e **Modifica** permette di cambiarle o di cambiarne il nome.

Quando arrivano molte newsletter e Pulizia newsletter è disattivata (almeno 25 in una settimana, da almeno 5 mittenti), sopra le attività compare una riga con il numero di newsletter e cosa farebbe la routine, con **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo se in una settimana hai spostato manualmente nello spam almeno 5 email. **Attiva** la aggiunge come **Aggiungi** qui. Con **No, grazie** non verrà più proposta. Lo stesso vale per un modello già usato in passato.

**Pulizia newsletter** crea un’attività per ogni area, lavoro e personale, con le newsletter dell’ultimo giorno. Per ciascuna puoi scegliere **Tieni** o **Disiscriviti**. Per disiscriverti, usa il link rapido della mailing list oppure invia un’email di disiscrizione dal tuo indirizzo, se l’invio è attivo. Altrimenti, The Machine effettua la disiscrizione dalla pagina della mailing list nel proprio browser. Se la pagina richiede l’accesso, un captcha o una scelta, devi occupartene tu: la riga spiega il motivo e mostra **Apri la pagina di disiscrizione**.

Vuoi evitare attività da una mailing list, ma continuare a riceverne le email? Nella chat di una delle newsletter scrivi «Non serve creare un’attività per le email di questa lista».

Le ricevute, gli ordini e le notifiche di pagamento vengono esclusi. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, sono elencate sotto il nome di chi le ha scritte. Non viene mai effettuata la disiscrizione dal gruppo. Se il mittente non offre un modo per disiscriversi, la riga mostra **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni area con le email di mittenti sconosciuti che sembrano spam. Per ciascuna puoi scegliere **Spam** o **Non è spam**. Outlook sposta lo spam in Posta indesiderata, mentre Gmail lo contrassegna come spam. La routine controlla ogni ora, così di solito lo spam è già stato individuato quando arrivi. Se l’attività è ancora aperta, le nuove email di spam vengono aggiunte alla stessa.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, non è possibile spostare le email nello spam. In quel caso, **Spam** mostra un link per contrassegnarle in Gmail e The Machine ricorda il mittente come spam. Se non hai collegato un account email, al posto di **Aggiungi** il modello mostra **Collega la posta**.

Un mittente è sconosciuto se non gli hai mai scritto. «Re:» conta come conversazione solo in una discussione a cui hai scritto. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, vengono attribuite a chi le ha scritte, non al gruppo.

Non ti verrà più chiesto cosa fare delle email di un mittente che hai contrassegnato con **Non è spam** in quella casella. Se un mittente che hai contrassegnato come spam, nell’attività o nella posta, riesce a raggiungere di nuovo la casella, comparirà nell’attività successiva come **Già segnato come spam**, con **Spam** già selezionato. Ti basta toccarlo per confermare.

**Spam** sposta solo quell’email, non il resto della conversazione. Le email ricevute tramite un gruppo o una mailing list vengono valutate ogni volta da capo. Anche le email che hai spostato manualmente nello spam aiutano a individuare messaggi simili.

Non cambia nulla finché non confermi nell’attività o rispondi di sì in [Talk](talk-live.md). Tocca un mittente per leggere prima l’email: resterà non letta e non cambierà nulla. Puoi leggere una newsletter mentre si caricano le immagini. Da Pulizia spam le immagini dal web non vengono caricate, così il mittente non può sapere che l’hai aperta.

Non ti verrà più chiesto cosa fare dei mittenti per cui hai già scelto. Se in un giorno non arrivano newsletter o spam, non viene creata un’attività. Queste attività non inviano mai notifiche.

Quando hai deciso cosa fare con ogni mittente, l’attività indica che è completa e mostra **Segna come completata**.

**Riepilogo giornaliero** seleziona ogni giorno, in un’unica attività, le newsletter che vale la pena leggere. Per ciascuna spiega in una riga perché è rilevante per te. Tocca una voce per leggere l’email oppure usa **Apri nella tua posta**. Sono incluse solo le newsletter, non le email di altre persone, le ricevute o i messaggi di mittenti da cui ti sei disiscritto. Vengono esclusi anche i messaggi che hai già letto. Se non c’è niente di rilevante, non viene creata un’attività.

La routine impara cosa ti interessa da ciò che apri, aggiungi ai preferiti o archivi senza leggere, e dalle opzioni **Altri così** e **Meno così** per ogni voce. Gli argomenti che usa sono indicati sulla scheda della routine, sotto **Più su** e **Meno su**. Rimuovi un argomento con × oppure aggiungine uno. Gli argomenti tratteggiati sono stati individuati dalla routine. Un nuovo riepilogo sostituisce quello ancora aperto e non invia mai notifiche.

Legge solo il mittente, l’oggetto e l’inizio di ogni nuova newsletter. Poi pone alla tua IA una breve domanda, entro un limite giornaliero, così i costi restano contenuti. **Cambia quando** permette di impostare l’orario. Dopo che modifichi le istruzioni, la routine si comporta come qualsiasi altra e le segue.

**Compleanni** crea un’attività per ogni persona a te vicina che compie gli anni oggi: persone a cui scrivi, come amici, familiari e contatti abituali. Per ciascuna prepara un breve augurio nella lingua della persona e nel luogo in cui di solito parlate, per esempio nella chat di WhatsApp o nella conversazione email. L’augurio parte solo quando lo invii. Se nessuno compie gli anni, non viene creata un’attività.

I compleanni vengono recuperati dai tuoi calendari (gli eventi di compleanno di Google e il calendario Compleanni, letto ogni mattina anche se non è sincronizzato, e il calendario Compleanni di Outlook), dai tuoi contatti Google su una Machine ospitata da te e da un campo data chiamato Birthday nella scheda di una persona nel Graph. Se non è ancora stato trovato nessun compleanno, il risultato mostra **Non ci sono ancora informazioni sui compleanni** e spiega come aggiungerle.

**Importa i compleanni da Facebook**: quando Compleanni è attivo, un’attività ti propone di leggere la pagina dei compleanni di Facebook. Tocca **Importa** e The Machine apre la pagina nel proprio browser, scorre finché non vengono caricati tutti i mesi e legge il nome e il compleanno di ogni amico. Mostra quante persone ha trovato e chi corrisponde a persone del Graph in base a nome e cognome. I nomi associati a più di una persona vengono ignorati e indicati nell’elenco.

Solo **Salva** aggiunge i dati alla scheda di ogni persona: la data di compleanno e, se non ha ancora una foto, la foto del profilo Facebook. Un compleanno o una foto che hai già inserito restano invariati e le foto già presenti non vengono mai sostituite. Non viene scritto nulla su Facebook.

La routine non importa di nuovo da sola. Per farlo, usa **Importa di nuovo** nell’attività. Il browser deve avere una sessione Facebook attiva. Se non ce l’ha, tocca **Accedi a Facebook** nell’attività e accedi da lì. Una volta effettuato l’accesso, la pagina viene letta automaticamente. The Machine non accede mai al tuo posto.

Le persone che non sono presenti nel Graph vengono conteggiate e ne vengono mostrati alcuni nomi. **Aggiungi … come contatti personali** le aggiunge tutte insieme, anche dopo aver salvato: per ciascuna vengono aggiunti nome e compleanno, senza condividerli con una Fleet di lavoro. Vengono ignorate le persone con un nome già presente nel Graph e quelle che avevi eliminato definitivamente. I promemoria dei compleanni riguardano solo le persone a cui scrivi.

Con **Annulla** nell’attività vengono rimosse esattamente quelle persone, anche dopo aver usato **Importa di nuovo**.

**Abbonamenti e prove** controlla una volta al mese ricevute, fatture e avvisi di rinnovo e raccoglie gli abbonamenti in un’unica attività: il costo, la prossima data di addebito e un avviso se una prova termina o il prezzo aumenta. Elenca solo gli abbonamenti identificati con certezza. Se non ne trova, non viene creata un’attività.

Per ciascun abbonamento scegli **Tieni** o **Disdici**. Non ti verrà più chiesto di un abbonamento che hai deciso di tenere, a meno che il prezzo non cambi. **Disdici** mostra la pagina per annullare l’abbonamento o prepara una richiesta di disdetta, che parte solo quando la invii. Tra un controllo e l’altro verifica ogni giorno gli abbonamenti e crea un’attività quando una prova o un rinnovo prevede un addebito entro 7 giorni.

Per completare l’operazione sul sito, per esempio passando a un piano gratuito, chiedilo nella chat dell’attività. La richiesta vale come autorizzazione: The Machine agisce nel proprio browser e ti chiede conferma per qualsiasi operazione che vada oltre ciò che hai chiesto (vedi [Fallo](do-it.md)).

**Restare in contatto** ti ricorda ogni tanto di farti sentire da una persona a te vicina, solo se c’è un motivo concreto. Sulla scheda scegli chi includere da un breve elenco di persone con cui scambi messaggi da mesi, in entrambe le direzioni. Puoi anche toccare **Qualcun altro** per cercare nel Graph chiunque altro per nome o indirizzo. Premi Invio per aggiungere il primo risultato; Esc per chiudere. I contatti di lavoro e i colleghi non compaiono. Rimuovi una persona con ×.

Ricevi un promemoria solo quando è passato molto più tempo del solito dall’ultima conversazione e c’è qualcosa di specifico da dire: una notizia che la persona ha condiviso, anche nel riepilogo della sua scheda, una promessa ancora in sospeso o un messaggio a cui non hai mai risposto.

Le notizie con una data futura, come un trasloco il mese prossimo, vengono ricontrollate subito dopo quella data, insieme ai messaggi più recenti della persona. Viene creata un’attività con il motivo e un breve messaggio, nella lingua della persona e nel luogo in cui di solito parlate. Il messaggio parte solo quando lo invii. Se non c’è niente da dire, non viene creata un’attività.

Vengono inviati al massimo due promemoria a settimana e uno al mese per persona. Non ne ricevi per chi hai sentito di recente. Con **Non serve** il promemoria per quella persona viene rimandato più a lungo, e ogni volta per un periodo ancora maggiore.

La routine non invia mai notifiche e resta nell’area Personale: non viene mai condivisa con una Fleet di lavoro, non si basa mai su contenuti di lavoro (ciò che è arrivato sui tuoi account di lavoro o una promessa o un fatto sul lavoro) e prepara la bozza in una conversazione non lavorativa, se ne hai una.

**Occasioni di seconda mano** controlla una ricerca su un sito di articoli usati, come Marktplaats, Vinted, eBay o Facebook Marketplace. Cerca sul sito con i filtri che vuoi, copia l’indirizzo dei risultati e incollalo dopo **Aggiungi**. Se vuoi, aggiungi filtri con parole tue, per esempio «sotto i 300, entro 30 km, no “per ricambi”». Ogni ricerca è una routine a sé, quindi aggiungila di nuovo per la successiva.

Ogni 3 ore la routine apre la ricerca nel browser di The Machine e controlla gli annunci che non ha ancora visto. Prezzo, distanza e parole da escludere vengono controllati per primi, con codice semplice.

Ogni nuovo annuncio che supera i controlli viene aperto. La tua IA ne valuta le condizioni in base a foto e descrizione, e il venditore in base alle recensioni, alla valutazione e all’età dell’account. Gli annunci interessanti vengono raccolti in un’attività, ciascuno con foto, titolo, prezzo e un breve giudizio. Tocca un annuncio per aprirlo nel browser di The Machine.

Finché l’attività è aperta, le nuove occasioni vengono aggiunte in cima, il conteggio aumenta e ricevi un’altra notifica, perché le buone occasioni durano poco. Segna l’attività come completata e la prossima occasione ne crea una nuova. Se un controllo non trova nulla di interessante, non cambia nulla.

La routine limita l’impatto sul sito e i costi: legge i risultati della ricerca una volta per esecuzione, apre al massimo 6 annunci per esecuzione con una pausa tra uno e l’altro e controlla al massimo 40 annunci al giorno per tutte le tue ricerche. Ogni controllo consiste in una breve domanda alla tua IA con una foto. La prima esecuzione controlla gli annunci più recenti e considera già visti gli altri, così quelle successive mostrano solo le novità.

Se il sito ti chiede di accedere, mostra una verifica antirobot o interrompe la lettura, un’attività te lo segnala e mostra **Apri** per visualizzare la pagina nel browser di The Machine. Accedi o supera la verifica tu. L’esecuzione successiva controllerà di nuovo la pagina. The Machine non accede mai al tuo posto e non risolve verifiche per te. Inoltre, non contatta i venditori, non fa offerte e non acquista nulla.

**Modifica ricerca** sulla scheda della routine permette di inserire un nuovo indirizzo o modificare i filtri. Con **Cambia quando** puoi impostare un’altra frequenza, per esempio «ogni 6 ore».

**Riordini** controlla le conferme degli ordini dei negozi online nella tua posta e individua gli articoli che acquisti spesso, come caffè, cibo per animali o vitamine. Quando è probabile che tu debba riacquistarne uno, crea un’attività con l’articolo, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto.

**Completa l’acquisto in negozio** apre [la pagina di pagamento del negozio](shop.md) con lo stesso articolo e la stessa quantità, se The Machine riesce a verificare la corrispondenza. In caso contrario, apre la pagina dell’articolo. Controlla l’ordine e paga sul sito del negozio. The Machine non acquista mai nulla per te.

Per creare un’attività servono almeno tre ordini dello stesso articolo, a intervalli regolari. Un acquisto occasionale o un intervallo insolito non basta. Per ora la routine legge i negozi che usano Shopify. La tua IA controlla solo le nuove email di ordini di questi negozi, con una breve domanda per ogni esecuzione. Queste attività non inviano notifiche. Se ordini di nuovo l’articolo, l’attività aperta viene chiusa.

**Unire i puntini** mette a confronto le conversazioni recenti una volta a settimana, per individuare attività che emergono solo collegando conversazioni diverse. Per esempio, tre clienti segnalano lo stesso bug e un’altra conversazione contiene la soluzione, oppure una data in famiglia coincide con una prenotazione.

Crea al massimo quattro attività a settimana. Ognuna riporta i messaggi collegati e include una bozza o un piano pronto. Lavoro e Personale non vengono mai mescolati. Un collegamento poco chiaro, una data già passata o un argomento già incluso in un’attività non generano una nuova attività. Le conversazioni già collegate non vengono collegate di nuovo. Se in una settimana non trova nulla di chiaro, mostra **Niente di nuovo**.

Ogni conversazione viene letta una volta e riletta solo quando arriva un nuovo messaggio. Perciò, in una settimana, la tua IA elabora solo poche brevi domande. **Esegui ora** avvia subito il controllo. **Provalo** in **Modifica** mostra cosa verrebbe creato, senza creare attività.

**Cos’è cambiato?** confronta ogni settimana i nuovi messaggi con quelli precedenti, nelle email e nelle chat (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e altri servizi), anche tra servizi diversi. Per esempio, un messaggio su WhatsApp può cambiare il significato di un’email di mesi prima. Lavoro e Personale non vengono mai confrontati. La funzione non è ancora disponibile per tutti: compare in Modelli solo sulle Machine in cui è stata attivata.

Una funzione appena lanciata potrebbe superare un’obiezione di un acquirente, un consiglio potrebbe rispondere a una nuova esigenza oppure una decisione che hai spiegato potrebbe basarsi su un’ipotesi non più valida.

L’attività spiega con chiarezza cosa è cambiato e rispetto a cosa, per esempio «Ora Acme dice che l’esportazione è disponibile; nell’email di marzo diceva che mancava» oppure «il tuo messaggio WhatsApp di marzo». Include entrambi i messaggi e una bozza o un confronto.

Non viene inviato nulla automaticamente. Le verifiche, gli anniversari, le newsletter e le notizie senza cambiamenti non creano attività. Con **Non serve** viene esclusa la conversazione precedente, anche se arriva un altro aggiornamento. La routine controlla un campione e crea al massimo quattro attività a settimana, quindi potrebbe non trovare tutto. **Ferma** interrompe i controlli.

**Scoperte** cerca sul web una volta a settimana ciò che potrebbe cambiare il tuo modo di lavorare: un finanziamento o una scadenza adatti al tuo lavoro, una regola che riguarda un progetto o uno strumento migliore per un problema nelle tue attività. Si basa sui tuoi progetti, sulle attività rimaste aperte per giorni, su ciò che ha imparato su di te e sugli interessi del tuo riepilogo. Spesso non trova nulla e, in quel caso, non crea attività.

Lavoro e Personale vengono controllati separatamente. Ogni scoperta crea un’attività discreta nell’area corrispondente, con una breve spiegazione e link alle fonti. Non cerca mai due volte la stessa cosa in una settimana e non ti mostra due volte la stessa pagina. Con **Non serve** e un motivo puoi orientare le ricerche. Se ci sono già due risultati sullo stesso argomento, non ne mostra altri. **Fallo** su una scoperta si limita a leggere e preparare una bozza. Per iscriversi o inviare qualcosa serve la tua conferma.

Le ricerche inviano solo parole in inglese semplice, parole tratte dagli argomenti del tuo riepilogo e l’anno in corso o quello successivo, per esempio «finanziamento per l’innovazione di una piccola azienda software». Tutte le altre parole vengono escluse: nomi di persone, aziende, progetti e luoghi, domini email, numeri e indirizzi. Le parole modificate orientano la ricerca, ma la routine continua a usare il proprio codice e non influiscono mai su ciò che può inviare durante una ricerca.

Le ricerche passano dal servizio di ricerca sul web già disponibile sulla tua Machine. Ogni esecuzione ha un limite al numero di ricerche e all’uso dell’IA, e si interrompe quando lo raggiunge.

Finché una routine usa le istruzioni di un modello, viene eseguita con il proprio codice, senza usare il tuo piano IA. Per esempio, Pulizia spam elenca con il codice le nuove email di mittenti sconosciuti e pone alla tua IA una breve domanda solo quando ce ne sono. Restare in contatto chiede informazioni solo sulle una o due persone selezionate. Se cambi il nome, le istruzioni restano invariate. Dopo che modifichi le istruzioni, la routine si comporta come qualsiasi altra e le segue.

Pulizia newsletter e Pulizia spam continuano a creare un’unica attività, con una scelta per ogni email. Se modifichi Compleanni, il risultato include al massimo una bozza, non un’attività per ogni persona. **Torna al modello** in **Modifica** ripristina le istruzioni originali.

## Cosa fa una routine

All’orario previsto, la tua Machine legge ciò che serve, per esempio i tuoi messaggi, le riunioni e il Graph, e pubblica il risultato nella pagina Routine. Ogni risultato indica **Pronta**, **Niente di nuovo** con una spiegazione oppure **Non ha funzionato** con una spiegazione. Un’esecuzione che termina senza un risultato conta come non riuscita, mai come completata.

Le routine si limitano a leggere: messaggi, pagine web, GitHub e siti come X nel browser. Non inviano messaggi, non rispondono, non pubblicano e non modificano nulla. Aprono le pagine trovate nei contenuti letti o in una ricerca, indirizzi web semplici e siti conosciuti, mai un indirizzo creato per trasmettere ciò che hanno letto. Solo un modello può modificare le email, e solo dopo la tua conferma nell’attività.

Se il lavoro di una routine prevede un post o un messaggio, esegue tutti i passaggi fino a quello finale e mostra la bozza, per esempio **Pubblicherà su X:**. Dopo un’esecuzione reale, la bozza diventa un’attività da approvare. Una prova mostra solo il risultato.

Il nome indica di cosa si occupa la routine e dove va il risultato. La voce **Dalla tua routine** sotto il nome apre la routine. Il pulsante indica il passaggio, per esempio **Prepara il post**: prepara il contenuto senza pubblicarlo. Puoi pubblicarlo dal risultato. Se The Machine non può farlo per te, il pulsante apre la pagina in cui puoi pubblicarlo.

L’attività viene creata nell’area dell’account da cui sarà inviata, per esempio Lavoro per l’account X della tua azienda. Non dovrai quindi spostarla.

Un’esecuzione può seguire le [skill](skills.md) attive, scelte in base al lavoro della routine. Vengono lette per intero solo quelle pertinenti. Nel risultato sono indicate sotto **Usate:**. Una skill non fa mai inviare o modificare nulla a una routine.

Le tue routine si trovano sotto **Le tue routine**, dopo gli eventuali suggerimenti. I risultati lunghi vengono compressi in un’anteprima breve. Tocca **Mostra altro** o il risultato per aprirlo.

Ogni esecuzione tiene conto dell’ultimo risultato, così può indicare cosa è cambiato da allora.

Dopo un’esecuzione riuscita, la tua Machine può creare una procedura per le letture da ripetere ogni volta, come quali email o modifiche di GitHub controllare. Le esecuzioni successive le controllano per prime con codice semplice. L’IA seleziona solo ciò che conta e lo scrive, usando meno token. La procedura si limita a leggere. Se smette di funzionare, la routine ripete la lettura da sola e la corregge. La procedura compare sotto **Avanzate: passaggi di script** nel menu ⋯.

## Giorni saltati

Se la tua Machine è spenta o occupata, le esecuzioni perse non si accumulano: viene eseguita una sola volta quella più recente. Ogni data viene elaborata una sola volta, anche dopo un riavvio.

Le routine vengono eseguite una alla volta e aspettano quando il budget di utilizzo del tuo piano IA è basso, come tutti i processi in background. **Esegui ora** avvia la routine subito, prima delle esecuzioni programmate. Quando è pronta, il risultato compare sulla scheda. Se un’esecuzione si blocca o non può partire quel giorno, viene indicata come non riuscita e il controllo viene ripetuto all’esecuzione successiva.

## Modificala o interrompila

Trovi queste opzioni nel menu ⋯ della routine. **Modifica** cambia il nome e le istruzioni; la frequenza e i risultati precedenti restano invariati. **Cambia quando** permette di impostare una nuova frequenza con parole tue, per esempio «ogni giorno feriale alle 8». Entrambe le opzioni mostrano **Salva** e **Annulla**. Sul computer puoi anche annullare con Esc o facendo clic fuori dalla finestra.

In **Modifica**, **Provalo** esegue una volta le nuove istruzioni e ne mostra il risultato. La routine resta invariata finché non tocchi **Salva**.

**Metti in pausa** interrompe le esecuzioni finché non tocchi **Riprendi** sulla scheda. Le routine in pausa si trovano sotto **In pausa**, dopo le tue routine. Le esecuzioni saltate durante la pausa non verranno recuperate. **Ferma** interrompe definitivamente una routine.

Puoi avere fino a 20 routine, comprese quelle in pausa. Per aggiungerne un’altra, fermane una.

Quando usi **Chiedi modifiche** sull’attività di una routine o scrivi nella sua chat, e la nota vale per tutte le esecuzioni, per esempio «non usare mai emoji», l’attività propone **Cambia anche la routine**, nell’attività e nella chat, sotto la risposta. Mostra le modifiche alle istruzioni della routine. La routine cambia solo quando tocchi **Cambiala**. **Lasciala così** mantiene le istruzioni attuali. Se la modifica riguarda solo la bozza, non viene mostrata nessuna opzione.

## Avanzate: passaggi di script

Non serve scrivere script. Spiega con parole tue cosa deve fare una routine e la tua Machine si occupa del resto.

Per chi ha più esperienza, una routine può anche eseguire comandi personalizzati sulla tua Machine. Nel menu ⋯, scegli **Avanzate: passaggi di script**. **Modifica** mostra i passaggi solo se la routine ne contiene già. **Recupera dati** esegue prima un comando, nella sua cartella (la cartella Home se non ne indichi una), per un massimo di secondi specificato. Il risultato del comando viene passato all’esecuzione. Se non ci sono istruzioni, il risultato del comando diventa il risultato della routine.

Se due esecuzioni falliscono per lo stesso motivo, la tua Machine controlla se una skill è disattivata, se manca un comando o una cartella, se non è possibile accedervi o se manca una pagina di ricerca. In tal caso te lo comunica una volta e mette la routine in attesa. Apri la routine per correggere il problema. Le esecuzioni automatiche riprendono quando tutto funziona di nuovo. Se avevi messo in pausa la routine, resta in pausa.

Interruzioni temporanee, limiti di utilizzo, timeout del browser e **Niente di nuovo** non mettono una routine in attesa. **Provalo** non conta tra i due errori.

**Verifica** riceve il risultato come input al termine dell’esecuzione. Se si interrompe con un errore, l’esecuzione mostra **Non ha funzionato** e il messaggio della verifica. Anche un errore del comando Recupera dati viene mostrato allo stesso modo.

Ogni comando deve stare su una sola riga e viene eseguito senza shell: niente pipe o variabili. I passaggi di script sono tuoi e si impostano solo nella dashboard. Una prova e **Provalo** eseguono anche Recupera dati e lo indicano, ma non inviano né salvano nulla. Una routine non invia mai nulla, quindi un passaggio di script deve limitarsi a leggere.

## Dai tuoi job di OpenClaw

Se in passato hai creato job programmati in OpenClaw, la tua Machine li legge, senza modificarli, e propone come routine quelli compatibili, sotto **Suggerito**. Ognuno è stato eseguito una volta, quindi puoi vedere un risultato reale.

La routine mantiene le correzioni che hai apportato al job ed esclude ciò che ha inviato o pubblicato. Se un job eseguiva uno script o leggeva i dati raccolti da un job con script, lo include come Recupera dati. **Aggiungi** lo trasforma in una routine; con **No, grazie** non ti verrà più chiesto di aggiungere quel job. Se un job ti ricordava di fare qualcosa, su Attività viene proposta invece un’attività ricorrente.

Prima di aggiungere un suggerimento, **Modifica** e **Cambia quando** nel menu ⋯ permettono di modificarlo come qualsiasi routine. **Esegui di nuovo** lo avvia subito con le istruzioni attuali, così puoi vedere risultati più recenti, per esempio dopo un fine settimana tranquillo. Si limita a leggere, viene eseguito una volta per tocco e il nuovo risultato sostituisce quello precedente.

Se in passato la chat di un’attività ha creato un job del genere, viene proposto anche sotto **Suggerito**, con un link all’attività. Con **Aggiungi**, nello stesso momento il vecchio job viene disattivato, così non parte due volte.

Puoi avere al massimo tre altri suggerimenti in attesa. Dopo una settimana di esecuzioni riuscite, la routine chiede **Disattivare il vecchio job di OpenClaw?**. Il job viene disattivato solo se tocchi **Disattiva**. Puoi riattivarlo in OpenClaw. **Tienilo** lascia attivi entrambi.

## In base a quello che fai

La tua Machine individua anche le attività che svolgi regolarmente e le propone come routine sotto **Suggerito**, anche senza OpenClaw. Cerca:

- la stessa richiesta fatta almeno tre volte di seguito, come «riepiloga i ticket di assistenza aperti» ogni lunedì;
- un’email che invii regolarmente, come un resoconto settimanale al tuo team;
- newsletter e email di aggiornamento che arrivano ogni settimana;
- un canale Slack molto attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una alla volta sempre alla stessa persona, come le email della scuola e delle attività extrascolastiche che inoltri al partner: un riepilogo settimanale evita di doverle inoltrare;
- la stessa richiesta a cui rispondi regolarmente, come un’approvazione mensile per la stessa persona.

Ogni suggerimento indica cosa ha rilevato, per esempio «Richiesto 4 volte di seguito» o «Inoltrate 6 email a Sam in 3 settimane». È stato eseguito una volta, quindi puoi vedere un risultato reale. Potrebbe trattarsi di un riepilogo per il team, un promemoria prima di una riunione settimanale, un resoconto dell’assistenza o dello sviluppo, un aggiornamento sui tuoi numeri o un riepilogo delle newsletter che ricevi.

La routine propone solo attività specifiche per te e chiaramente utili: per esempio, un riepilogo di notizie basato solo sulle tue newsletter, mai uno generico. Se non trova nulla di adatto, non propone suggerimenti.

Controlla al massimo una volta al giorno e propone al massimo un nuovo suggerimento a settimana, senza inviare notifiche. Con **No, grazie** il suggerimento non verrà più mostrato. Gli inoltri e le risposte restano associati all’account da cui sono stati inviati, così Lavoro e Personale non si mescolano. Tutto resta sulla tua Machine. Se chiudi regolarmente un’attività, viene proposta un’attività ricorrente.

## Routine e attività ricorrenti

Dipende da chi svolge il lavoro ogni volta. Se lo fai tu, un’[attività ricorrente](recurring.md) te la ripropone. Se la svolge la tua Machine, si tratta di una routine, anche se devi ancora approvare la bozza che prepara. Se la chiedi in una chat, viene scelta l’opzione giusta. Usa un’attività ricorrente per «paga l’affitto il primo del mese» e una routine per «ogni venerdì dimmi quali trattative si sono arenate».
