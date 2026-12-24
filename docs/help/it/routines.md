---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola, con una certa frequenza, come un riepilogo del lunedì delle trattative aperte. Si limita a leggere.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 3aedb98c1f81442c
---
## Creare una routine

Apri **Routine** nella barra laterale e scrivi in una riga cosa deve fare e quando: «ogni lunedì alle 9, riepiloga le trattative aperte» oppure «ogni mattina nei giorni feriali, elenca le email a cui devo ancora rispondere». Poi seleziona **Aggiungi**.

Se non specifichi un orario, la routine viene eseguita alle 8:00, secondo l’ora della tua Machine. Alla prima esecuzione le viene assegnato un nome breve.

Selezionando **Aggiungi** viene prima eseguito un test, così puoi vedere il risultato prima di salvare la routine. Non viene inviato né salvato nulla. Poi **Aggiungi** la attiva con la frequenza scelta, **Cambia** prova altre parole o un nuovo nome e **Annulla** la elimina.

## Chiederne una in chat

Nella chat di un’attività, nella chat con The Machine o in [Parla](talk-live.md), basta chiedere: «possiamo ripeterlo ogni settimana?», «tienilo d’occhio», «fallo ogni primo lunedì fino al 15 giugno». La routine si attiva subito, senza un’esecuzione di prova, e la chat mostra il nome, la frequenza e il prossimo orario, con **Apri** e **Cambia**.

Una routine richiesta per un’attività si basa su quell’attività: a ogni esecuzione legge il risultato e le persone a cui hai già scritto, così nessuno riceve due volte lo stesso messaggio. L’attività mostra «Si ripete ogni mercoledì», anche quando è completata. Selezionala per aprire la routine.

Quando un’esecuzione deve preparare dei messaggi, fino a tre vengono raccolti in un’unica attività, pronti per essere letti e **Invia**. Non viene inviato nulla automaticamente. Se il risultato non contiene messaggi, ricevi una notifica. Se non ci sono novità, la routine non dà segno di sé.

Puoi fare domande sulle routine allo stesso modo: «cosa fai per me ogni settimana?», «spostala alle 9», «mettila in pausa», «eseguila ora», «smetti di ripeterla». Quando una risposta dice che qualcosa è stato programmato, è così: The Machine controlla la risposta con le tue routine prima di mostrartela.

## Quando succede qualcosa

Una routine può anche essere eseguita quando arriva un messaggio. Inizia con «ogni volta che», poi descrivi l’evento, aggiungi una virgola e indica cosa fare: «ogni volta che un cliente segnala un bug, controlla su GitHub se è già stato segnalato e prepara una risposta». Puoi aggiungere una condizione con «solo se»: «ogni volta che arriva una fattura, solo se supera i 1.000, aggiungila al mio foglio».

L’esecuzione di prova è una **Verifica con la cronologia**: elenca i messaggi degli ultimi 14 giorni che l’avrebbero attivata, senza eseguire nulla. Se la posta in arrivo è molto trafficata, controlla gli ultimi messaggi, fino a qualche centinaio, e indica fino a quando è arrivata. Se i tuoi messaggi iniziano più avanti, per esempio perché hai appena collegato una casella di posta, indica da dove partono. Seleziona **Verifica con la cronologia** sulla scheda per ripetere il controllo. La scheda mostra **Quando** e descrive l’evento, invece di indicare una frequenza.

**Provala sull’ultima** esegue davvero la routine sul messaggio più recente trovato e mostra il risultato, insieme a ciò che ha letto e a ciò che ha escluso. Non invia né salva nulla. **Provalo sul prossimo** usa un altro messaggio.

Per eseguire una skill in questo modo, seleziona **Esegui quando…** nella relativa scheda, in Apprendimento > Skill. La scheda indica il nome della skill.

La routine controlla email e chat, a meno che tu non specifichi un servizio («su Slack», «via email») o le riunioni («un invito a una riunione»). Indica un indirizzo o un dominio («chiunque abbia un indirizzo acme.com») per controllare solo quelli. Indica un’azienda, il lavoro o la sfera personale per limitare il controllo a quell’ambito.

Controlla solo i messaggi che arrivano dopo che l’hai aggiunta o ripresa. Non viene mai eseguita sui messaggi importati, sui primi messaggi ricevuti da un account appena collegato, sui tuoi messaggi o su contenuti creati da The Machine, come una bozza di una routine.

Ogni esecuzione resta nell’ambito dei messaggi che l’hanno attivata: legge solo i messaggi di quell’ambito e usa solo ciò che The Machine ha imparato lì. Le bozze vengono messe in un’attività, come per qualsiasi altra routine.

Prima vengono applicati i controlli semplici: il tipo di messaggio, chi l’ha inviato e il suo ambito. Solo quando le tue parole richiedono una valutazione, per esempio «segnala un bug», un piccolo modello IA legge i nuovi messaggi a gruppi, con un limite giornaliero, per contenere i costi.

I messaggi di una conversazione avviano una sola esecuzione. Una conversazione che ne ha già avviata una non ne avvia un’altra per 12 ore. Un messaggio diretto su Slack conta come una conversazione; un canale viene suddiviso per thread. Una nuova risposta di un cliente in una conversazione su Intercom conta come nuovo messaggio, e viene letta dal piccolo modello. Se un’esecuzione è ancora in attesa, include i nuovi messaggi.

La scheda indica quante esecuzioni può avviare al giorno: fino a 50, a meno che tu non scelga un altro numero. In **Cambia quando** trovi Esecuzioni al giorno: 20, 50, 100 o Nessun limite. Quando raggiunge il limite giornaliero, la scheda indica In pausa per oggi e conta i messaggi esclusi. Se aumenti il limite, la routine riparte subito.

Anche con Nessun limite, si applicano il limite giornaliero di messaggi controllati dal piccolo modello, il limite del tuo piano d’uso e il limite giornaliero d’uso di ogni routine. Quando quest’ultimo viene raggiunto, la routine resta in pausa fino al giorno dopo.

**Cambia quando** passa da una frequenza alle istruzioni «ogni volta che…» e viceversa. **Metti in pausa** interrompe i controlli. Dopo **Riprendi**, la routine riparte dai messaggi che arrivano da quel momento.

## Modelli

In fondo a Routine, nella sezione **Modelli**, seleziona **Aggiungi** per attivare una routine già pronta. Viene eseguita subito una volta, poi ogni mattina alle 7:30. Pulizia spam viene eseguita ogni ora, Occasioni di seconda mano ogni 3 ore, Unire i puntini, Cos’è cambiato? e Scoperte una volta a settimana, Abbonamenti e prove una volta al mese. La scheda mostra le istruzioni della routine, come per tutte le altre, e **Modifica** permette di cambiarle o di rinominarla.

Quando arrivano molte newsletter e Pulizia newsletter è disattivata (25 o più in una settimana, da almeno 5 mittenti), sopra le attività appare una riga che indica quante ne sono arrivate e cosa farebbe la routine, con **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo quando in una settimana hai spostato manualmente almeno 5 email nello spam. Selezionando **Attiva**, viene aggiunta come con **Aggiungi**. Selezionando **No, grazie**, non verrà più proposta. Questo vale anche per i modelli che avevi già usato.

**Pulizia newsletter** crea un’attività per ogni ambito, lavoro e sfera personale, con le newsletter dell’ultimo giorno. Per ognuna puoi scegliere **Tieni** o **Disiscriviti**. Per disiscriverti viene usato il link apposito della mailing list, se disponibile, oppure viene inviata un’email di disiscrizione dal tuo indirizzo, se l’invio è attivo. Altrimenti The Machine si disiscrive dalla pagina della mailing list nel proprio browser. Se serve accedere, completare un captcha o fare una scelta, tocca a te: la riga spiega il motivo e mostra **Apri la pagina di disiscrizione**.

Vuoi evitare che una mailing list generi attività, ma continuare a riceverne le email? Nella chat di una sua email, scrivi «Questa lista non deve mai creare un’attività».

Le ricevute, gli ordini e le notifiche di pagamento vengono esclusi. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, sono elencate sotto il nome di chi le ha scritte. Non ti disiscrivono mai dal gruppo. Se il mittente non offre un’opzione di disiscrizione, la riga mostra **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni ambito con email di mittenti sconosciuti che sembrano spam. Per ognuna puoi scegliere **Spam** o **Non è spam**. Outlook sposta lo spam in Posta indesiderata, mentre Gmail lo segnala come spam. La routine controlla ogni ora, perciò lo spam viene di solito individuato prima che tu lo veda. Se l’attività è ancora aperta, le nuove email di spam vengono aggiunte alla stessa attività.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, non può spostare le email nello spam. In questo caso, **Spam** mostra un link per segnalarle in Gmail e The Machine ricorda il mittente come spam. Se non hai collegato un account di posta, il modello mostra **Collega la posta** al posto di **Aggiungi**.

Un mittente è sconosciuto se non gli hai mai scritto. Un «Re:» conta come conversazione solo in un thread a cui hai scritto. Le email ricevute tramite un indirizzo di gruppo, come un Google Group, vengono attribuite a chi le ha scritte, non al gruppo.

Non ti verrà chiesto di nuovo cosa fare con un mittente che hai contrassegnato con **Non è spam** in quella casella di posta. Se un mittente che hai segnalato come spam, nell’attività o nella tua casella di posta, riesce di nuovo a raggiungerla, comparirà nella prossima attività come **Già segnato come spam**, con **Spam** già selezionato. Basta un tocco per confermare.

**Spam** sposta solo quella email, non il resto della conversazione. Le email ricevute tramite un gruppo o una mailing list vengono valutate ogni volta da capo. Anche le email che hai spostato manualmente nello spam aiutano a riconoscere messaggi simili.

Non cambia nulla finché non confermi nell’attività o non dici di sì in [Parla](talk-live.md). Tocca il mittente per leggere prima l’email: resta non letta e non cambia nulla. Puoi leggere una newsletter mentre le immagini si caricano. Da Pulizia spam le immagini dal web non vengono caricate, così il mittente non può sapere che l’hai aperta.

Non ti verrà chiesto di nuovo cosa fare con i mittenti su cui hai già deciso. Se in un giorno non arrivano newsletter o spam, non viene creata alcuna attività. Queste attività non inviano mai notifiche.

Quando hai deciso cosa fare con tutti i mittenti, l’attività indica che è terminata e mostra **Segna come completata**.

**Riepilogo giornaliero** raccoglie una volta al giorno, in un’unica attività, le poche newsletter che meritano la tua attenzione. Ogni selezione spiega in una riga perché è rilevante per te. Tocca una newsletter per leggere l’email oppure seleziona **Apri nella tua posta**. Include solo newsletter, mai email di persone, ricevute o messaggi di mittenti da cui ti sei disiscritto. Esclude anche ciò che hai già letto. Se non trova nulla di rilevante, non crea alcuna attività.

Impara cosa ti interessa da ciò che apri, aggiungi ai preferiti o archivi senza leggere, e dalle opzioni **Altri così** e **Meno così** disponibili per ogni selezione. Gli argomenti usati per le selezioni si trovano nella scheda della routine, sotto **Più su** e **Meno su**. Rimuovi un argomento con × o aggiungine uno. Quelli tratteggiati sono stati individuati automaticamente. Un nuovo riepilogo sostituisce quello ancora aperto e non invia mai notifiche.

Legge solo il mittente, l’oggetto e l’inizio di ogni nuova newsletter, poi pone alla tua IA una breve domanda al giorno, con un limite per contenere i costi. **Cambia quando** permette di impostare l’orario. Se modifichi le istruzioni, la routine funziona come qualsiasi altra, seguendo le tue indicazioni.

**Compleanni** crea un’attività per ogni persona a te vicina che compie gli anni oggi: persone a cui scrivi direttamente, come amici, familiari e contatti abituali. Per ognuna prepara un breve messaggio di auguri nella chat che usi di solito, per esempio la chat WhatsApp o il thread email, nella lingua della persona. Il messaggio viene inviato solo se lo invii tu. Se quel giorno non ci sono compleanni, non viene creata alcuna attività.

I compleanni vengono presi dai calendari: gli eventi dei compleanni e il calendario Compleanni di Google, letti ogni mattina anche se non sono sincronizzati, e il calendario Compleanni di Outlook. Vengono presi anche dai tuoi contatti Google su una Machine ospitata autonomamente e da un campo data chiamato Birthday per una persona nel Graph. Se non è ancora stato trovato alcun compleanno, il risultato mostra **Nessuna informazione sui compleanni** e spiega come aggiungerla.

**Importa i compleanni da Facebook**: dopo aver attivato Compleanni, un’attività offre di leggere la pagina dei compleanni di Facebook. Tocca **Importa** e The Machine apre la pagina nel proprio browser, scorre finché non sono stati caricati tutti i mesi e legge il nome e il compleanno di ogni amico. Mostra quante persone ha trovato e chi ha associato a persone nel tuo Graph in base al nome e al cognome. Se più persone hanno lo stesso nome, vengono escluse e indicate nell’elenco.

Solo **Salva** aggiunge le informazioni, nella pagina di ogni persona: il compleanno e, se non ha ancora una foto, la sua immagine del profilo Facebook. Un compleanno o una foto che hai aggiunto lì non vengono modificati; una foto già presente non viene mai sostituita. Non viene scritto nulla su Facebook.

La pagina non viene riletta automaticamente: per farlo, seleziona **Importa di nuovo** nell’attività. Il browser deve avere una sessione Facebook attiva. In caso contrario, tocca **Accedi a Facebook** nell’attività e accedi. Una volta effettuato l’accesso, la pagina viene letta automaticamente. The Machine non accede mai al posto tuo.

Gli amici che non sono presenti nel Graph vengono conteggiati e ne vengono mostrati alcuni nomi. **Aggiungi … come contatti personali** li aggiunge tutti in una volta, anche dopo aver selezionato Salva. Per ognuno vengono aggiunti il nome e il compleanno, senza condividerli mai con una Fleet di lavoro. Le persone con un nome già presente nel Graph, o che hai eliminato definitivamente, vengono escluse. I promemoria dei compleanni vengono comunque creati solo per le persone a cui scrivi.

Selezionando **Annulla** nell’attività, vengono rimosse esattamente quelle persone, anche dopo aver selezionato **Importa di nuovo**.

**Abbonamenti e prove** legge una volta al mese ricevute, fatture e avvisi di rinnovo, poi raccoglie gli abbonamenti in un’unica attività. Per ognuno indica il costo, la prossima data di addebito e segnala se sta per finire una prova o se il prezzo è aumentato. Elenca solo quelli identificati con certezza. Se non trova nulla, non crea alcuna attività.

Per ogni abbonamento, scegli **Tieni** o **Disdici**. Non ti verrà chiesto di nuovo cosa fare per un abbonamento che hai deciso di tenere, a meno che il prezzo non cambi. **Disdici** mostra la pagina per annullarlo oppure una bozza con la richiesta di disdetta, che viene inviata solo se la invii tu. Tra un controllo e l’altro, la routine controlla ogni giorno e crea un’attività se una prova o un rinnovo comporta un addebito entro 7 giorni.

Per completare la disdetta sul sito, per esempio passando a un piano gratuito, chiedilo nella chat dell’attività. La richiesta vale come autorizzazione: The Machine agisce nel proprio browser e, se serve fare qualcosa che non hai chiesto, aspetta la tua conferma. Vedi [Fallo](do-it.md).

**Restare in contatto** ti ricorda ogni tanto di farti sentire con una persona a te vicina, solo quando c’è un motivo concreto. Nella scheda, scegli chi includere da un breve elenco di persone con cui hai scambiato messaggi direttamente, in entrambe le direzioni, nel corso di alcuni mesi. Oppure tocca **Qualcun altro** per cercare nel Graph chiunque altro, per nome o indirizzo. Premi Invio per aggiungere il primo risultato, Esc per chiudere. I contatti di lavoro e i colleghi non vengono mostrati. Rimuovi una persona con ×.

Ricevi un promemoria solo se è passato molto più tempo del solito dall’ultima conversazione e c’è qualcosa di specifico da dire: una notizia che ha condiviso, anche nel riepilogo sulla sua pagina, una promessa ancora in sospeso o un messaggio a cui non hai mai risposto.

Le notizie con una data futura, come un trasloco il mese prossimo, vengono ricontrollate subito dopo quella data, insieme ai messaggi più recenti. Il motivo e un breve messaggio, scritto nella lingua della persona e nella chat che usi di solito, vengono raccolti in un’unica attività. Il messaggio viene inviato solo se lo invii tu. Se non c’è nulla da dire, non viene creata alcuna attività.

Vengono inviati al massimo due promemoria a settimana e uno per persona al mese. Non ne riceve uno chi ha parlato con te di recente. Se selezioni **Non serve** su un promemoria, la routine aspetta più a lungo prima di ricordarti di quella persona, e ogni volta aspetta ancora di più.

Non invia mai notifiche e resta nella sfera personale: non viene mai condivisa con una Fleet di lavoro, non si basa mai sul lavoro, cioè su ciò che è arrivato nei tuoi account di lavoro o su promesse e fatti di lavoro, e prepara il messaggio in una conversazione fuori dal lavoro, se ne hai una.

**Occasioni di seconda mano** controlla le ricerche su siti di annunci dell’usato, come Marktplaats, Vinted, eBay o Facebook Marketplace. Cerca sul sito applicando i filtri che vuoi, poi copia l’indirizzo dei risultati e incollalo dopo **Aggiungi**. Se vuoi, aggiungi filtri con parole tue, per esempio «meno di 300, entro 30 km, niente “per pezzi di ricambio”». Ogni ricerca è una routine a sé, quindi aggiungi un’altra routine per la ricerca successiva.

Ogni 3 ore apre la ricerca nel browser di The Machine e cerca annunci che non ha ancora visto. Prima controlla prezzo, distanza e parole da escludere, usando codice semplice.

Ogni nuovo annuncio che supera i controlli viene aperto. La tua IA ne valuta le condizioni in base alla foto e alla descrizione, e il venditore in base alle recensioni, alla valutazione e all’età dell’account. Le occasioni migliori vengono raccolte in un’unica attività, ognuna con foto, titolo, prezzo e un breve giudizio. Tocca un annuncio per aprirlo nel browser di The Machine.

Se l’attività è ancora aperta, le nuove occasioni vengono aggiunte in cima all’elenco, il conteggio aumenta e ricevi un’altra notifica, perché le buone occasioni spariscono in fretta. Quando la segni come completata, la prossima occasione crea una nuova attività. Se un’esecuzione non trova nulla di interessante, non cambia nulla.

La routine è progettata per essere leggera ed efficiente: legge la ricerca una volta per esecuzione, apre al massimo 6 annunci per esecuzione con una pausa tra uno e l’altro e controlla al massimo 40 annunci al giorno per tutte le ricerche. Ogni controllo consiste in una breve domanda alla tua IA con una foto. La prima esecuzione controlla gli annunci più recenti e segna come già visti gli altri, così quelle successive mostrano solo le novità.

Se il sito ti chiede di accedere, mostra una verifica per i robot o impedisce la lettura, un’attività te lo segnala con **Apri** per visualizzare la pagina nel browser di The Machine. Accedi o completa la verifica direttamente lì. La routine riproverà alla prossima esecuzione. The Machine non accede mai al posto tuo e non risolve le verifiche. Non contatta mai i venditori, non fa offerte e non acquista nulla.

**Modifica ricerca** nella scheda della routine permette di inserire un nuovo indirizzo o nuovi filtri. **Cambia quando** permette di scegliere un’altra frequenza, per esempio «ogni 6 ore».

**Riordini** legge le conferme degli ordini dei negozi online nella tua posta e individua gli articoli che compri più volte, come caffè, cibo per animali o vitamine. Quando è probabile che sia ora di comprarli di nuovo, crea un’attività con il prodotto, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto.

**Completa l’acquisto in negozio** apre [la pagina di pagamento del negozio](shop.md) con lo stesso prodotto e la stessa quantità, se The Machine riesce a verificare che corrispondano. In caso contrario, apre la pagina del prodotto. Controlla i dettagli e paga sul sito del negozio. The Machine non acquista mai nulla al posto tuo.

Servono almeno tre ordini dello stesso prodotto a intervalli regolari, quindi un acquisto occasionale o un intervallo insolito non crea alcuna attività. Per ora vengono controllati i negozi che usano Shopify. La tua IA legge solo le nuove email degli ordini provenienti da questi negozi, con una breve domanda per ogni esecuzione. Queste attività non inviano mai notifiche. Se ordini di nuovo il prodotto, l’attività aperta viene chiusa.

**Unire i puntini** confronta i thread recenti una volta a settimana per individuare attività che emergono solo mettendo insieme conversazioni separate. Per esempio, tre clienti segnalano lo stesso bug e in un altro thread c’è la soluzione, oppure un impegno di famiglia coincide con una prenotazione.

Crea al massimo quattro attività a settimana. Ognuna riporta i messaggi collegati e include una bozza o un piano pronto. Lavoro e sfera personale non vengono mai mescolati. Se il collegamento è debole, la data è già passata o un’attività copre già l’argomento, non viene creata un’attività. I thread già collegati non vengono ricollegati. Se non trova nulla di chiaro, mostra **Niente di nuovo**.

Legge ogni thread una volta, poi solo quando arriva un nuovo messaggio, così ogni settimana usa solo poche brevi richieste alla tua IA. **Esegui ora** avvia subito la routine. **Provalo** in **Modifica** mostra cosa creerebbe, senza creare attività.

**Cos’è cambiato?** controlla una volta a settimana i nuovi messaggi confrontandoli con quelli più vecchi, nelle email e nelle chat, come Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e altri. Li confronta anche tra loro: un messaggio WhatsApp può cambiare il significato di un’email di mesi prima. Lavoro e sfera personale non vengono mai confrontati. La routine non è ancora disponibile per tutti: appare in Modelli solo sulle Machine in cui è stata attivata.

Una funzione che hai lanciato potrebbe risolvere un’obiezione di un acquirente, un consiglio potrebbe rispondere a una nuova esigenza oppure una decisione che hai spiegato potrebbe basarsi su un’ipotesi non più valida.

L’attività spiega chiaramente cosa è cambiato e rispetto a cosa, per esempio «Acme ora dice che l’esportazione è disponibile; nell’email di marzo dicevano che mancava» oppure «il tuo messaggio WhatsApp di marzo». Include entrambi i messaggi e una bozza o un confronto.

Non viene inviato nulla automaticamente. I saluti, gli anniversari, le newsletter e le notizie senza cambiamenti non creano attività. Selezionando **Non serve**, il thread precedente viene escluso anche se arriva un altro aggiornamento. La routine controlla solo un campione e crea al massimo quattro attività a settimana, quindi potrebbe non trovare un collegamento. **Ferma** interrompe i controlli.

**Scoperte** cerca sul web, una volta a settimana, novità che potrebbero cambiare il tuo modo di lavorare: un finanziamento o una scadenza adatti al tuo lavoro, una regola che riguarda un progetto o uno strumento migliore per un problema nelle tue attività. Si basa sui tuoi progetti, sulle attività rimaste aperte per giorni, su ciò che ha imparato su di te e sui tuoi interessi per il riepilogo. Spesso non trova nulla e, in quel caso, non crea alcuna attività.

Lavoro e sfera personale vengono esaminati separatamente. Ogni scoperta crea un’attività discreta nell’ambito corrispondente, con una breve spiegazione e link alle fonti. La routine non cerca due volte la stessa cosa in una settimana e non ti mostra due volte la stessa pagina. Selezionando **Non serve** e spiegandone il motivo puoi aiutarla a orientarsi. Se esistono già due attività sullo stesso argomento, non ne crea altre. Se selezioni **Fallo** su una scoperta, legge e prepara una bozza. Per iscriversi o inviare qualcosa aspetta la tua conferma.

Le ricerche inviano solo parole in inglese semplice, parole tratte dagli argomenti del riepilogo e riferimenti a quest’anno o al prossimo. Per esempio: «finanziamento per l’innovazione per una piccola azienda software». Tutte le altre parole vengono escluse: nomi di persone, aziende, progetti e luoghi, domini email, numeri e indirizzi. Le modifiche alle istruzioni influenzano ciò che cerca, ma la routine continua a usare il proprio codice e non cambiano mai ciò che può inviare durante una ricerca.

Le ricerche usano il servizio di ricerca sul web già configurato sulla tua Machine. Ogni esecuzione ha un limite per le ricerche e per l’uso dell’IA e si interrompe quando lo raggiunge.

Finché la routine di un modello mantiene le istruzioni originali, usa il proprio codice senza consumare il piano della tua IA. Pulizia spam, per esempio, elenca prima in codice le nuove email di mittenti sconosciuti e pone una breve domanda alla tua IA solo se ne trova. Restare in contatto pone domande solo sulle poche persone selezionate. Se dai un nuovo nome alla routine, le istruzioni del modello restano invariate. Se le modifichi, la routine funziona come qualsiasi altra, seguendo le tue indicazioni.

Pulizia newsletter e Pulizia spam continuano a creare un’unica attività con una scelta per ogni email. Una routine Compleanni modificata mostra il risultato e prepara al massimo una bozza, invece di creare un’attività per ogni persona. Seleziona **Torna al modello** in **Modifica** per ripristinare le istruzioni originali.

## Cosa fa una routine

All’ora prevista, la tua Machine legge ciò che serve, per esempio messaggi, riunioni e Graph, e mostra il risultato nella pagina Routine. Ogni risultato indica **Pronta**, **Niente di nuovo** con una spiegazione oppure **Non ha funzionato** con una spiegazione. Un’esecuzione che termina senza un risultato conta come non riuscita, non come completata.

Le routine si limitano a leggere: i tuoi messaggi, le pagine web, GitHub e siti come X nel browser. Non inviano messaggi, non rispondono, non pubblicano e non modificano nulla. Aprono le pagine trovate nei contenuti letti o durante una ricerca, indirizzi di pagina semplici e siti conosciuti. Non aprono mai indirizzi creati apposta per contenere ciò che hanno letto. Solo un modello può modificare le email, e solo dopo la tua conferma nell’attività.

Quando il compito di una routine prevede la pubblicazione di un post o l’invio di un messaggio, la routine esegue tutti i passaggi precedenti e mostra la bozza, per esempio **Pronto per la pubblicazione su X:**. Dopo una vera esecuzione, ricevi una bozza sotto forma di attività da approvare. Un’esecuzione di prova la mostra soltanto.

Il nome indica di cosa si occupa la routine e dove interviene. Seleziona **Dalla tua routine** sotto il nome per aprirla. Il pulsante indica il passaggio da eseguire, per esempio **Prepara il post**: prepara il post, ma non lo pubblica. Puoi pubblicarlo dal risultato. Se The Machine non può pubblicarlo al posto tuo, il pulsante apre la pagina in cui puoi farlo.

L’attività viene assegnata all’ambito dell’account da cui verrà inviata, per esempio Lavoro per l’account X della tua azienda. Non ti verrà mai chiesto di spostarla.

Un’esecuzione può usare le tue [skill](skills.md) attive, selezionate in base al compito della routine. Vengono lette integralmente solo quelle adatte. Il risultato le elenca sotto **Usate:**. Una skill non fa mai inviare o modificare nulla a una routine.

Le tue routine si trovano sotto **Le tue routine**, dopo eventuali suggerimenti. I risultati lunghi vengono abbreviati in un’anteprima. Seleziona **Mostra altro** o tocca l’anteprima per aprirla.

Ogni esecuzione tiene conto dell’ultimo risultato, così può indicare cosa è cambiato da allora.

Dopo un’esecuzione riuscita, la tua Machine può creare una ricetta per automatizzare le letture che si ripetono, per esempio quali email o modifiche di GitHub controllare. Le esecuzioni successive seguono prima la ricetta, usando codice semplice. L’IA si occupa solo di scegliere le informazioni rilevanti e scrivere il risultato, usando meno token. La ricetta si limita a leggere. Se smette di funzionare, la routine procede da sola e la sistema. La ricetta si trova sotto **Avanzate: passaggi di script** nel menu ⋯.

## Giorni saltati

Se la tua Machine era spenta o impegnata, le esecuzioni saltate non si accumulano: viene eseguita una sola volta, usando solo la più recente. Ogni data viene elaborata una volta sola, anche dopo un riavvio.

Le routine vengono eseguite una alla volta e aspettano quando il consumo del piano IA è quasi al limite, come per tutte le attività in background. **Esegui ora** avvia subito la routine, prima delle altre esecuzioni programmate. Quando il risultato è pronto, appare sulla scheda. Se una routine si blocca o non può partire quel giorno, viene indicata come non riuscita e tenterà di nuovo all’esecuzione successiva.

## Modificare o interrompere una routine

Trovi queste opzioni nel menu ⋯ della routine. **Modifica** permette di cambiare il nome e le istruzioni. La frequenza e i risultati ottenuti finora restano invariati. **Cambia quando** permette di scegliere una nuova frequenza con parole tue, per esempio «ogni giorno feriale alle 8». Entrambe le opzioni mostrano **Salva** e **Annulla**. Su un computer puoi annullare anche premendo Esc o facendo clic fuori dalla finestra.

In **Modifica**, **Provalo** esegue una volta le nuove istruzioni e mostra il risultato. La routine resta invariata finché non selezioni **Salva**.

**Metti in pausa** interrompe le esecuzioni finché non selezioni **Riprendi** sulla scheda. Le routine in pausa si trovano sotto **In pausa**, dopo le altre routine. Le esecuzioni saltate durante la pausa non verranno recuperate. **Ferma** interrompe definitivamente la routine.

Puoi avere fino a 20 routine, incluse quelle in pausa. Ferma una routine per aggiungerne un’altra.

Se selezioni **Chiedi modifiche** nell’attività di una routine o scrivi nella relativa chat, e la tua richiesta vale per tutte le esecuzioni, per esempio «non usare mai emoji», l’attività propone **Cambia anche la routine**. L’opzione appare nell’attività e nella chat, sotto la risposta. Mostra come cambieranno le istruzioni della routine, che verranno aggiornate solo se tocchi **Cambiala**. Seleziona **Lasciala così** per mantenerle invariate. Se chiedi una modifica solo a quella bozza, l’opzione non appare.

## Avanzate: passaggi di script

Non serve scrivere script: descrivi con parole tue cosa deve fare una routine e la tua Machine penserà al resto.

Per chi ha più esperienza, una routine può anche eseguire i propri comandi sulla tua Machine. Nel menu ⋯, seleziona **Avanzate: passaggi di script**. **Modifica** mostra i passaggi solo se la routine ne contiene già qualcuno. **Recupera dati** esegue prima un comando, nella cartella indicata, o nella cartella Home se non ne indichi una, per il numero di secondi specificato. Il risultato viene passato all’esecuzione. Se non aggiungi istruzioni, il risultato del comando diventa il risultato della routine.

Dopo due esecuzioni non riuscite per lo stesso motivo, la tua Machine controlla se una skill è disattivata, se manca un comando o una cartella, se non è accessibile o se manca una pagina di ricerca. Se è così, te lo comunica una volta e aspetta. Apri la routine per risolvere il problema. Le esecuzioni automatiche riprendono quando la configurazione funziona di nuovo. Una routine che hai messo in pausa resta in pausa.

Interruzioni temporanee, limiti d’uso, timeout del browser e **Niente di nuovo** non mettono in pausa una routine. **Provalo** non conta ai fini delle due esecuzioni non riuscite.

**Verifica** usa il risultato dell’esecuzione come input. Se il comando termina con un errore, il risultato mostra **Non ha funzionato** e il messaggio restituito. Anche un comando Recupera dati non riuscito viene segnalato allo stesso modo.

I comandi devono essere scritti su una sola riga e vengono eseguiti senza shell: niente pipe o variabili. I passaggi di script sono a tua responsabilità e vengono configurati solo nella tua dashboard. Anche un’esecuzione di prova o **Provalo** esegue Recupera dati e lo segnala, ma non invia né salva nulla. Una routine non invia mai nulla, quindi i passaggi di script dovrebbero limitarsi a leggere.

## Dai tuoi job di OpenClaw

Se in passato hai creato job programmati in OpenClaw, la tua Machine li legge, senza modificarli, e propone come routine quelli adatti, sotto **Suggerito**. Ogni job viene eseguito una volta, così puoi vedere un risultato reale.

La tua Machine mantiene le correzioni apportate al job ed esclude ciò che il job ha inviato o pubblicato. Se un job ha eseguito uno script o ha letto dati raccolti da uno script, lo include come Recupera dati. **Aggiungi** trasforma il job in una routine. Selezionando **No, grazie**, non verrà più chiesto di quel job. Se un job ti ricordava di fare qualcosa, To-do propone invece di trasformarlo in un’attività ricorrente.

Prima di aggiungere un suggerimento, puoi modificarlo come qualsiasi altra routine con **Modifica** e **Cambia quando** nel menu ⋯. **Esegui di nuovo** lo avvia subito con le istruzioni attuali, così puoi vedere risultati più recenti, per esempio dopo un weekend tranquillo. La routine si limita a leggere, viene eseguita una volta per tocco e il nuovo risultato sostituisce quello precedente.

Se in passato la chat di un’attività ha creato un job di questo tipo, viene proposto anche sotto **Suggerito**, con un link all’attività. Se selezioni **Aggiungi**, il vecchio job viene disattivato nello stesso momento, così non viene eseguito due volte.

Puoi avere al massimo tre altri suggerimenti in attesa. Dopo una settimana di esecuzioni riuscite, la routine chiede **Disattivare il vecchio job di OpenClaw?**. Il job viene disattivato solo se selezioni **Disattiva**. Puoi riattivarlo in OpenClaw. **Tienilo** lascia attivi entrambi.

## Da quello che fai

La tua Machine nota anche le attività che svolgi con regolarità e le propone come routine sotto **Suggerito**, anche se non usi OpenClaw. Cerca:

- la stessa richiesta ripetuta almeno tre volte di seguito, per esempio «riepiloga i ticket di assistenza aperti» ogni lunedì;
- un’email che invii regolarmente, per esempio un rapporto settimanale al tuo team;
- newsletter ed email di aggiornamento che arrivano ogni settimana;
- un canale Slack attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una alla volta alla stessa persona, per esempio email di scuola e associazioni al tuo partner. Un riepilogo settimanale evita di doverle inoltrare;
- la stessa richiesta a cui rispondi regolarmente, per esempio un’approvazione mensile per la stessa persona.

Ogni suggerimento spiega cosa ha rilevato, per esempio «Richiesto 4 volte di seguito» o «Inoltrate 6 email a Sam in 3 settimane», ed è stato eseguito una volta, così puoi vedere un risultato reale. Può trattarsi di un riepilogo del team, un breve aggiornamento prima di una chiamata settimanale, un riepilogo dell’assistenza o dello sviluppo, un aggiornamento sui tuoi numeri o un riepilogo delle newsletter che ricevi.

Vengono suggerite solo attività specifiche per te e chiaramente utili: per esempio, un riepilogo di notizie basato sulle tue newsletter, mai un riepilogo generico. Se non trova nulla di adatto, non viene mostrato alcun suggerimento.

La tua Machine controlla al massimo una volta al giorno e propone al massimo un nuovo suggerimento a settimana, senza inviare notifiche. Se selezioni **No, grazie**, il suggerimento non verrà più riproposto. I messaggi inoltrati e le risposte restano associati all’account da cui sono stati inviati, così lavoro e sfera personale non si mescolano. Tutto resta sulla tua Machine. Se chiudi regolarmente un’attività, viene invece proposto di trasformarla in un’attività ricorrente.

## Routine e attività ricorrenti

Dipende da chi svolge l’attività ogni volta. Se la svolgi tu, una [attività ricorrente](recurring.md) te la ripropone. Se la svolge la tua Machine, crea una routine, anche se vuoi comunque approvare ciò che prepara. Se lo chiedi in chat, viene scelta l’opzione giusta. Usa un’attività ricorrente per «paga l’affitto il primo del mese» e una routine per «ogni venerdì, dimmi quali trattative si sono fermate».
