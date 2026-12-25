---
title: Routine
area: cards
summary: La tua Machine svolge attività da sola, con una certa frequenza, come riepilogare ogni lunedì le trattative aperte. Si limita a leggere.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: bb080dc28d63bb65
---
## Creane una

Apri **Routine** nella barra laterale e scrivi in una riga cosa deve fare e quando: «ogni lunedì alle 9, riepiloga le trattative aperte» oppure «ogni mattina dei giorni feriali, elenca le email a cui devo ancora rispondere». Poi tocca **Aggiungi**.

Se non indichi un orario, la routine viene eseguita alle 8:00, secondo l’orologio della tua Machine. Alla prima esecuzione le viene assegnato un nome breve.

**Aggiungi** avvia prima un’esecuzione di prova, così puoi vedere il risultato prima di tenerla. Non viene inviato né salvato nulla. Poi **Aggiungi** la mantiene attiva con la frequenza scelta, **Cambia** prova altre parole o un nuovo nome e **Annulla** la elimina.

## Chiedine una in una chat

Nella chat di un’attività, nella chat con The Machine o in [Parla](talk-live.md), basta chiedere: «possiamo ripetere questa attività ogni settimana?», «tieni d’occhio questa cosa», «fallo ogni primo lunedì fino al 15 giugno». Si attiva subito, senza un’esecuzione di prova, e la chat mostra il nome, la frequenza e la prossima esecuzione, con **Apri** e **Cambia**.

Una routine che chiedi per un’attività si basa su di essa: a ogni esecuzione legge il risultato dell’attività e a chi hai già scritto, così nessuno riceve due volte lo stesso messaggio. Nell’attività compare «Si ripete ogni mercoledì», anche quando è completata. Tocca la dicitura per aprire la routine.

Quando un’esecuzione deve preparare dei messaggi, fino a tre vengono raccolti in un’attività, pronta per essere letta e **Invia**ta. Non parte nulla da solo. Se il risultato non include messaggi, ricevi una notifica. Se non trova niente di nuovo, non succede nulla.

Puoi chiedere informazioni sulle routine allo stesso modo: «cosa fai per me ogni settimana?», «sposta alle 9», «mettila in pausa», «eseguila ora», «smetti di ripeterla». Quando una risposta dice che qualcosa è stato programmato, è così: prima di mostrartela, The Machine verifica la risposta rispetto alle tue routine.

## Quando succede qualcosa

Una routine può anche avviarsi quando arriva un messaggio. Inizia con «ogni volta che», poi indica cosa succede, una virgola e cosa fare: «ogni volta che un cliente segnala un bug, controlla su GitHub se ci sono segnalazioni già esistenti e prepara un messaggio di risposta». Aggiungi una condizione con «solo se»: «ogni volta che arriva una fattura, solo se supera 1.000, aggiungila al mio foglio».

La prova è una **Verifica con la cronologia**: elenca i messaggi degli ultimi 14 giorni che l’avrebbero avviata e non esegue nulla. Se la posta in arrivo è molto attiva, controlla gli ultimi messaggi, fino a qualche centinaio, e indica fin dove è arrivata. Se i tuoi messaggi iniziano più tardi, per esempio perché hai appena collegato una casella, indica da quando. Seleziona **Verifica con la cronologia** sulla scheda per ripetere il controllo. La scheda mostra **Quando** e cosa succede al posto della frequenza.

**Provala sull’ultima** esegue davvero la routine sul messaggio più recente trovato e mostra il risultato, insieme a quello che ha letto e a quello che ha escluso. Non invia né salva nulla. **Provalo sul prossimo** passa a un altro messaggio.

Per eseguire una skill in questo modo, seleziona **Esegui quando…** nella sezione Apprendimento > Skill. Sulla scheda compare il nome della skill.

La routine controlla la posta e le chat, a meno che le tue parole non indichino un servizio («su Slack», «via email») o una riunione («un invito a una riunione»). Indica un indirizzo o un dominio («chiunque da acme.com») per controllare solo quelli. Indica un’azienda, Lavoro o Personale per limitare la ricerca a quell’area.

Controlla solo i messaggi arrivati dopo che l’hai aggiunta o ripresa. Non viene mai eseguita sulla cronologia importata, sui messaggi importati inizialmente da un account appena collegato, sui tuoi messaggi o su qualsiasi contenuto creato da The Machine, come una bozza di una routine.

Ogni esecuzione resta nell’area dei messaggi che l’hanno avviata: legge solo i messaggi di quell’area e usa solo ciò che The Machine ha imparato lì. Le bozze vengono salvate in un’attività, come per qualsiasi routine.

Prima vengono applicati i controlli semplici: il tipo di messaggio, chi l’ha inviato e la sua area. Solo quando le tue parole richiedono una valutazione, per esempio «segnala un bug», un piccolo modello di IA legge i nuovi messaggi, in gruppi e con un limite giornaliero, per contenere i costi.

I messaggi nella stessa conversazione avviano una sola esecuzione; una conversazione che ne ha già avviata una non ne avvia un’altra per 12 ore. Un messaggio diretto su Slack conta come una conversazione, mentre un canale viene suddiviso per thread. Una nuova risposta di un cliente in una conversazione Intercom conta come un nuovo messaggio e viene letta dal piccolo modello. Se un’esecuzione è ancora in attesa, include anche i nuovi messaggi.

La scheda indica quante esecuzioni avvia al giorno: fino a 50, a meno che tu non scelga un altro numero. In **Cambia quando** trovi Esecuzioni al giorno: 20, 50, 100 o Nessun limite. Quando finisce il limite giornaliero, la scheda mostra In pausa per oggi e conta i messaggi esclusi. Se aumenti il limite, la routine riparte subito.

Con Nessun limite continuano ad applicarsi sia il limite giornaliero ai messaggi controllati dal piccolo modello sia il tuo budget di utilizzo. Si applica anche il budget giornaliero di utilizzo della routine: quando finisce, la routine viene messa in pausa fino al giorno dopo.

**Cambia quando** permette di passare da una frequenza alle istruzioni «ogni volta che…». **Metti in pausa** interrompe i controlli. Dopo aver selezionato **Riprendi**, la routine riparte dai messaggi che arrivano da quel momento.

## Modelli

In fondo alla sezione Routine, **Aggiungi** in **Modelli** attiva una routine pronta. Viene eseguita subito una volta, poi ogni mattina alle 7:30 (Pulizia spam ogni ora, Occasioni di seconda mano ogni 3 ore, Unire i puntini, Cos’è cambiato? e Scoperte una volta a settimana, Abbonamenti e prove una volta al mese). La scheda mostra le istruzioni, come per qualsiasi routine. **Modifica** permette di cambiarle o di rinominare la routine.

Se hai collegato GitHub o Stripe, l’elenco inizia con un esempio di routine che si avvia quando succede qualcosa:

- «Ogni volta che un controllo non va a buon fine su main in GitHub, dimmi cosa si è rotto e perché»
- «Ogni volta che un pagamento Stripe non va a buon fine, prepara un’email cordiale per il cliente»

**Aggiungi** mostra prima la verifica con la cronologia. Se selezioni **Aggiungi** anche lì, la routine viene attivata. Le informazioni che fornisce sono sulla scheda e in una notifica; le bozze vengono salvate in un’attività. L’esempio scompare quando una tua routine viene eseguita su quel servizio.

Quando arrivano molte newsletter e Pulizia newsletter è disattivata (almeno 25 in una settimana, da almeno 5 mittenti), sopra le attività compare una riga con il numero di newsletter e l’azione suggerita, insieme a **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo se in una settimana hai spostato manualmente nello spam almeno 5 email. **Attiva** la aggiunge come farebbe **Aggiungi**. Selezionando **No, grazie**, non viene proposta di nuovo. Non vengono mai riproposti i modelli che avevi già.

**Pulizia newsletter** crea un’attività per ogni area (lavoro e personale) con le newsletter del giorno precedente. Per ciascuna puoi scegliere **Tieni** o **Disiscriviti**. La disiscrizione usa il link diretto della mailing list oppure, se è attivo l’invio, invia un’email di disiscrizione dal tuo indirizzo. In caso contrario, The Machine usa la pagina della lista nel proprio browser. Se la pagina richiede l’accesso, un CAPTCHA o una scelta, dovrai occupartene tu: la riga spiega il motivo e mostra **Apri la pagina di disiscrizione**.

Se non vuoi attività da una lista, ma vuoi continuare a ricevere le sue email, scrivi «Da questa lista non serve creare attività» nella chat di una delle email.

Le ricevute, gli ordini e gli avvisi di pagamento vengono esclusi. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, vengono elencate sotto il nome di chi le ha scritte e non ti fanno mai disiscrivere dal gruppo. Se il mittente non offre una modalità di disiscrizione, nella riga compare **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni area con le email di mittenti sconosciuti che sembrano spam. Per ciascuna puoi scegliere **Spam** o **Non è spam**. Outlook sposta lo spam in Posta indesiderata e Gmail lo segnala come spam. Il controllo avviene ogni ora, quindi di solito lo spam viene individuato prima che tu lo veda. Quando l’attività è aperta, il nuovo spam viene aggiunto alla stessa.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, non è possibile spostare le email nello spam. In questo caso, **Spam** mostra un link per segnalarle su Gmail e The Machine memorizza il mittente come spam. Se non hai collegato un account di posta, il modello mostra **Collega la posta** al posto di **Aggiungi**.

Un mittente è sconosciuto se non gli hai mai scritto. Una risposta che inizia con «Re:» viene considerata parte di una conversazione solo se hai scritto in quel thread. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, vengono attribuite a chi le ha scritte, non al gruppo.

Non ti verrà chiesto di nuovo cosa fare con un mittente per cui hai selezionato **Non è spam** in quella casella di posta. Se un mittente che hai segnalato come spam, nell’attività o nella casella di posta, riesce a inviare di nuovo un’email a quella casella, comparirà nell’attività successiva come **Già segnato come spam**, con **Spam** già selezionato. Basta un tocco per confermare.

**Spam** sposta solo quell’email, non il resto della conversazione. Le email ricevute tramite un gruppo o una mailing list vengono controllate ogni volta come nuove. Anche le email che hai spostato manualmente nello spam aiutano a individuare messaggi simili.

Non cambia nulla finché non confermi nell’attività o non dici di sì in [Parla](talk-live.md). Tocca il mittente per leggere prima l’email: resterà non letta e non cambierà nulla. Puoi leggere una newsletter mentre le immagini si caricano. Da Pulizia spam, le immagini dal web non vengono caricate, così il mittente non può sapere che l’hai aperta.

Non ti verrà chiesto di nuovo cosa fare con i mittenti per cui hai già scelto. Se in un giorno non arrivano newsletter o spam, non viene creata un’attività. Queste attività non inviano mai notifiche.

Quando hai scelto cosa fare per tutti i mittenti, l’attività indica che è terminata e mostra **Segna come completata**.

**Riepilogo giornaliero** seleziona, una volta al giorno, i pochi contenuti delle newsletter che vale la pena leggere e li raccoglie in un’attività. Per ciascuno spiega in una riga perché potrebbe interessarti. Tocca un contenuto per leggere l’email oppure seleziona **Apri nella tua posta**. Vengono considerate solo le newsletter, mai le email personali, le ricevute o i mittenti da cui ti sei disiscritto, e mai i messaggi che hai già letto. Se non c’è niente di interessante, non viene creata un’attività.

La routine impara cosa ti interessa da ciò che apri, aggiungi ai preferiti o archivi senza leggere, e dalle opzioni **Altri così** e **Meno così** su ciascun contenuto. Gli argomenti usati per la selezione sono sulla scheda della routine, sotto **Più su** e **Meno su**. Rimuovi un argomento con × o aggiungine uno. Quelli tratteggiati sono stati individuati dalla routine. Un nuovo riepilogo sostituisce quello ancora aperto e non invia mai notifiche.

Legge solo il mittente, l’oggetto e l’inizio di ogni nuova newsletter, poi pone alla tua IA una breve domanda al giorno, entro un limite, per contenere i costi. **Cambia quando** permette di impostare l’orario. Una volta modificate le istruzioni, la routine si comporta come qualsiasi altra e le segue.

**Compleanni** crea un’attività per ogni persona a te vicina che compie gli anni oggi: persone a cui scrivi tu, come amici, familiari e contatti abituali. Per ciascuna prepara un breve augurio nel canale che usi di solito, come la chat WhatsApp o il thread email, nella sua lingua. L’augurio viene inviato solo quando lo invii tu. Se oggi non compie gli anni nessuno, non viene creata un’attività.

I compleanni provengono dai tuoi calendari (gli eventi compleanno e il calendario Compleanni di Google, letti ogni mattina anche se non sono sincronizzati, e il calendario Compleanni di Outlook), dai tuoi contatti Google su una Machine ospitata autonomamente e da un campo data chiamato Birthday di una persona nel Graph. Se nessuno di questi contiene ancora un compleanno, il risultato mostra **Nessuna informazione sui compleanni** e spiega come aggiungerne.

**Importa i compleanni da Facebook**: dopo aver attivato Compleanni, un’attività ti propone di leggere la pagina dei compleanni di Facebook. Tocca **Importa**: The Machine apre la pagina nel proprio browser, scorre fino a caricare tutti i mesi e legge il nome e il compleanno di ciascun amico. Mostra quanti compleanni ha trovato e quali persone corrispondono a contatti nel Graph in base a nome e cognome. Se più persone hanno lo stesso nome, vengono escluse e indicate nell’elenco.

Solo **Salva** li memorizza nella pagina di ciascuna persona: il compleanno e, se non ha ancora una foto, l’immagine del profilo Facebook. I compleanni e le foto che hai impostato restano invariati e le foto già presenti non vengono mai sostituite. Non viene scritto nulla su Facebook.

La pagina non viene riletta automaticamente: per farlo, seleziona **Importa di nuovo** nell’attività. Perché funzioni, il browser deve aver effettuato l’accesso a Facebook. Se non è così, seleziona **Accedi a Facebook** nell’attività e accedi da lì. Una volta effettuato l’accesso, la pagina viene letta automaticamente. The Machine non accede mai al tuo posto.

Gli amici che non sono nel Graph vengono conteggiati e vengono mostrati alcuni nomi. **Aggiungi … come contatti personali** li aggiunge tutti in una volta, anche dopo aver selezionato Salva. Per ciascuno vengono aggiunti nome e compleanno, senza condividerli con un Fleet di lavoro. Vengono esclusi i nomi già presenti nel Graph e quelli di persone che avevi eliminato definitivamente. I promemoria di compleanno vengono comunque creati solo per le persone a cui scrivi.

Selezionando **Annulla** nell’attività, rimuovi esattamente quelle persone, anche dopo **Importa di nuovo**.

**Abbonamenti e prove** controlla una volta al mese le ricevute, le fatture e gli avvisi di rinnovo e raccoglie gli abbonamenti in un’unica attività. Per ciascuno indica il costo, la prossima data di addebito e un avviso se una prova sta per finire o il prezzo è aumentato. Elenca solo gli abbonamenti che riesce a identificare con certezza. Se non ne trova, non viene creata un’attività.

Per ciascuno scegli **Tieni** o **Disdici**. Non ti verrà chiesto di nuovo cosa fare per gli abbonamenti che tieni, a meno che il prezzo non cambi. **Disdici** apre la pagina di disdetta oppure prepara un’email in cui chiedi di disdire. L’email parte solo quando la invii tu. Tra un controllo e l’altro, la routine verifica ogni giorno e crea un’attività se un addebito di prova o un rinnovo è previsto entro 7 giorni.

Se vuoi che la disdetta venga completata sul sito, per esempio passando a un piano gratuito, chiedilo nella chat dell’attività. La richiesta vale come tua autorizzazione: The Machine completa l’operazione nel proprio browser. Qualsiasi operazione in più rispetto a quella che hai chiesto aspetta la tua conferma (vedi [Fallo](do-it.md)).

**Restare in contatto** ti ricorda ogni tanto di farti sentire con una persona a te vicina, ma solo quando c’è un motivo concreto. Sulla scheda scegli chi includere da un breve elenco di persone con cui scambi messaggi da mesi, scrivendo entrambi. Oppure tocca **Qualcun altro** per trovare nel Graph qualsiasi altra persona per nome o indirizzo. Premi Invio per aggiungere il primo risultato, Esc per chiudere. I contatti di lavoro e i colleghi non compaiono. Per rimuovere una persona, tocca ×.

Ricevi un promemoria solo se è passato molto più tempo del solito dall’ultima conversazione e c’è qualcosa di specifico da dire: una novità che la persona ha condiviso, anche nel riepilogo sulla sua pagina, una promessa ancora in sospeso o un messaggio a cui non hai mai risposto.

Le novità con una data futura, come un trasloco il mese prossimo, vengono ricontrollate subito dopo quella data, insieme ai messaggi più recenti. Viene creata un’attività con il motivo e un breve messaggio già pronto nel canale che usi di solito, nella lingua della persona. Il messaggio viene inviato solo quando lo invii tu. Se non c’è niente da dire, non viene creata un’attività.

La routine invia al massimo due promemoria a settimana, uno al mese per persona, e non ne invia a chi hai sentito di recente. Se selezioni **Non serve** su un promemoria, la routine aspetta più a lungo prima di riproporlo per quella persona. Ogni volta l’attesa aumenta.

Non invia mai notifiche e resta nell’area Personale: non viene mai condivisa con un Fleet di lavoro, non si basa mai su contenuti di lavoro (ciò che è arrivato sui tuoi account di lavoro o una promessa o un fatto sul lavoro) e, se possibile, prepara il messaggio in una conversazione fuori dal lavoro.

**Occasioni di seconda mano** controlla una ricerca su un sito di articoli di seconda mano, come Marktplaats, Vinted, eBay o Facebook Marketplace. Cerca sul sito applicando i filtri che vuoi, copia l’indirizzo dei risultati e incollalo dopo aver selezionato **Aggiungi**. Se vuoi, aggiungi altri filtri con parole tue, come «sotto i 300, entro 30 km, non “per pezzi di ricambio”». Ogni ricerca è una routine a sé, quindi aggiungila di nuovo per la successiva.

Ogni 3 ore apre la ricerca nel browser della tua Machine e cerca annunci che non ha ancora visto. Prezzo, distanza e parole da escludere vengono controllati prima, con codice semplice.

Ogni nuovo annuncio che supera i controlli viene aperto. La tua IA ne valuta le condizioni dalla foto e dalla descrizione e valuta il venditore in base alle recensioni, alla valutazione e all’età dell’account. Gli annunci più interessanti vengono raccolti in un’attività, ciascuno con foto, titolo, prezzo e un breve giudizio. Tocca un annuncio per aprirlo nel browser della tua Machine.

Mentre l’attività è aperta, i nuovi annunci vengono aggiunti in cima, il conteggio aumenta e ricevi un’altra notifica, perché le occasioni interessanti spariscono in fretta. Quando segni l’attività come completata, la prossima occasione crea una nuova attività. Se un’esecuzione non trova niente di interessante, non cambia nulla.

Per contenere i costi e non disturbare i siti, la routine legge la ricerca una sola volta per esecuzione, apre al massimo 6 annunci con una pausa tra uno e l’altro e controlla al massimo 40 annunci al giorno per tutte le tue ricerche. Ogni controllo consiste in una breve domanda alla tua IA con una foto. Alla prima esecuzione controlla gli annunci più recenti e segna gli altri come già visti, così quelle successive mostrano solo le novità.

Se il sito chiede di accedere, mostra una verifica ant robot o impedisce la lettura, un’attività te lo segnala e mostra **Apri** per visualizzare la pagina nel browser della tua Machine. Accedi o completa la verifica tu stesso; l’esecuzione successiva leggerà di nuovo la pagina. The Machine non accede mai al tuo posto, non supera le verifiche, non contatta i venditori, non fa offerte e non compra.

**Modifica ricerca** sulla scheda della routine permette di inserire un nuovo indirizzo o modificare i filtri. **Cambia quando** permette di scegliere un’altra frequenza, come «ogni 6 ore».

**Riordini** legge le conferme d’ordine dei negozi online nella tua posta e individua gli articoli che compri regolarmente, come caffè, cibo per animali o vitamine. Quando è probabile che sia ora di ricomprarne uno, crea un’attività con l’articolo, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto.

**Completa l’acquisto in negozio** apre il [carrello del negozio](shop.md) con lo stesso articolo e la stessa quantità, se The Machine riesce a verificare che si tratta del prodotto giusto. Altrimenti, apre la pagina dell’articolo. Controlla l’ordine e paga sul sito del negozio. The Machine non acquista mai nulla al posto tuo.

Servono almeno tre ordini dello stesso articolo a intervalli regolari, quindi un acquisto singolo o un intervallo insolito non crea un’attività. Per ora la routine legge i negozi che usano Shopify. La tua IA legge solo le nuove email d’ordine di quei negozi, con una breve domanda per ogni esecuzione. Queste attività non inviano mai notifiche e un nuovo ordine dell’articolo chiude l’attività aperta.

**Unire i puntini** mette a confronto i tuoi thread recenti una volta a settimana, per trovare attività che emergono solo collegando conversazioni separate. Per esempio, tre clienti segnalano lo stesso bug e in un altro thread c’è la soluzione, oppure una data di famiglia coincide con una prenotazione.

Crea al massimo quattro attività a settimana, ognuna con le citazioni dei messaggi collegati e una bozza o un piano pronto. Le aree Lavoro e Personale non vengono mai mescolate. Se il collegamento è debole, la data è già passata o un’attività copre già l’argomento, non viene creata un’attività. I thread già collegati non vengono collegati di nuovo. Se non trova niente di chiaro in una settimana, mostra **Niente di nuovo**.

Legge ogni thread una volta e lo rilegge solo quando arriva un nuovo messaggio, quindi ogni settimana bastano poche domande brevi alla tua IA. **Esegui ora** avvia subito la routine. **Provalo** in **Modifica** mostra cosa verrebbe creato, senza creare attività.

**Cos’è cambiato?** confronta ogni settimana i nuovi messaggi con quelli più vecchi, nelle email e nelle chat (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e altri), anche tra servizi diversi. Per esempio, un messaggio WhatsApp può cambiare il significato di un’email di mesi prima. Lavoro e Personale non vengono mai confrontati. La routine non è ancora disponibile per tutti: compare in Modelli solo sulle Machine per cui è stata attivata.

Una funzione che hai lanciato potrebbe superare l’obiezione di un acquirente, una raccomandazione potrebbe rispondere a una nuova esigenza oppure una decisione che hai spiegato potrebbe basarsi su un’ipotesi che non è più valida.

Un’attività spiega chiaramente cosa è cambiato e rispetto a cosa, per esempio «Acme ora dice che l’esportazione è disponibile; nell’email di marzo diceva che mancava» oppure «il tuo messaggio WhatsApp di marzo», e include entrambi i messaggi insieme a una bozza o a un confronto.

Non viene inviato nulla automaticamente. I messaggi di controllo, gli anniversari, le newsletter e le notizie senza cambiamenti non creano attività. Selezionando **Non serve**, escludi quel thread precedente anche se arriva un altro aggiornamento. La routine controlla un campione e crea al massimo quattro attività a settimana, quindi potrebbe non trovare una corrispondenza. **Ferma** interrompe i controlli.

**Scoperte** cerca sul web una volta a settimana informazioni che potrebbero cambiare il tuo modo di lavorare: un finanziamento o una scadenza adatti al tuo lavoro, una regola che riguarda un progetto o uno strumento migliore per un problema nelle tue attività. La ricerca si basa sui tuoi progetti, sulle attività rimaste aperte per giorni, su ciò che ha imparato su di te e sugli argomenti che ti interessano nel riepilogo. È normale che non trovi nulla: in quel caso non viene creata un’attività.

Lavoro e Personale vengono esaminati separatamente. Ogni scoperta diventa un’attività discreta nella rispettiva area, con una breve spiegazione e link alle fonti. La routine non cerca mai due volte la stessa cosa in una settimana e non ti mostra due volte la stessa pagina. Selezionando **Non serve** e indicando un motivo, puoi orientare la ricerca; due attività sullo stesso argomento la interrompono. **Fallo** su una scoperta serve solo a leggere e preparare una bozza: per iscriversi o inviare qualcosa serve la tua autorizzazione.

Le ricerche inviano solo parole semplici in inglese, parole tratte dagli argomenti del riepilogo e l’anno in corso o quello successivo, per esempio «small software firm innovation grant». Tutte le altre parole vengono escluse: nomi di persone, aziende, progetti e luoghi, domini email, numeri e indirizzi. Le parole che modifichi orientano la ricerca, ma la routine continua a funzionare con il proprio codice e non cambiano mai ciò che può essere inviato durante una ricerca.

Le ricerche passano dal servizio di ricerca web già configurato sulla tua Machine. Ogni esecuzione ha un limite per le ricerche e l’uso dell’IA e si interrompe quando lo raggiunge.

Finché la routine di un modello mantiene le istruzioni originali, viene eseguita con il proprio codice, senza usare il tuo piano IA (Pulizia spam elenca prima con il codice le nuove email di mittenti sconosciuti e pone una breve domanda alla tua IA solo se ne trova; Restare in contatto chiede informazioni solo su una o due persone selezionate). Se le dai un nuovo nome, continua a funzionare così. Una volta modificate le istruzioni, si comporta come qualsiasi routine e le segue.

Pulizia newsletter e Pulizia spam continuano a creare la stessa attività, con una scelta per ogni email. Una routine Compleanni modificata mostra il risultato e al massimo una bozza, non un’attività per ogni persona. **Torna al modello** in **Modifica** ripristina le istruzioni originali.

## Cosa fa una routine

All’orario impostato, la tua Machine legge ciò che le serve, come i tuoi messaggi, le riunioni e il Graph, e mostra il risultato nella pagina Routine. Ogni risultato indica **Pronta**, **Niente di nuovo** (con il motivo) o **Non ha funzionato** (con il motivo). Un’esecuzione che termina senza un risultato conta come non riuscita, mai come completata.

Le routine si limitano a leggere: i tuoi messaggi, le pagine web, GitHub e siti come X nel browser. Non inviano messaggi, rispondono, pubblicano o modificano nulla. Aprono le pagine trovate tra i contenuti letti o con una ricerca, indirizzi di pagine semplici e siti noti, mai un indirizzo creato per trasmettere ciò che hanno letto. Solo un modello può modificare la posta e solo quello che confermi nella relativa attività.

Quando una routine deve pubblicare un post o inviare un messaggio, svolge tutti i passaggi fino a quello e mostra la bozza, per esempio **Pubblicheresti su X:**. Dopo un’esecuzione effettiva, la bozza viene inserita in un’attività da approvare. Un’esecuzione di prova mostra solo il risultato.

Il nome indica di cosa si occupa e dove viene usato; selezionando **Dalla tua routine** sotto il nome, si apre la routine. Il pulsante indica il passaggio da svolgere, per esempio **Prepara il post**: prepara il contenuto senza pubblicarlo. Puoi pubblicarlo dal risultato. Se The Machine non può pubblicare al posto tuo, il pulsante apre la pagina da cui puoi farlo.

L’attività viene creata nell’area dell’account da cui verrà inviato il contenuto, per esempio Lavoro per l’account X della tua azienda, così non ti verrà mai chiesto di spostarla.

Un’esecuzione può seguire le [skill](skills.md) attive, selezionate in base all’attività della routine: vengono lette per intero solo quelle pertinenti. Nel risultato sono indicate sotto **Usate:**. Una skill non fa mai inviare o modificare nulla a una routine.

Le tue routine si trovano sotto **Le tue routine**, dopo gli eventuali suggerimenti. I risultati lunghi vengono ridotti a un’anteprima breve. **Mostra altro** o un tocco sull’anteprima apre il risultato completo.

Ogni esecuzione tiene conto dell’ultimo risultato e può indicare cosa è cambiato da allora.

Dopo un’esecuzione riuscita, la tua Machine potrebbe scrivere una procedura per le letture che si ripetono ogni volta, per esempio quali email o modifiche di GitHub controllare. Le esecuzioni successive seguono prima quella procedura, usando codice semplice, mentre l’IA seleziona solo ciò che conta e lo riassume, con meno token. La procedura si limita a leggere. Se smette di funzionare, l’esecuzione prosegue autonomamente e la corregge. La trovi sotto **Avanzate: passaggi di script** nel menu ⋯.

## Giorni saltati

Se la tua Machine è spenta o occupata, le esecuzioni saltate non si accumulano: ne viene eseguita una sola, quella più recente. Ogni data viene eseguita una volta sola, anche dopo un riavvio.

Una routine si avvia entro circa un minuto dall’orario programmato. Se due routine hanno lo stesso orario, vengono eseguite una dopo l’altra. Come tutte le attività in background, aspettano quando il tuo piano IA ha poco utilizzo disponibile.

Su un piccolo computer con OpenClaw, una routine può aspettare fino a mezz’ora che finisca il controllo dei messaggi.

**Esegui ora** avvia subito la routine, prima delle esecuzioni programmate. Quando il risultato è pronto, compare sulla scheda. Se un’esecuzione si blocca o non può avviarsi quel giorno, viene indicata come non riuscita e la routine ci riprova alla prossima esecuzione.

Se un’esecuzione viene interrotta, per esempio da un riavvio, dalla perdita della connessione o da un servizio di IA troppo occupato, la tua Machine ci riprova nello stesso giorno: dopo 1, 10, 30 e 120 minuti e, se c’è spazio, appena lo consente il limite del tuo piano IA. La scheda indica quando. È sempre l’unica esecuzione di quel giorno, quindi non riceverai due risultati. Non vuoi aspettare? Premi **Esegui ora**.

Se continua a non funzionare o il giorno è finito, la scheda spiega il motivo. **Esegui ora** avvia di nuovo la routine. Per una routine che si avvia quando succede qualcosa, seleziona **Esegui di nuovo**.

## Modificala o interrompila

Trovi queste opzioni nel menu ⋯ della routine. **Modifica** cambia il nome e le istruzioni; la frequenza e i risultati precedenti restano invariati. **Cambia quando** permette di impostare una nuova frequenza con parole tue, per esempio «ogni giorno feriale alle 8». Entrambe le opzioni includono **Salva** e **Annulla**. Su un computer puoi annullare anche premendo Esc o facendo clic all’esterno.

In **Modifica**, **Provalo** esegue una volta le nuove istruzioni e mostra il risultato lì. La routine resta invariata finché non selezioni **Salva**.

**Metti in pausa** interrompe le esecuzioni finché non selezioni **Riprendi** sulla scheda. Le routine in pausa si trovano sotto **In pausa**, dopo le tue routine. Le esecuzioni saltate durante la pausa non vengono recuperate. **Ferma** interrompe definitivamente una routine.

Puoi avere fino a 20 routine, incluse quelle in pausa. Interrompine una per aggiungerne un’altra.

Quando selezioni **Chiedi modifiche** nell’attività di una routine o scrivi nella sua chat, se la nota riguarda tutte le esecuzioni, per esempio «non usare mai emoji», l’attività ti propone **Cambia anche la routine**. L’opzione è disponibile nell’attività e nella chat, sotto la risposta. Vengono mostrate le modifiche alle istruzioni della routine, che cambia solo quando tocchi **Cambiala**. **Lasciala così** non applica le modifiche. Se la correzione riguarda solo quella bozza, l’opzione non viene proposta.

## Avanzate: passaggi di script

Non serve scrivere script: descrivi a parole cosa deve fare una routine e la tua Machine penserà al resto.

Se hai più esperienza, puoi anche far eseguire i tuoi comandi sulla tua Machine: dal menu ⋯, seleziona **Avanzate: passaggi di script**. **Modifica** mostra i comandi solo quando la routine ne contiene. **Recupera dati** esegue prima un comando nella relativa cartella (la cartella home, se non ne indichi una) per il tempo specificato, fino al massimo consentito. Ciò che il comando stampa viene passato all’esecuzione. Se non ci sono altre istruzioni, il risultato è quello che stampa il comando.

Dopo due esecuzioni fallite nello stesso modo, la tua Machine controlla se una skill è disattivata, se manca un comando o una cartella, se non è accessibile o se manca una pagina di ricerca. In tal caso te lo segnala una volta e aspetta. Apri la routine per risolvere il problema. Le esecuzioni automatiche riprendono quando la configurazione torna a funzionare. Se avevi messo in pausa la routine, resta in pausa.

Interruzioni temporanee, limiti di utilizzo, timeout del browser e **Niente di nuovo** non mettono in pausa una routine. **Provalo** non conta tra le due esecuzioni non riuscite.

**Verifica** riceve il risultato come input dopo l’esecuzione. Se termina con un errore, il risultato mostra **Non ha funzionato** e il messaggio della verifica. Se un comando Recupera dati non riesce, il risultato viene mostrato allo stesso modo.

Un comando è una singola riga eseguita senza shell: niente pipe o variabili. I passaggi di script sono tuoi e sono configurati solo nella tua dashboard. Anche un’esecuzione di prova o **Provalo** esegue Recupera dati e lo indica, ma non invia né salva nulla. Una routine non invia mai nulla, quindi i passaggi di script devono limitarsi a leggere.

## Dai tuoi job di OpenClaw

Se in precedenza hai creato job programmati in OpenClaw, la tua Machine li legge senza modificarli e propone quelli adatti come routine sotto **Suggerito**. Ognuno è stato eseguito una volta, quindi puoi vedere un risultato reale.

Mantiene le correzioni che hai apportato al job ed esclude ciò che ha inviato o pubblicato. Se un job ha eseguito uno script o ha letto i risultati raccolti da uno script, li include come Recupera dati. **Aggiungi** lo trasforma in una routine. Con **No, grazie** non ti verrà più chiesto di quel job. Se un job ti ricordava di fare qualcosa, viene proposto come attività ricorrente nella sezione Attività.

Prima di aggiungere un suggerimento, puoi usare **Modifica** e **Cambia quando** nel menu ⋯ per cambiarlo come qualsiasi routine. **Esegui di nuovo** lo esegue subito con le istruzioni attuali per vedere risultati più recenti, per esempio dopo un fine settimana tranquillo. Si limita a leggere, si esegue una volta per tocco e il nuovo risultato sostituisce il precedente.

Se la chat di un’attività aveva creato uno di questi job per te, viene proposto anche sotto **Suggerito**, con un link all’attività. Quando selezioni **Aggiungi**, il vecchio job viene disattivato con lo stesso tocco, così non viene eseguito due volte.

Puoi avere al massimo tre altri suggerimenti in attesa. Dopo una settimana di esecuzioni riuscite, la routine chiede **Disattivare il vecchio job di OpenClaw?**. Il job viene disattivato solo se tocchi **Disattiva**. Puoi riattivarlo in OpenClaw. **Tienilo** lascia attivi entrambi.

## In base alle tue attività

La tua Machine individua anche le attività che svolgi regolarmente e le propone come routine sotto **Suggerito**, anche senza OpenClaw. Cerca:

- la stessa richiesta almeno tre volte di seguito, per esempio «riepiloga le richieste di assistenza aperte» ogni lunedì;
- un’email che invii regolarmente, come un resoconto settimanale al tuo team;
- newsletter e email di aggiornamento che arrivano ogni settimana;
- un canale Slack molto attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una alla volta alla stessa persona, come le email della scuola e delle attività extrascolastiche al partner: un riepilogo settimanale gli evita di riceverle tutte inoltrate;
- la stessa richiesta a cui rispondi regolarmente, come un’autorizzazione mensile per la stessa persona.

Ogni suggerimento indica cosa ha rilevato, per esempio «Richiesto 4 volte di seguito» o «Inoltrate 6 email a Sam in 3 settimane», ed è stato eseguito una volta così puoi vedere un risultato reale. Pensa a un riepilogo del team, a un briefing prima di una riunione settimanale, a un riepilogo dell’assistenza o dello sviluppo, a un aggiornamento sui tuoi numeri o a un riepilogo delle newsletter che ricevi.

Propone solo attività specifiche per te e chiaramente utili: per esempio, un riepilogo delle notizie include solo le newsletter che ricevi, mai contenuti generici. Se non trova niente di adatto, non propone nulla.

La routine controlla al massimo una volta al giorno e propone al massimo un nuovo suggerimento a settimana, senza inviare notifiche. Se selezioni **No, grazie**, quel suggerimento non verrà riproposto. Le email inoltrate e le risposte restano nell’account da cui sono state inviate, così Lavoro e Personale non si mescolano. Tutto resta sulla tua Machine. Se completi regolarmente un’attività, viene invece proposta come attività ricorrente.

## Routine e attività ricorrenti

Dipende da chi svolge il lavoro ogni volta. Se lo fai tu, un’[attività ricorrente](recurring.md) ricompare quando serve. Se lo fa la tua Machine, si tratta di una routine, anche se devi ancora approvare ciò che prepara. Se lo chiedi in una chat, viene scelta l’opzione giusta. Usa un’attività ricorrente per «paga l’affitto il primo del mese» e una routine per «ogni venerdì, dimmi quali trattative non danno notizie».
