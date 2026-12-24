---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola, con una cadenza, come un riepilogo del lunedì sulle trattative aperte. Legge soltanto.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 3c49c6f11a61f16a
---
## Creare una routine

Apri **Routine** nella barra laterale e scrivi in una riga cosa deve fare e quando: «ogni lunedì alle 9, fai il punto sulle trattative aperte» oppure «ogni mattina dei giorni feriali, elenca le email a cui devo ancora rispondere». Poi tocca **Aggiungi**.

Se non indichi un orario, la routine viene eseguita alle 8:00. L’orario è quello della tua Machine. La prima esecuzione le assegna un nome breve.

Con **Aggiungi** viene prima eseguita una prova, così puoi vedere il risultato prima di tenerla. Non viene inviato né salvato nulla. Poi **Aggiungi** la fa eseguire con la cadenza scelta, **Cambia** prova altre parole o un nuovo nome e **Annulla** la elimina.

## Chiederne una in una chat

Nella chat di un’attività, nella chat con The Machine o in [Chat](talk-live.md), chiedi semplicemente: «possiamo ripeterlo ogni settimana?», «tienilo d’occhio», «fallo ogni primo lunedì fino al 15 giugno». La routine viene attivata subito, senza una prova, e nella chat ne vedi il nome, la cadenza e la prossima esecuzione, con **Apri** e **Cambia**.

Una routine che chiedi per un’attività si basa su di essa: a ogni esecuzione legge il risultato dell’attività e a chi hai già scritto, così nessuno riceve due volte lo stesso messaggio. L’attività mostra «Si ripete ogni mercoledì», anche quando è completata. Toccala per aprire la routine.

Quando un’esecuzione prepara dei messaggi, fino a tre vengono raccolti in un’unica attività, pronti da leggere e **Invia**. Non viene inviato nulla da solo. Se il risultato non contiene messaggi, ricevi una notifica. Se non ci sono novità, la routine non dà segno di sé.

Puoi chiedere informazioni allo stesso modo: «cosa fai per me ogni settimana?», «spostala alle 9», «mettila in pausa», «eseguila ora», «smetti di ripeterla». Quando una risposta dice che qualcosa è programmato, è proprio così: prima di mostrartela, The Machine verifica la risposta con le tue routine.

## Quando succede qualcosa

Una routine può essere eseguita anche quando arriva un messaggio. Inizia con «ogni volta che», poi indica cosa succede, una virgola e cosa fare: «ogni volta che un cliente segnala un bug, controlla su GitHub se esistono segnalazioni e prepara una risposta». Aggiungi una condizione con «solo se»: «ogni volta che arriva una fattura, solo se supera 1.000, aggiungila al mio foglio».

La prova si chiama **Verifica con la cronologia**: elenca i messaggi degli ultimi 14 giorni che avrebbero attivato la routine, senza eseguire nulla. In una casella di posta molto attiva controlla gli ultimi centinaia di messaggi e indica fino a che data è arrivata. Se i tuoi messaggi iniziano più tardi, per esempio perché hai appena collegato una casella, indica da quando. **Verifica con la cronologia** sulla scheda della routine ripete il controllo. Sulla scheda trovi **Quando** e cosa succede, al posto della cadenza.

**Provala sull’ultima** la esegue davvero sul messaggio più recente trovato e mostra il risultato, cosa ha letto e cosa ha tralasciato. Non invia né salva nulla. **Provalo sul prossimo** la esegue su un altro messaggio.

Per eseguire una skill in questo modo, seleziona **Esegui quando…** sulla skill in Apprendimento > Skill. Sulla scheda trovi il nome della skill.

La routine controlla email e chat, a meno che tu non specifichi un servizio («su Slack», «via email») o una riunione («un invito a una riunione»). Indica un indirizzo o un dominio («chiunque abbia un indirizzo acme.com») per controllare solo quei messaggi. Indica un’azienda, Fleet di lavoro o Personale per limitare il controllo a quell’ambito.

Controlla solo i messaggi che arrivano dopo che l’hai aggiunta o ripresa. Non viene mai eseguita sulla cronologia importata, sui messaggi iniziali di un account appena collegato, sui tuoi messaggi o su contenuti creati da The Machine, come una bozza di una routine.

Ogni esecuzione resta nell’ambito dei messaggi che l’hanno attivata: legge solo i messaggi di quell’ambito e usa solo ciò che The Machine ha imparato lì. Le bozze vengono raccolte in un’attività, come per qualsiasi altra routine.

Prima vengono applicati i controlli semplici: il tipo di messaggio, chi l’ha inviato e il suo ambito. Solo quando le tue istruzioni richiedono una valutazione, come «segnala un bug», un modello di IA leggero legge i nuovi messaggi, in gruppi e con un limite giornaliero, così il costo resta basso.

I messaggi di una conversazione attivano una sola esecuzione. Una conversazione che ne ha già attivata una non ne attiva un’altra per 12 ore. Un messaggio diretto su Slack conta come una conversazione; un canale viene considerato in base alle discussioni. Una nuova risposta del cliente in una conversazione su Intercom conta come un nuovo messaggio, che il modello leggero legge. Se un’esecuzione è ancora in attesa, include i nuovi messaggi.

Sulla scheda trovi il numero massimo di esecuzioni giornaliere: fino a 50, a meno che tu non scelga un altro limite. **Cambia quando** permette di impostare Esecuzioni al giorno: 20, 50, 100 o Nessun limite. Quando hai esaurito le esecuzioni giornaliere, la scheda mostra In pausa per oggi e indica quanti messaggi sono stati tralasciati. Aumenta il limite per riprendere subito.

Con Nessun limite, restano comunque validi il limite giornaliero di messaggi controllati dal modello leggero e il tuo budget di utilizzo. Vale anche il budget giornaliero di utilizzo di ogni routine: quando si esaurisce, la routine viene messa in pausa fino al giorno dopo.

**Cambia quando** alterna una cadenza e le istruzioni «ogni volta che…». **Metti in pausa** interrompe il controllo dei messaggi. Dopo **Riprendi**, la routine ricomincia dai messaggi che arrivano da quel momento.

## Modelli

In fondo a Routine, nella sezione **Modelli**, **Aggiungi** attiva una routine già pronta. Viene eseguita subito una volta, poi ogni mattina alle 7:30 (Pulizia spam ogni ora, Occasioni di seconda mano ogni 3 ore, Unire i puntini, Cos’è cambiato? e Scoperte una volta a settimana, Abbonamenti e prove una volta al mese). La scheda mostra le sue istruzioni, come per qualsiasi routine, e **Modifica** permette di cambiarle o di rinominarla.

Quando arriva molta posta di newsletter e Pulizia newsletter è disattivata (almeno 25 in una settimana, da almeno 5 mittenti), sopra le attività compare una riga che indica quante ne sono arrivate e cosa farebbe la routine, con **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo quando in una settimana hai spostato manualmente almeno 5 email nella cartella spam. **Attiva** la aggiunge come fa **Aggiungi** qui. Se tocchi **No, grazie**, non verrà più proposta. Non verrà più proposto neanche un modello che avevi già usato.

**Pulizia newsletter** crea un’attività per ogni ambito, lavoro e personale, con le newsletter dell’ultimo giorno. Per ognuna puoi scegliere **Tieni** o **Disiscriviti**. Per disiscriverti, la routine usa il link di disiscrizione con un clic oppure invia un’email di disiscrizione dal tuo indirizzo, se l’invio è attivo. Altrimenti, The Machine si disiscrive dalla pagina della lista nel proprio browser. Se per farlo serve accedere, completare un captcha o scegliere un’opzione, dovrai pensarci tu: la riga spiega il motivo e mostra **Apri la pagina di disiscrizione**.

Vuoi solo evitare che una lista generi attività, continuando a ricevere le sue email? Nella chat di una delle email della lista, scrivi «Da questa lista non serve creare attività».

Le ricevute, gli ordini e le notifiche di pagamento vengono esclusi. Le email arrivate tramite un indirizzo di gruppo, come un Google Group, sono elencate con il nome di chi le ha scritte. La routine non ti disiscrive mai dal gruppo. Se il mittente non offre una propria opzione di disiscrizione, la riga mostra **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni ambito, con le email che sembrano spam e provengono da mittenti sconosciuti. Per ciascuna puoi scegliere **Spam** o **Non è spam**. Outlook sposta le email nella cartella Posta indesiderata e Gmail le contrassegna come spam. Il controllo avviene ogni ora, quindi di solito lo spam viene individuato prima che tu lo veda. Le nuove email di spam vengono aggiunte alla stessa attività finché è aperta.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, la routine non può spostare le email nella cartella spam. In quel caso, **Spam** mostra un link per contrassegnare l’email in Gmail e The Machine ricorda il mittente come spam. Se non hai collegato un account di posta, al posto di **Aggiungi** il modello mostra **Collega la posta**.

Un mittente è sconosciuto se non gli hai mai scritto. «Re:» indica una conversazione solo se hai scritto in quella discussione. Le email arrivate tramite un indirizzo di gruppo, come un Google Group, vengono associate a chi le ha scritte, mai al gruppo.

Non ti verrà chiesto di nuovo cosa fare per un mittente per cui hai scelto **Non è spam** in quella casella di posta. Se un mittente che hai contrassegnato come spam, nell’attività o nella casella di posta, riesce a inviarti di nuovo un’email, questa apparirà nell’attività successiva con l’etichetta **Già segnato come spam** e **Spam** già selezionato. Ti basta confermare con un tocco.

**Spam** sposta solo quell’email, mai il resto della conversazione. Le email ricevute tramite un gruppo o una mailing list vengono valutate ogni volta da capo. Le email che hai spostato tu nello spam aiutano anche la routine a riconoscere email simili.

Non cambia nulla finché non confermi nell’attività o non dici di sì in [Chat](talk-live.md). Tocca un mittente per leggere prima l’email: resterà non letta e non cambierà nulla. Puoi leggere una newsletter mentre si caricano le immagini. Da Pulizia spam le immagini dal web non vengono caricate, così il mittente non può sapere che l’hai aperta.

Non ti verrà più chiesto cosa fare per i mittenti per cui hai già deciso. Se in un giorno non arrivano newsletter o spam, non viene creata un’attività. Queste attività non inviano mai notifiche.

Dopo aver deciso cosa fare per tutti i mittenti, l’attività indica che è terminata e mostra **Segna come completata**.

**Riepilogo giornaliero** raccoglie in un’unica attività, una volta al giorno, gli articoli delle newsletter che vale la pena leggere. Per ciascuno spiega in una riga perché potrebbe interessarti. Toccala per leggere l’email oppure usa **Apri nella tua posta**. La routine considera solo le newsletter, mai le email personali, le ricevute o i mittenti da cui ti sei disiscritto. Esclude anche ciò che hai già letto. Se non trova nulla di interessante, non crea un’attività.

Impara cosa ti interessa in base a ciò che apri, aggiungi ai preferiti o archivi senza leggere, e alle scelte **Altri così** e **Meno così** su ogni proposta. Gli argomenti che cerca sono indicati sulla scheda della routine, in **Più su** e **Meno su**. Puoi rimuoverne uno con × o aggiungerne uno. Gli argomenti tratteggiati sono stati individuati dalla routine. Un nuovo riepilogo sostituisce quello ancora aperto e non invia mai notifiche.

Per ogni nuova newsletter legge solo il mittente, l’oggetto e l’inizio del messaggio, poi pone alla tua IA una breve domanda al giorno, con un limite giornaliero, così il costo resta basso. **Cambia quando** permette di impostare l’orario. Quando modifichi le istruzioni, la routine viene eseguita come qualsiasi altra, seguendo le tue istruzioni.

**Compleanni** crea un’attività per ogni persona a te vicina che compie gli anni oggi: persone a cui scrivi tu, come amici, familiari e contatti abituali. Per ognuna prepara un breve messaggio di auguri nel canale che usi di solito, per esempio la chat WhatsApp o la conversazione email, nella lingua della persona. Il messaggio viene inviato solo quando lo invii tu. Se quel giorno non ci sono compleanni, non viene creata un’attività.

I compleanni provengono dai tuoi calendari (gli eventi di compleanno di Google e il calendario Compleanni, che viene letto ogni mattina anche se non è sincronizzato, e il calendario Compleanni di Outlook), dai contatti Google su una Machine ospitata autonomamente e da un campo data chiamato Birthday nella scheda di una persona in Graph. Se non trova compleanni, il risultato mostra **Nessuna informazione sui compleanni** e spiega come aggiungerne.

**Importa i compleanni da Facebook**: dopo aver attivato Compleanni, un’attività ti propone di leggere la pagina dei compleanni di Facebook. Tocca **Importa** e The Machine la apre nel proprio browser, scorre la pagina finché non sono caricati tutti i mesi e legge il nome e il compleanno di ogni amico. Ti mostra quanti ne ha trovati e chi corrisponde a una persona in Graph, confrontando nome e cognome. I nomi corrispondenti a più persone vengono ignorati e segnalati.

I compleanni vengono salvati solo quando tocchi **Salva**, nella pagina di ogni persona. Vengono salvati il compleanno e, se la persona non ha ancora una foto, la sua immagine del profilo Facebook. Il compleanno o la foto che aggiungi lì non vengono sovrascritti. Non viene scritto nulla su Facebook.

La routine non legge di nuovo la pagina da sola: per farlo, tocca **Importa di nuovo** nell’attività. Nel browser devi aver effettuato l’accesso a Facebook. Se non l’hai fatto, tocca **Accedi a Facebook** nell’attività e accedi da lì. Una volta effettuato l’accesso, la pagina viene letta automaticamente. The Machine non accede mai al posto tuo.

Gli amici che non corrispondono a nessuno in Graph vengono conteggiati e ne vengono mostrati alcuni nomi. **Aggiungi … come contatti personali** li aggiunge tutti in una volta, anche dopo aver toccato Salva: per ognuno vengono aggiunti il nome e il compleanno, senza condividerli con una Fleet di lavoro. I nomi già presenti in Graph, o appartenuti a una persona che hai eliminato definitivamente, vengono ignorati. I promemoria dei compleanni vengono comunque creati solo per le persone a cui scrivi.

Con **Annulla** nell’attività vengono rimosse esattamente quelle persone, anche dopo aver toccato **Importa di nuovo**.

**Abbonamenti e prove** legge le ricevute, le fatture e le notifiche di rinnovo una volta al mese e raccoglie gli abbonamenti in un’unica attività: indica il costo di ciascuno, la data del prossimo addebito e se una prova gratuita sta per terminare o il prezzo è aumentato. Elenca solo gli abbonamenti di cui è sicura. Se non ne trova, non crea un’attività.

Per ciascuno scegli **Tieni** o **Disdici**. Non ti verrà chiesto di nuovo se hai scelto di tenerlo, a meno che il prezzo non cambi. **Disdici** mostra la pagina per annullare l’abbonamento oppure prepara una bozza in cui chiedi di annullarlo. La bozza viene inviata solo quando la invii tu. Tra un’esecuzione e l’altra, la routine controlla ogni giorno e crea un’attività quando una prova gratuita o un rinnovo verrà addebitato entro 7 giorni.

Se vuoi completare l’operazione sul sito, per esempio passare a un piano gratuito, chiedilo nella chat dell’attività. La richiesta vale come autorizzazione: The Machine esegue l’operazione nel proprio browser. Per qualsiasi cosa in più rispetto a ciò che hai chiesto, aspetta la tua conferma (vedi [Fallo](do-it.md)).

**Restare in contatto** ti ricorda di tanto in tanto di scrivere a una persona a te vicina, ma solo quando c’è un motivo concreto. Sulla scheda scegli chi includere da un breve elenco di persone con cui comunichi direttamente, in entrambe le direzioni, da mesi. Oppure tocca **Qualcun altro** per cercare in Graph una persona qualsiasi, per nome o indirizzo. Premi Invio per aggiungere il primo risultato, Esc per chiudere. I contatti di lavoro e i colleghi non compaiono. Puoi rimuovere una persona con ×.

Ricevi un promemoria solo quando è passato molto più tempo del solito dall’ultima conversazione e c’è qualcosa di specifico da dire: una notizia che la persona ha condiviso, anche nel riepilogo della sua pagina, una promessa ancora in sospeso o un messaggio a cui non hai mai risposto.

Le notizie con una data futura, come un trasloco il mese prossimo, vengono ricontrollate poco dopo quella data, insieme ai messaggi più recenti. Viene creata un’unica attività che spiega il motivo e contiene una breve bozza nella lingua della persona, nel canale in cui comunichi di solito. Il messaggio viene inviato solo quando lo invii tu. Se non c’è nulla da dire, non viene creata un’attività.

Vengono inviati al massimo due promemoria a settimana e uno al mese per persona. Non ne riceverà uno chiunque abbia contatti recenti con te. **Non serve** su un promemoria allunga l’attesa per quella persona, e ogni volta la allunga ancora di più.

La routine non invia mai notifiche e resta nell’ambito Personale: non viene mai condivisa con una Fleet di lavoro, non si basa mai sul lavoro (ciò che è arrivato ai tuoi account di lavoro, o una promessa o un fatto di lavoro) e, quando possibile, prepara la bozza in una conversazione fuori dal lavoro.

**Occasioni di seconda mano** controlla una ricerca su un sito di annunci dell’usato, come Marktplaats, Vinted, eBay o Facebook Marketplace. Cerca sul sito con i filtri che vuoi, copia l’indirizzo dei risultati e incollalo dopo aver toccato **Aggiungi**. Se vuoi, aggiungi filtri con parole tue, per esempio «meno di 300, entro 30 km, senza “per pezzi di ricambio”». Ogni ricerca ha una routine separata, quindi aggiungila di nuovo per la ricerca successiva.

Ogni 3 ore, The Machine apre la ricerca nel proprio browser e cerca annunci che non ha ancora visto. Prezzo, distanza e parole da escludere vengono controllati prima, con codice semplice.

Ogni nuovo annuncio che supera i filtri viene aperto. La tua IA ne valuta lo stato in base alla foto e alla descrizione, e il venditore in base alle recensioni, alla valutazione e all’anzianità dell’account. Gli annunci interessanti vengono raccolti in un’unica attività, ognuno con foto, titolo, prezzo e un breve giudizio. Tocca un annuncio per aprirlo nel browser di The Machine.

Finché l’attività è aperta, le nuove occasioni vengono aggiunte in cima, il conteggio aumenta e ricevi un’altra notifica, perché le buone occasioni durano poco. Segna l’attività come completata e la prossima occasione ne crea una nuova. Se un’esecuzione non trova nulla di interessante, non cambia nulla.

La routine è prudente e costa poco: legge la ricerca una volta per esecuzione, apre al massimo 6 annunci per esecuzione, con una pausa tra uno e l’altro, e controlla al massimo 40 annunci al giorno tra tutte le tue ricerche. Ogni controllo consiste in una breve domanda alla tua IA con una foto. La prima esecuzione controlla gli annunci più recenti e segna gli altri come già visti, così quelle successive mostrano solo le novità.

Se il sito ti chiede di accedere, mostra un controllo ant robot o blocca la lettura, un’attività te lo segnala e mostra **Apri** per vedere la pagina nel browser di The Machine. Accedi o supera il controllo tu stesso; l’esecuzione successiva riproverà a leggere la pagina. The Machine non accede mai al posto tuo, non risolve i controlli e non contatta i venditori, non fa offerte e non compra nulla.

**Modifica ricerca** sulla scheda della routine permette di inserire un nuovo indirizzo o nuovi filtri. **Cambia quando** permette di impostare un’altra cadenza, per esempio «ogni 6 ore».

**Riordini** legge le conferme d’ordine dei negozi online nella posta e individua gli acquisti che ripeti, come caffè, cibo per animali o vitamine. Quando è probabile che sia ora di ricomprare un prodotto, crea un’attività con il prodotto, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto.

**Completa l’acquisto in negozio** apre [il checkout del negozio](shop.md) con lo stesso prodotto e la stessa quantità, se The Machine riesce a verificare che corrispondano. Altrimenti, apre la pagina del prodotto. Controlla i dettagli e paga sul sito del negozio. The Machine non compra mai nulla al posto tuo.

La routine ha bisogno di almeno tre ordini dello stesso prodotto a intervalli regolari: un acquisto singolo o un intervallo insolito non genera un’attività. Per ora controlla i negozi che usano Shopify. La tua IA legge solo le nuove email d’ordine di questi negozi, con una breve domanda per ogni esecuzione. Queste attività non inviano mai notifiche e un nuovo ordine dello stesso prodotto chiude quella aperta.

**Unire i puntini** mette a confronto le conversazioni recenti una volta a settimana per individuare attività che emergono solo quando si collegano discussioni separate. Per esempio, tre clienti segnalano lo stesso bug e in un’altra discussione c’è la soluzione, oppure una data in famiglia coincide con una prenotazione.

Crea al massimo quattro attività a settimana. Ognuna cita i messaggi collegati e include una bozza o un piano pronto. Lavoro e Personale non vengono mai mescolati. Se un collegamento è debole, una data è già passata o un’attività copre già l’argomento, non viene creata un’attività. Le conversazioni già collegate non vengono collegate di nuovo. Se non trova nulla di chiaro, mostra **Niente di nuovo**.

Ogni conversazione viene letta una volta, poi solo quando arriva un nuovo messaggio, quindi in una settimana la tua IA riceve alcune brevi domande. **Esegui ora** avvia subito la routine. **Provalo** in **Modifica** mostra cosa verrebbe creato, senza creare attività.

**Cos’è cambiato?** confronta ogni settimana i nuovi messaggi con quelli più vecchi, nelle email e nelle chat (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e altri servizi), anche tra servizi diversi: un messaggio WhatsApp può cambiare il senso di un’email di qualche mese prima. Lavoro e Personale non vengono mai confrontati. La routine non è ancora disponibile per tutti: compare in Modelli solo sulle Machine su cui è stata attivata.

Una funzione appena lanciata potrebbe superare l’obiezione di un acquirente, una raccomandazione potrebbe rispondere a una nuova esigenza oppure una decisione che hai spiegato potrebbe basarsi su un presupposto che non è più valido.

L’attività spiega chiaramente cosa è cambiato e rispetto a cosa, per esempio «Ora Acme dice che l’esportazione è disponibile; nell’email di marzo diceva che mancava» oppure «il tuo messaggio WhatsApp di marzo». Include entrambi i messaggi e una bozza o un confronto.

Non viene inviato nulla automaticamente. I messaggi di aggiornamento, gli anniversari, le newsletter e le notizie senza cambiamenti non creano attività. **Non serve** esclude la conversazione precedente, anche se arriva un altro aggiornamento. La routine controlla un campione e crea al massimo quattro attività a settimana, quindi può non trovare qualcosa. **Ferma** interrompe i controlli.

**Scoperte** cerca sul web una volta a settimana ciò che potrebbe cambiare il tuo modo di lavorare: un finanziamento o una scadenza pertinente, una regola che influisce su un progetto o uno strumento migliore per un problema che compare nelle tue attività. La ricerca si basa sui tuoi progetti, sulle attività rimaste aperte per giorni, su ciò che ha imparato su di te e sugli argomenti dei tuoi riepiloghi. Non è raro che non trovi nulla: in quel caso non crea un’attività.

Gli ambiti Lavoro e Personale vengono controllati separatamente. Ogni scoperta diventa un’attività senza notifica nell’ambito corrispondente, con una breve spiegazione e link alle fonti. Non cerca mai due volte la stessa cosa nella stessa settimana né ti mostra due volte la stessa pagina. **Non serve** con un motivo la aiuta a orientarsi, mentre due attività sullo stesso argomento interrompono la ricerca su quell’argomento. **Fallo** su una scoperta avvia solo una lettura e prepara una bozza: per iscriversi o inviare qualcosa aspetta la tua autorizzazione.

Le ricerche inviano solo parole in inglese semplice, parole tratte dagli argomenti dei tuoi riepiloghi e riferimenti a quest’anno o al prossimo, per esempio «finanziamento per l’innovazione per piccole aziende software». Tutte le altre parole vengono escluse: nomi di persone, aziende, progetti e luoghi, domini email, numeri e indirizzi. Le modifiche alle istruzioni orientano la ricerca, ma la routine continua a essere eseguita con il proprio codice e non cambiano mai i dati che può inviare una ricerca.

Le ricerche usano il servizio di ricerca sul web già configurato sulla tua Machine. Ogni esecuzione ha un limite per le ricerche e per l’uso dell’IA, e si interrompe quando lo raggiunge.

Finché una routine modello mantiene le istruzioni del modello, viene eseguita con il proprio codice, senza usare il tuo piano IA. Per esempio, Pulizia spam elenca prima con il codice le nuove email di mittenti sconosciuti e pone alla tua IA una breve domanda solo se ne trova. Restare in contatto chiede informazioni solo su una o due persone selezionate. Se cambi le istruzioni, la routine viene eseguita come qualsiasi altra, seguendo le tue istruzioni.

Pulizia newsletter e Pulizia spam continuano a creare la stessa attività, con una scelta per ogni email. Se modifichi Compleanni, il risultato include al massimo una bozza, non un’attività per ogni persona. **Torna al modello** in **Modifica** ripristina le istruzioni originali.

## Cosa fa una routine

All’orario stabilito, la tua Machine legge ciò che serve, per esempio i tuoi messaggi, le riunioni e Graph, e mostra il risultato nella pagina Routine. Ogni risultato è contrassegnato come **Pronta**, **Niente di nuovo** (con una spiegazione) o **Non ha funzionato** (con una spiegazione). Un’esecuzione che termina senza un risultato conta come un errore, mai come completata.

Le routine leggono soltanto: i tuoi messaggi, le pagine web, GitHub e siti come X nel browser. Non inviano messaggi, non rispondono, non pubblicano e non cambiano nulla. Aprono pagine trovate nei contenuti che leggono o in una ricerca, indirizzi di pagine semplici e siti noti. Non aprono mai un indirizzo creato per trasportare ciò che hanno letto. Solo un modello può modificare la posta, e solo dopo che hai confermato nell’attività corrispondente.

Quando il compito di una routine prevede un post o un messaggio, la routine esegue tutti i passaggi precedenti e mostra la bozza, per esempio **Pubblicherà su X:**. Dopo un’esecuzione vera, la bozza diventa un’attività da approvare. Una prova la mostra soltanto.

Il nome indica l’argomento e dove verrà pubblicato. **Dalla tua routine**, sotto il nome, apre la routine. Il pulsante indica il passaggio, per esempio **Prepara il post**: prepara il post, ma non lo pubblica. Puoi pubblicarlo dal risultato. Se The Machine non può pubblicarlo al posto tuo, il pulsante apre la pagina in cui puoi farlo.

L’attività viene assegnata all’ambito dell’account da cui verrà inviata, per esempio Lavoro per l’account X della tua azienda, quindi non ti chiederà mai di spostarla.

Un’esecuzione può seguire le tue [skill](skills.md) attive, selezionate in base al compito della routine: legge per intero solo quelle pertinenti. Il risultato le elenca sotto **Usate:**. Una skill non fa mai inviare o modificare nulla a una routine.

Le routine sono elencate in **Le tue routine**, sotto gli eventuali suggerimenti. I risultati lunghi vengono ridotti a un’anteprima breve. **Mostra altro** o un tocco sul risultato lo apre.

Ogni esecuzione ricorda l’ultimo risultato, così può indicare cosa è cambiato da allora.

Dopo un’esecuzione riuscita, la tua Machine può creare una procedura per le operazioni di lettura sempre uguali, per esempio quali email o modifiche di GitHub controllare. Le esecuzioni successive le leggono prima con codice semplice: l’IA si limita a selezionare ciò che conta e a scriverlo, usando meno token. La procedura legge soltanto. Se smette di funzionare, la routine torna a leggere da sola e la corregge. La procedura compare sotto **Avanzate: passaggi di script** nel menu ⋯.

## Giorni senza esecuzioni

Se la tua Machine è spenta o occupata, le esecuzioni saltate non si accumulano: viene eseguita una sola volta, la più recente. Ogni data viene eseguita una sola volta, anche dopo un riavvio.

Le routine vengono eseguite una alla volta e aspettano quando il credito del tuo piano IA è basso, come tutte le attività in background. **Esegui ora** avvia subito la routine, prima delle esecuzioni programmate. Quando il risultato è pronto, compare sulla scheda. Se una routine si blocca o non riesce a partire quel giorno, viene segnalata come non riuscita e l’esecuzione successiva riprova.

Se un’esecuzione si interrompe per un riavvio, una perdita di connessione o un servizio di IA troppo occupato, la tua Machine riprova lo stesso giorno: dopo 1, 10, 30 e 120 minuti, e poi quando il limite del tuo piano IA lascia spazio. La scheda indica quando. Si tratta comunque dell’unica esecuzione prevista per quella data, quindi non riceverai due risultati. Non vuoi aspettare? Premi **Esegui ora**.

Se continua a non funzionare o la giornata è finita, la scheda spiega il motivo. **Esegui ora** la esegue di nuovo una volta. Per una routine che si attiva quando succede qualcosa, tocca **Esegui di nuovo**.

## Modificare o interrompere una routine

Trovi queste opzioni nel menu ⋯ della routine. **Modifica** cambia il nome e le istruzioni, ma non cambia la cadenza né i risultati ottenuti finora. **Cambia quando** permette di indicare una nuova cadenza con parole tue, per esempio «ogni giorno feriale alle 8». Entrambe le opzioni includono **Salva** e **Annulla**. Sul computer puoi annullare anche premendo Esc o facendo clic fuori dalla finestra.

In **Modifica**, **Provalo** esegue una volta le nuove istruzioni e mostra il risultato. La routine resta invariata finché non tocchi **Salva**.

**Metti in pausa** interrompe le esecuzioni fino a quando non tocchi **Riprendi** sulla scheda. Le routine in pausa si trovano sotto **In pausa**, in fondo all’elenco delle routine. Le esecuzioni saltate durante la pausa non verranno recuperate. **Ferma** interrompe la routine definitivamente.

Puoi avere fino a 20 routine, comprese quelle in pausa. Ferma una routine per aggiungerne un’altra.

Quando scegli **Chiedi modifiche** nell’attività di una routine o scrivi nella sua chat, e la tua nota deve valere per ogni esecuzione, per esempio «non usare mai le emoji», l’attività ti propone **Cambia anche la routine**. L’opzione compare nell’attività e nella chat, sotto la risposta. Ti mostra le modifiche alle istruzioni della routine, che cambiano solo quando tocchi **Cambiala**. **Lasciala così** la lascia invariata. Se la correzione riguarda solo quella bozza, l’opzione non viene proposta.

## Avanzate: passaggi di script

Non serve scrivere uno script: descrivi con parole tue cosa deve fare la routine e la tua Machine penserà al resto.

Per chi vuole più controllo, una routine può anche eseguire comandi personalizzati sulla tua Machine. Nel menu ⋯ seleziona **Avanzate: passaggi di script**. **Modifica** mostra i passaggi solo quando la routine ne ha già. **Recupera dati** esegue prima un comando, nella sua cartella, oppure nella cartella home se non ne hai indicata una, per il numero di secondi massimo impostato. Il risultato del comando viene passato all’esecuzione. Se non scrivi istruzioni, il risultato del comando diventa il risultato della routine.

Dopo due esecuzioni non riuscite nello stesso modo, la tua Machine controlla se una skill è disattivata, manca un comando o una cartella, o non è possibile accedervi, oppure se manca una pagina di ricerca. In tal caso te lo segnala una volta e aspetta. Le esecuzioni automatiche riprendono quando la configurazione funziona di nuovo. Una routine che hai messo in pausa resta in pausa.

Le interruzioni temporanee, i limiti di utilizzo, i timeout del browser e **Niente di nuovo** non mettono in pausa una routine. **Provalo** non conta tra i due errori.

**Verifica** riceve il risultato dell’esecuzione come input. Se termina con un errore, il risultato mostra **Non ha funzionato** e il messaggio restituito dal controllo. Anche un errore del comando Recupera dati viene mostrato allo stesso modo.

Ogni comando deve essere scritto su una sola riga ed è eseguito senza shell: non puoi usare pipe o variabili. Gli script sono a tua discrezione e vengono configurati solo nella tua dashboard. Anche una prova e **Provalo** eseguono Recupera dati e lo indicano; non inviano né conservano nulla. Una routine non invia mai nulla, quindi un passaggio di script dovrebbe limitarsi a leggere.

## Dai tuoi job di OpenClaw

Se in passato hai creato job programmati in OpenClaw, la tua Machine li legge, senza modificarli, e propone come routine quelli pertinenti, sotto **Suggerito**. Ogni job è stato eseguito una volta, quindi puoi vedere un risultato reale.

Le correzioni che hai apportato al job vengono conservate, mentre ciò che ha inviato o pubblicato viene escluso. Se un job eseguiva uno script o leggeva dati raccolti da uno script, la routine lo aggiunge come Recupera dati. **Aggiungi** lo trasforma in una routine; **No, grazie** fa sì che quel job non venga più proposto. Un job che ti ricordava di fare qualcosa viene invece proposto come attività ricorrente nella sezione Attività.

Prima di aggiungere un suggerimento, puoi usare **Modifica** e **Cambia quando** nel menu ⋯ per modificarlo come qualsiasi altra routine. **Esegui di nuovo** lo esegue subito con le istruzioni attuali, così puoi vedere risultati più recenti, per esempio dopo un fine settimana tranquillo. La routine legge soltanto, viene eseguita una volta per tocco e il nuovo risultato sostituisce quello precedente.

Se in passato una chat di un’attività ha creato un job di questo tipo, anche quel job viene proposto sotto **Suggerito**, con un link all’attività. Toccando **Aggiungi**, il vecchio job viene disattivato nello stesso momento, così non viene eseguito due volte.

Puoi avere al massimo tre altri suggerimenti in attesa. Dopo una settimana di esecuzioni riuscite, la routine ti chiede **Disattivare il vecchio job di OpenClaw?**. Il job viene disattivato solo se tocchi **Disattiva**. Puoi riattivarlo in OpenClaw. **Tienilo** lascia attivi entrambi.

## In base a quello che fai

La tua Machine nota anche le attività che svolgi con regolarità e le propone come routine sotto **Suggerito**, anche se non usi OpenClaw. Cerca:

- la stessa richiesta almeno tre volte di seguito, per esempio «fai il punto sulle richieste di assistenza aperte» ogni lunedì;
- un’email che invii regolarmente, per esempio un rapporto settimanale al tuo team;
- newsletter e email di aggiornamento che arrivano ogni settimana;
- un canale Slack molto attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una alla volta sempre alla stessa persona, per esempio le email della scuola o delle attività extrascolastiche al partner: un riepilogo settimanale evita di doverle inoltrare;
- la stessa richiesta a cui rispondi regolarmente, per esempio un’approvazione mensile per la stessa persona.

Ogni suggerimento indica cosa ha notato, per esempio «Richiesto 4 volte di seguito» o «Inoltrate 6 email a Sam in 3 settimane». È stato eseguito una volta, così puoi vedere un risultato reale. Potrebbe proporti un riepilogo del team, una sintesi prima di una riunione settimanale, un riepilogo dell’assistenza o dello sviluppo, un aggiornamento sui tuoi dati o un riepilogo delle newsletter che ricevi.

Propone solo attività specifiche per te e chiaramente utili: per esempio, un riepilogo delle notizie basato solo sulle tue newsletter, mai un riepilogo generico. Se non trova nulla di adatto, non propone nulla.

La routine controlla al massimo una volta al giorno e mostra al massimo un nuovo suggerimento a settimana, senza inviare notifiche. **No, grazie** fa sì che quel suggerimento non venga più proposto. Gli inoltri e le risposte restano associati all’account da cui sono stati inviati, quindi Lavoro e Personale non si mescolano. Tutto resta sulla tua Machine. Se completi un’attività con regolarità, viene proposta come attività ricorrente.

## Routine e attività ricorrenti

Dipende da chi svolge il lavoro ogni volta. Se lo fai tu, un’[attività ricorrente](recurring.md) si ripresenta. Se lo fa la tua Machine, si tratta di una routine, anche quando devi ancora approvare ciò che ha preparato. Se lo chiedi in una chat, la Machine sceglie l’opzione giusta. Usa un’attività ricorrente per «pagare l’affitto il primo del mese» e una routine per «ogni venerdì, dimmi quali trattative sono ferme».
