---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola, con una certa frequenza, come un riepilogo del lunedì sulle trattative aperte. Si limita a leggere.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 1ae1afb4d1c6e6d0
---
## Creane una

Apri **Routine** nella barra laterale e scrivi in una riga cosa deve fare e quando: «ogni lunedì alle 9, fai il riepilogo delle mie trattative aperte» oppure «ogni mattina nei giorni feriali, elenca le email a cui devo ancora rispondere». Poi tocca **Aggiungi**.

Se non indichi un orario, la routine viene eseguita alle 8:00. L’orario si basa sull’orologio della tua Machine. La prima esecuzione le assegna un nome breve.

Con **Aggiungi** viene prima eseguita una prova, così puoi vedere il risultato prima di tenerla. Non viene inviato né salvato nulla. Poi **Aggiungi** la attiva con la frequenza indicata, **Cambia** prova altre parole o un nuovo nome e **Annulla** la elimina.

## Chiedine una in una chat

Nella chat di un’attività, nella chat con The Machine o in [Parla](talk-live.md), chiedi semplicemente: «possiamo ripeterlo ogni settimana?», «tieni d’occhio questa cosa», «fallo ogni primo lunedì fino al 15 giugno». La routine si attiva subito, senza una prova, e la chat mostra il suo nome, la frequenza e la prossima esecuzione, con **Apri** e **Cambia**.

Una routine richiesta su un’attività si basa su di essa: a ogni esecuzione legge il risultato dell’attività e a chi hai già scritto, così nessuno riceve due volte lo stesso messaggio. L’attività mostra «Si ripete ogni mercoledì», anche quando è completata. Tocca la dicitura per aprire la routine.

Quando un’esecuzione prepara dei messaggi, fino a tre vengono raccolti in un’attività, pronti da leggere e **Invia**. Non viene inviato nulla automaticamente. Se il risultato non contiene messaggi, ricevi una notifica; se non trova nulla di nuovo, non succede niente.

Chiedi informazioni sulle routine allo stesso modo: «cosa fai per me ogni settimana?», «spostala alle 9», «mettila in pausa», «eseguila ora», «smetti di ripeterla». Quando una risposta dice che qualcosa è programmato, è così: prima di mostrarti la risposta, The Machine la controlla rispetto alle tue routine.

## Quando succede qualcosa

Una routine può anche essere eseguita quando arriva un messaggio. Inizia con «ogni volta che», poi indica cosa succede, una virgola e cosa fare: «ogni volta che un cliente segnala un bug, controlla su GitHub se ci sono segnalazioni e prepara una risposta». Aggiungi una condizione con «solo se»: «ogni volta che arriva una fattura, solo se supera 1.000, aggiungila al mio foglio».

La prova è una **Verifica con la cronologia**: elenca i messaggi degli ultimi 14 giorni che l’avrebbero avviata, senza eseguire nulla. Se la posta in arrivo è molto attiva, controlla gli ultimi cento messaggi circa e indica fino a che punto è arrivata. Se i messaggi iniziano più tardi, per esempio perché hai appena collegato una casella, indica da quando. **Verifica con la cronologia** sulla scheda della routine ripete il controllo. La scheda mostra **Quando** e cosa succede, invece della frequenza.

Con **Provala sull’ultima** la routine viene eseguita davvero sul messaggio più recente trovato e mostra il risultato, cosa ha letto e cosa ha tralasciato. Non invia né salva nulla. **Provalo sul prossimo** usa un altro messaggio.

Per eseguire una skill in questo modo, seleziona **Esegui quando…** sulla skill in Apprendimento > Skill. La scheda della routine indica il nome della skill.

La routine controlla email e chat, a meno che tu non specifichi un servizio («su Slack», «via email») o una riunione («un invito a una riunione»). Indica un indirizzo o un dominio («chiunque abbia un indirizzo su acme.com») per controllare solo quelli. Indica un’azienda, il lavoro o il personale per limitarti a quell’ambito.

Controlla solo i messaggi che arrivano dopo che l’hai aggiunta o ripresa. Non viene mai eseguita sulla cronologia importata, sui messaggi importati quando colleghi un account per la prima volta, sui tuoi messaggi o su qualsiasi contenuto creato da The Machine, come una bozza di una routine.

Ogni esecuzione resta nell’ambito dei messaggi che l’hanno avviata: legge solo i messaggi di quell’ambito e usa solo ciò che The Machine ha imparato lì. Le bozze vengono preparate in un’attività, come per qualsiasi altra routine.

Prima vengono applicati i controlli più semplici: il tipo di messaggio, chi l’ha inviato e il suo ambito. Solo se le tue parole richiedono una valutazione, per esempio «segnala un bug», un piccolo modello di IA legge i nuovi messaggi a gruppi, con un limite giornaliero, così i costi restano contenuti.

I messaggi di una conversazione avviano una sola esecuzione, e una conversazione che ne ha già avviata una non ne avvia un’altra per 12 ore. Un messaggio diretto su Slack conta come una conversazione; un canale viene suddiviso in base ai thread. Una nuova risposta di un cliente in una conversazione di Intercom conta come un nuovo messaggio e viene letta dal piccolo modello.

Se un’esecuzione è ancora in attesa, include i nuovi messaggi della conversazione. Se i messaggi arrivano contemporaneamente in più conversazioni, ognuna avvia la propria esecuzione, una dopo l’altra.

La scheda indica quante esecuzioni avvia al giorno: fino a 50, a meno che tu non scelga un altro numero. In **Cambia quando** trovi Esecuzioni al giorno: 20, 50, 100 o Nessun limite. Quando raggiungi il limite giornaliero, la scheda mostra In pausa per oggi e conta i messaggi esclusi. Aumentando il limite, la routine riparte subito.

Anche con Nessun limite, restano validi il limite giornaliero dei messaggi controllati dal piccolo modello, il budget di utilizzo e il budget giornaliero di ogni routine. Quando quest’ultimo si esaurisce, la routine va in pausa fino al giorno successivo.

**Cambia quando** permette di passare da una frequenza alle parole «ogni volta che…» e viceversa. **Metti in pausa** interrompe il controllo dei messaggi; dopo **Riprendi**, la routine ricomincia dai messaggi in arrivo.

## Modelli

In fondo a Routine, sotto **Modelli**, **Aggiungi** attiva una routine già pronta. Viene eseguita subito una volta, poi ogni mattina alle 7:30. Pulizia spam viene eseguita ogni ora, Occasioni di seconda mano ogni 3 ore, Unire i puntini, Cos’è cambiato? e Scoperte una volta a settimana, Abbonamenti e prove una volta al mese. La scheda mostra le parole usate, come per qualsiasi routine, e **Modifica** permette di cambiarle o di modificare il nome.

Se hai collegato GitHub o Stripe, l’elenco inizia con un esempio di routine avviata da un evento:

- «Ogni volta che un controllo non riesce su main in GitHub, dimmi cosa si è rotto e perché»
- «Ogni volta che un pagamento Stripe non va a buon fine, prepara un’email gentile per il cliente»

**Aggiungi** mostra prima la verifica con la cronologia; toccando **Aggiungi** anche lì, la routine viene attivata. Il risultato è visibile sulla scheda e in una notifica; un’eventuale bozza viene preparata in un’attività. L’esempio scompare quando una tua routine viene eseguita su quel servizio.

Quando arrivano molte newsletter e Pulizia newsletter è disattivata (almeno 25 in una settimana, da almeno 5 mittenti), sopra le attività viene mostrato un avviso con il numero di newsletter e cosa farebbe la routine, con **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo quando in una settimana hai spostato manualmente almeno 5 email nella cartella spam. **Attiva** la aggiunge come fa **Aggiungi** qui. Con **No, grazie** non verrà più proposta, e non verrà riproposto nemmeno un modello che avevi già usato.

**Pulizia newsletter** crea un’attività per ogni ambito, lavoro e personale, con le newsletter del giorno precedente. Per ognuna puoi scegliere **Tieni** o **Disiscriviti**. Per disiscriverti, usa il link diretto presente nell’elenco o invia un’email di disiscrizione dal tuo indirizzo, se l’invio è attivo. Altrimenti The Machine si disiscrive dalla pagina dell’elenco usando il proprio browser. Se la pagina richiede un accesso, un captcha o delle scelte, devi occupartene tu: la riga spiega il motivo e mostra **Apri la pagina di disiscrizione**.

Vuoi evitare le attività per una lista, ma continuare a riceverne le email? Nella chat di una delle sue newsletter, scrivi «Da questa lista non serve creare attività».

Ricevute, ordini e notifiche di pagamento vengono esclusi. Le email inviate tramite un indirizzo di gruppo, per esempio un Google Group, vengono elencate sotto il nome di chi le ha scritte e non ti fanno mai disiscrivere dal gruppo. Se il mittente non ha un’opzione per disiscriversi, la riga mostra **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni ambito con le email di mittenti sconosciuti che sembrano spam. Per ognuna puoi scegliere **Spam** o **Non è spam**. Outlook sposta lo spam in Posta indesiderata e Gmail lo segna come spam. Il controllo avviene ogni ora, quindi di solito lo spam viene individuato prima che tu lo veda. Le nuove email di spam vengono aggiunte alla stessa attività finché è aperta.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, non è possibile spostare le email nella cartella spam. In questo caso, **Spam** mostra un link per segnalarle a Gmail e The Machine ricorda il mittente come spam. Se non hai collegato un account di posta, al posto di **Aggiungi** il modello mostra **Collega la posta**.

Un mittente è sconosciuto se non gli hai mai scritto. «Re:» conta come una conversazione solo in un thread a cui hai partecipato. Le email inviate tramite un indirizzo di gruppo, per esempio un Google Group, vengono attribuite a chi le ha scritte, non al gruppo.

Un mittente che hai segnato come **Non è spam** non ti verrà più segnalato in quella casella. Se una nuova email di un mittente che avevi segnalato come spam, nell’attività o nella tua casella, riesce a raggiungerla di nuovo, comparirà nell’attività successiva come **Già segnato come spam**, con **Spam** già selezionato. Ti basta un tocco per confermare.

**Spam** sposta solo quell’email, non il resto della conversazione. Le email inviate tramite un gruppo o una mailing list vengono controllate da capo ogni volta. Anche le email che hai spostato manualmente nella cartella spam aiutano a individuare messaggi simili.

Non cambia nulla finché non confermi nell’attività o dici di sì in [Parla](talk-live.md). Tocca un mittente per leggere prima l’email: resterà non letta e non cambierà nulla. Puoi leggere una newsletter mentre si caricano le immagini. Nelle attività di Pulizia spam, le immagini dal web non vengono caricate, così il mittente non può sapere che l’hai aperta.

I mittenti per cui hai già deciso non verranno segnalati di nuovo. Se in un giorno non arrivano newsletter o spam, non viene creata un’attività. Queste attività non inviano mai notifiche.

Quando hai deciso per tutti i mittenti, l’attività indica che è terminata e mostra **Segna come completata**.

**Riepilogo giornaliero** raccoglie in un’unica attività, una volta al giorno, le poche parti delle newsletter che vale la pena leggere. Per ognuna spiega in una riga perché potrebbe interessarti. Tocca una voce per leggere l’email o usa **Apri nella tua posta**. Vengono incluse solo le newsletter, mai le email di persone, le ricevute, i mittenti da cui ti sei disiscritto o i contenuti che hai già letto. Se non trova nulla di interessante, non viene creata un’attività.

Impara cosa ti interessa da ciò che apri, aggiungi a Speciali o archivi senza leggere, e da **Altri così** e **Meno così** su ogni suggerimento. Gli argomenti usati per selezionare i contenuti sono sulla scheda della routine, sotto **Più su** e **Meno su**. Tocca × per rimuovere un argomento o aggiungine uno tuo. Quelli tratteggiati sono stati individuati automaticamente. Un nuovo riepilogo sostituisce quello ancora aperto e non invia mai notifiche.

Legge solo il mittente, l’oggetto e l’inizio di ogni nuova newsletter e pone alla tua IA una breve domanda al giorno, entro un limite, così i costi restano contenuti. **Cambia quando** imposta l’orario. Una volta modificate le parole, la routine viene eseguita come le altre, usando le parole che hai scelto.

**Compleanni** crea un’attività per ogni contatto stretto che compie gli anni oggi: persone a cui scrivi direttamente, come amici, familiari e contatti abituali. Per ognuno prepara un breve messaggio di auguri nel canale che usi di solito, come la chat WhatsApp o il thread email, nella sua lingua. Il messaggio viene inviato solo quando lo invii tu. Se quel giorno nessuno compie gli anni, non viene creata un’attività.

I compleanni provengono dai tuoi calendari: gli eventi compleanno e il calendario Compleanni di Google, letti ogni mattina anche se non sono sincronizzati, e il calendario Compleanni di Outlook; dai tuoi contatti Google su una Machine ospitata autonomamente; e da un campo data chiamato Birthday di una persona nel Graph. Se nessuna di queste fonti contiene ancora un compleanno, il risultato mostra **Nessuna informazione sui compleanni** e spiega come aggiungerne.

**Importa i compleanni da Facebook**: quando Compleanni è attiva, un’attività ti propone di leggere la pagina dei compleanni di Facebook. Tocca **Importa** e The Machine apre la pagina nel proprio browser, scorre fino a caricare tutti i mesi e legge il nome e il compleanno di ogni amico. Mostra quanti ne ha trovati e quali corrispondono a persone nel tuo Graph, in base al nome e al cognome. I nomi associati a più di una persona vengono ignorati e indicati nell’elenco.

Solo **Salva** li aggiunge alla pagina di ogni persona: il compleanno e, se non ha ancora una foto, la foto del profilo Facebook. Un compleanno o una foto che hai aggiunto tu vengono mantenuti; una foto già presente non viene mai sostituita. Non viene scritto nulla su Facebook.

La pagina non viene letta di nuovo automaticamente: per farlo, tocca **Importa di nuovo** nell’attività. Il browser deve aver effettuato l’accesso a Facebook. Se non lo ha fatto, tocca **Accedi a Facebook** nell’attività e accedi da lì. Una volta effettuato l’accesso, la pagina viene letta automaticamente. The Machine non accede mai al tuo posto.

Gli amici che non sono presenti nel tuo Graph vengono conteggiati e ne vengono mostrati alcuni nomi. **Aggiungi … come contatti personali** li aggiunge tutti in una volta, anche dopo aver salvato: ognuno con il proprio nome e compleanno, senza condividerlo con un Fleet di lavoro. I nomi già presenti nel tuo Graph, oppure appartenuti a qualcuno che hai eliminato definitivamente, vengono ignorati. I promemoria di compleanno vengono comunque creati solo per le persone a cui scrivi.

Con **Annulla** nell’attività rimuovi esattamente quelle persone, anche dopo aver toccato **Importa di nuovo**.

**Abbonamenti e prove** legge ogni mese le ricevute, le fatture e gli avvisi di rinnovo e raccoglie gli abbonamenti in un’unica attività: il costo, la prossima data di addebito e un avviso se termina una prova o aumenta il prezzo. Vengono elencati solo gli abbonamenti identificati con certezza. Se non ne trova, non viene creata un’attività.

Per ogni abbonamento, scegli **Tieni** o **Disdici**. Non ti verrà chiesto di nuovo se tieni un abbonamento, a meno che il prezzo non cambi. **Disdici** mostra la pagina per annullare l’abbonamento oppure prepara una bozza per chiederne la disdetta. La bozza viene inviata solo quando la invii tu. Tra un controllo e l’altro, la routine verifica ogni giorno e crea un’attività se una prova o un rinnovo verrà addebitato entro 7 giorni.

Per farlo direttamente sul sito, per esempio passando a un piano gratuito, chiedilo nella chat dell’attività. La richiesta vale come autorizzazione: The Machine lo fa nel proprio browser e qualsiasi operazione non compresa nella tua richiesta aspetta la tua conferma. Vedi [Fallo](do-it.md).

**Restare in contatto** ti ricorda ogni tanto di farti sentire con una persona cara, ma solo quando c’è un motivo concreto. Nella scheda scegli le persone da includere da un breve elenco di contatti con cui scambi messaggi direttamente da mesi. Oppure tocca **Qualcun altro** per cercare nel Graph una persona tramite nome o indirizzo. Premi Invio per aggiungere il primo risultato; Esc chiude la ricerca. I contatti e i colleghi di lavoro non vengono mostrati. Tocca × per rimuovere una persona.

Ricevi un promemoria solo se è passato molto più tempo del solito dall’ultima conversazione e c’è qualcosa di specifico da dire: una novità condivisa, anche nel riepilogo sulla sua pagina, una promessa ancora in sospeso o un messaggio a cui non hai mai risposto.

Le novità con una data futura, come un trasloco il mese prossimo, vengono controllate di nuovo subito dopo quella data, insieme ai messaggi più recenti. Il promemoria è un’unica attività con il motivo e un breve messaggio preparato nel canale che usi di solito, nella sua lingua. Viene inviato solo quando lo invii tu. Se non c’è nulla da dire, non viene creata un’attività.

Invia al massimo due promemoria a settimana e uno al mese per persona, e non ne invia a chi hai sentito di recente. Con **Non serve** su un promemoria, la routine aspetta più a lungo prima di riproporre quella persona, e allunga l’attesa ogni volta.

Non invia mai notifiche e resta nell’ambito personale: non viene mai condivisa con un Fleet di lavoro, non si basa mai sul lavoro (ciò che è arrivato ai tuoi account di lavoro, oppure una promessa o un fatto lavorativo) e prepara i messaggi in una conversazione non lavorativa, se ne hai una.

**Occasioni di seconda mano** controlla una ricerca su un sito di usato, come Marktplaats, Vinted, eBay o Facebook Marketplace. Cerca sul sito con i filtri che preferisci, copia l’indirizzo dei risultati e incollalo dopo aver toccato **Aggiungi**. Se vuoi, aggiungi filtri con parole tue, per esempio «meno di 300, entro 30 km, escludi “per pezzi di ricambio”». Ogni ricerca è una routine a sé, quindi aggiungila di nuovo per crearne un’altra.

Ogni 3 ore apre la ricerca nel browser di The Machine e cerca annunci che non ha ancora visto. Prezzo, distanza e parole escluse vengono controllati prima con codice semplice.

Per ogni nuovo annuncio che supera i filtri, la tua IA valuta le condizioni in base alla foto e alla descrizione, e il venditore in base alle recensioni, alla valutazione e all’età dell’account. Gli annunci più interessanti vengono raccolti in un’unica attività, ognuno con foto, titolo, prezzo e un breve giudizio. Tocca un annuncio per aprirlo nel browser di The Machine.

Finché l’attività è aperta, i nuovi risultati vengono aggiunti in cima, il conteggio aumenta e ricevi un’altra notifica: le occasioni migliori spariscono in fretta. Quando segni l’attività come completata, il risultato successivo avvia una nuova attività. Se un controllo non trova nulla di interessante, non cambia niente.

La routine limita le richieste e i costi: una sola lettura della ricerca per esecuzione, al massimo 6 annunci aperti per esecuzione con una pausa tra uno e l’altro, e al massimo 40 annunci controllati al giorno per tutte le tue ricerche. Ogni controllo pone alla tua IA una breve domanda e include una foto. La prima esecuzione controlla gli annunci più recenti e segna gli altri come già visti, così le esecuzioni successive mostrano solo le novità.

Se il sito ti chiede di accedere, mostra un controllo antirobot o impedisce la lettura, un’attività ti avvisa e mostra **Apri** per visualizzarlo nel browser di The Machine. Accedi o completa il controllo da lì; l’esecuzione successiva controllerà di nuovo. The Machine non accede mai né risolve i controlli al posto tuo, e non contatta i venditori, non fa offerte e non acquista nulla.

**Modifica ricerca** sulla scheda della routine permette di inserire un nuovo indirizzo o nuovi filtri; **Cambia quando** permette di scegliere un’altra frequenza, per esempio «ogni 6 ore».

**Riordini** legge le conferme degli ordini online nella tua posta e nota gli articoli che acquisti regolarmente, come caffè, cibo per animali o vitamine. Quando è probabile che sia arrivato il momento di ricomprarne uno, crea un’attività con l’articolo, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto.

**Completa l’acquisto in negozio** apre [la pagina di pagamento del negozio](shop.md) con lo stesso articolo e la stessa quantità, se The Machine riesce a verificare che corrispondano. Altrimenti apre la pagina dell’articolo. Controlla e paga sul sito del negozio. The Machine non acquista mai nulla al posto tuo.

Servono almeno tre ordini dello stesso articolo a intervalli regolari, quindi un acquisto isolato o un intervallo insolito non crea un’attività. Per ora vengono controllati i negozi che usano Shopify. A ogni esecuzione, la tua IA legge solo le nuove email d’ordine di questi negozi, con una breve domanda. Queste attività non inviano notifiche; se ordini di nuovo l’articolo, l’attività aperta viene chiusa.

**Unire i puntini** confronta una volta a settimana i thread recenti per individuare situazioni che emergono solo mettendo insieme conversazioni diverse. Per esempio, tre clienti segnalano lo stesso bug e un altro thread contiene la soluzione, oppure una data di famiglia coincide con una prenotazione.

Crea al massimo quattro attività a settimana, ognuna con le citazioni dei messaggi collegati e una bozza o un piano pronto. Il lavoro e l’ambito personale non vengono mai mescolati. Se il collegamento è debole, la data è già passata o un’attività copre già l’argomento, non viene creata una nuova attività. I thread già collegati non vengono collegati di nuovo. Se in una settimana non trova nulla di chiaro, mostra **Niente di nuovo**.

Legge ogni thread una volta e lo ricontrolla solo quando arriva un nuovo messaggio, quindi una settimana richiede poche brevi domande alla tua IA. **Esegui ora** avvia subito il controllo. **Provalo** in **Modifica** mostra cosa verrebbe creato, senza creare attività.

**Cos’è cambiato?** confronta ogni settimana i nuovi messaggi con quelli meno recenti, nelle email e nelle chat (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e altri), anche tra servizi diversi: un messaggio WhatsApp può cambiare il significato di un’email di mesi prima. L’ambito di lavoro e quello personale non vengono mai confrontati. La funzione non è ancora disponibile per tutti: appare in Modelli solo sulle Machine su cui è stata attivata.

Una funzionalità appena lanciata potrebbe superare l’obiezione di un potenziale cliente, un consiglio potrebbe rispondere a una nuova esigenza oppure una decisione che hai spiegato potrebbe basarsi su un’ipotesi non più valida.

Un’attività spiega chiaramente cosa è cambiato e rispetto a cosa, per esempio «Acme ora dice che l’esportazione è disponibile; nell’email di marzo diceva che mancava» oppure «il tuo messaggio WhatsApp di marzo», con entrambi i messaggi e una bozza o un confronto.

Non viene inviato nulla automaticamente. Promemoria, anniversari, newsletter e notizie senza cambiamenti non creano attività. **Non serve** esclude quel thread precedente, anche se arriva un altro aggiornamento. Viene controllato solo un campione e vengono create al massimo quattro attività a settimana, quindi alcuni collegamenti potrebbero non essere individuati. **Ferma** interrompe i controlli.

**Scoperte** cerca ogni settimana sul web informazioni che potrebbero cambiare il tuo modo di agire: un finanziamento o una scadenza adatti al tuo lavoro, una regola che riguarda un progetto o uno strumento migliore per un problema presente nelle tue attività. Si basa sui tuoi progetti, sulle attività rimaste aperte per giorni, su ciò che ha imparato su di te e sugli interessi del tuo riepilogo. Spesso non trova nulla e, in quel caso, non crea un’attività.

L’ambito di lavoro e quello personale vengono controllati separatamente. Ogni scoperta viene inserita come attività discreta nel relativo ambito, con una breve spiegazione e i link alle fonti. Non cerca mai la stessa cosa due volte in una settimana e non mostra due volte la stessa pagina. Con **Non serve** e una motivazione puoi indirizzare i risultati; due scoperte sullo stesso argomento interrompono le ricerche. **Fallo** su una scoperta permette solo di leggere e preparare una bozza: per iscriversi o inviare qualcosa serve la tua conferma.

Le ricerche inviano solo parole semplici in inglese, parole tratte dagli argomenti del tuo riepilogo e l’anno in corso o il prossimo, per esempio «finanziamento per l’innovazione per piccole aziende software». Tutte le altre parole vengono escluse: nomi di persone, aziende, progetti e luoghi, domini email, numeri e indirizzi. Le parole modificate influenzano le ricerche, ma la routine continua a usare il proprio codice e non modificano mai ciò che una ricerca può inviare.

Le ricerche passano dal servizio di ricerca web già configurato sulla tua Machine. Ogni esecuzione ha un limite di ricerche e di utilizzo dell’IA e si interrompe quando lo raggiunge.

Finché una routine basata su un modello mantiene le parole originali, viene eseguita con il proprio codice, senza usare il tuo piano IA. Pulizia spam, per esempio, elenca prima con il codice le nuove email di mittenti sconosciuti e pone alla tua IA una breve domanda solo se ne trova. Restare in contatto chiede informazioni solo sulle una o due persone selezionate. Se cambi il nome, le parole restano invariate. Quando modifichi le parole, la routine viene eseguita come le altre, usando quelle che hai scelto.

Pulizia newsletter e Pulizia spam continuano a creare un’unica attività con una scelta per ogni email. Se modifichi Compleanni, ottieni il risultato e al massimo una bozza, non un’attività per ogni persona. **Torna al modello** in **Modifica** ripristina le parole originali.

## Cosa fa una routine

All’orario stabilito, la tua Machine legge ciò che serve, per esempio i tuoi messaggi, le riunioni e il Graph, e mostra il risultato nella pagina Routine. Ogni risultato indica **Pronta**, **Niente di nuovo** (con il motivo) o **Non ha funzionato** (con il motivo). Un’esecuzione che termina senza risultato conta come un errore, mai come completata.

Le routine si limitano a leggere: i tuoi messaggi, le pagine web, GitHub e siti come X nel browser. Non inviano, non rispondono, non pubblicano e non modificano nulla. Aprono le pagine trovate nei contenuti letti o in una ricerca, gli indirizzi di pagine normali e i siti conosciuti, mai un indirizzo creato per trasmettere ciò che hanno letto. Solo un modello può modificare le email, e solo dopo la tua conferma nell’attività.

Quando il compito di una routine prevede la pubblicazione di un post o l’invio di un messaggio, esegue tutto fino a quel passaggio e mostra la bozza, per esempio **Da pubblicare su X:**. Dopo un’esecuzione reale, la bozza diventa un’attività da approvare. Una prova si limita a mostrarla.

Il nome indica l’argomento e dove verrà usato; **Dalla tua routine**, sotto il nome, apre la routine. Il pulsante indica il passaggio, per esempio **Prepara il post**: prepara il contenuto, ma non pubblica nulla. Puoi pubblicarlo dal risultato; se The Machine non può farlo al posto tuo, il pulsante apre la pagina in cui puoi pubblicarlo.

L’attività inizia nell’ambito dell’account da cui verrà inviato il contenuto, per esempio Lavoro per l’account X della tua azienda, quindi non ti verrà mai chiesto di spostarla.

Un’esecuzione può seguire le tue [skill](skills.md) attive, selezionate in base al compito della routine: vengono lette per intero solo quelle pertinenti. Il risultato le elenca sotto **Usate:**. Una skill non invia né modifica mai nulla per conto di una routine.

Le tue routine si trovano sotto **Le tue routine**, dopo gli eventuali suggerimenti. I risultati lunghi vengono ridotti a un’anteprima breve; **Mostra altro** o un tocco sull’anteprima apre il risultato completo.

Ogni esecuzione conosce il risultato precedente e può quindi indicare cosa è cambiato.

Dopo un’esecuzione riuscita, la tua Machine può creare automaticamente una ricetta per le operazioni di lettura che si ripetono, per esempio quali email o modifiche di GitHub controllare. Le esecuzioni successive le leggono prima usando codice semplice; poi l’IA seleziona ciò che conta e lo scrive, usando meno token. Una ricetta si limita a leggere. Se smette di funzionare, l’esecuzione procede da sola con la lettura e la corregge. La ricetta compare sotto **Avanzate: passaggi di script** nel menu ⋯.

## Giorni saltati

Se la tua Machine è spenta o occupata, le esecuzioni saltate non si accumulano: ne viene eseguita una sola, la più recente. Ogni data prevede una sola esecuzione, anche dopo un riavvio.

La routine parte entro circa un minuto dall’orario stabilito. Se due routine sono programmate per lo stesso orario, vengono eseguite una dopo l’altra. Come per tutte le attività in background, aspettano quando il limite di utilizzo del tuo piano IA è quasi raggiunto.

Su un computer di piccole dimensioni con OpenClaw, una routine può aspettare che finisca il controllo dei messaggi, fino a mezz’ora.

**Esegui ora** avvia subito la routine, prima delle esecuzioni programmate. Il risultato appare sulla scheda quando è pronto. Se si blocca o non può avviarsi quel giorno, viene segnalato come errore e la routine ci riprova all’esecuzione successiva.

Se un’esecuzione si interrompe per un riavvio, una perdita di connessione o un servizio IA troppo occupato, la tua Machine ci riprova lo stesso giorno: dopo 1, 10, 30 e 120 minuti, e poi quando il limite del tuo piano IA lascia spazio. La scheda indica quando. Continua a contare come l’unica esecuzione della giornata, quindi non ricevi mai due risultati. Non vuoi aspettare? Premi **Esegui ora**.

Se continua a non funzionare o la giornata è finita, la scheda indica il motivo. **Esegui ora** la avvia di nuovo; per una routine attivata da un evento, usa **Esegui di nuovo**.

## Modificala o interrompila

Trovi queste opzioni nel menu ⋯ della routine. **Modifica** permette di cambiare il nome e cosa fa; la frequenza e i risultati ottenuti restano invariati. **Cambia quando** permette di impostare una nuova frequenza con parole tue, per esempio «ogni giorno feriale alle 8». Entrambe le opzioni includono **Salva** e **Annulla**; su computer puoi anche premere Esc o fare clic fuori per annullare.

In **Modifica**, **Provalo** esegue una volta le nuove istruzioni e mostra il risultato. La routine resta com’è finché non tocchi **Salva**.

**Metti in pausa** interrompe le esecuzioni fino a quando non tocchi **Riprendi** sulla scheda. Le routine in pausa si trovano sotto **In pausa**, dopo le tue routine, e le esecuzioni saltate durante la pausa non vengono recuperate. **Ferma** interrompe definitivamente una routine.

Puoi avere al massimo 20 routine, comprese quelle in pausa. Fermane una per aggiungerne un’altra.

Se usi **Chiedi modifiche** nell’attività di una routine o scrivi nella relativa chat, e la richiesta riguarda tutte le esecuzioni, per esempio «non usare mai emoji», l’attività ti propone **Cambia anche la routine**. L’opzione appare nell’attività e nella chat, sotto la risposta. Mostra cosa verrà modificato nelle istruzioni della routine, che cambierà solo quando tocchi **Cambiala**. **Lasciala così** mantiene tutto com’è. Se la correzione riguarda solo quella bozza, non viene mostrata nessuna opzione.

## Avanzate: passaggi di script

Non serve scrivere uno script: descrivi con parole tue cosa deve fare una routine e la tua Machine penserà al resto.

Se hai più esperienza, una routine può anche eseguire comandi sulla tua Machine: apri il menu ⋯ e seleziona **Avanzate: passaggi di script**. **Modifica** li mostra solo quando una routine ne contiene già. **Recupera dati** esegue prima un comando, nella relativa cartella o, se non ne indichi una, nella tua cartella home, per il tempo massimo indicato in secondi. Il risultato stampato viene passato all’esecuzione. Se non aggiungi altre istruzioni, il risultato stampato diventa il risultato della routine.

Dopo due esecuzioni fallite allo stesso modo, la tua Machine controlla se una skill è disattivata, se manca un comando o una cartella, se non sono accessibili o se manca una pagina di ricerca. In tal caso te lo comunica una volta e aspetta. Apri la routine per correggere il problema. Le esecuzioni automatiche riprenderanno quando la configurazione sarà corretta. Una routine che hai messo in pausa resta in pausa.

Interruzioni temporanee, limiti di utilizzo, timeout del browser e **Niente di nuovo** non mettono una routine in pausa. **Provalo** non conta tra i due errori.

**Verifica** usa il risultato come input dopo l’esecuzione. Se termina con un errore, l’esecuzione mostra **Non ha funzionato** e il messaggio restituito dal controllo. Un comando Recupera dati che non riesce viene segnalato allo stesso modo.

Un comando deve stare su una sola riga e viene eseguito senza shell: niente pipe o variabili. I passaggi di script sono tuoi e si configurano solo nella tua dashboard. Una prova e **Provalo** eseguono anche Recupera dati e lo indicano; non inviano né conservano comunque nulla. Una routine non invia mai nulla, quindi i passaggi di script dovrebbero limitarsi a leggere.

## Dalle tue attività OpenClaw

Se in precedenza hai creato attività programmate in OpenClaw, la tua Machine le legge, senza modificarle, e propone quelle adatte come routine sotto **Suggerito**. Ognuna è stata eseguita una volta, quindi puoi vedere un risultato reale.

Conserva le tue modifiche all’attività e tralascia ciò che è stato inviato o pubblicato. Se un’attività eseguiva uno script o leggeva i dati raccolti da uno script, li aggiunge come Recupera dati. **Aggiungi** la trasforma in una routine; **No, grazie** impedisce che l’attività venga proposta di nuovo. Se un’attività ti ricordava di fare qualcosa, su Attività ti viene invece proposta come attività ricorrente.

Prima di aggiungere un suggerimento, puoi usare **Modifica** e **Cambia quando** nel menu ⋯ per modificarlo come qualsiasi altra routine. **Esegui di nuovo** lo esegue subito con le istruzioni attuali, così puoi vedere i risultati più recenti, per esempio dopo un fine settimana tranquillo. Si limita a leggere, viene eseguito una volta per tocco e il nuovo risultato sostituisce quello precedente.

Se in passato la chat di un’attività ha creato per te una di queste attività OpenClaw, verrà proposta anche sotto **Suggerito**, con un link all’attività. Toccando **Aggiungi**, la vecchia attività viene disattivata allo stesso tempo, così non viene eseguita due volte.

Possono essere in attesa al massimo tre altri suggerimenti. Dopo una settimana di esecuzioni riuscite, la routine chiede **Disattivare il vecchio job di OpenClaw?**. Il vecchio job viene disattivato solo se tocchi **Disattiva**; puoi riattivarlo in OpenClaw. **Tienilo** lascia attive entrambe le versioni.

## In base a ciò che fai

La tua Machine nota anche le attività che svolgi con una certa frequenza e le propone come routine sotto **Suggerito**, anche senza OpenClaw. Cerca:

- la stessa richiesta almeno tre volte di seguito, per esempio «fai il riepilogo dei ticket di assistenza aperti» ogni lunedì;
- un’email che invii regolarmente, come un rapporto settimanale al tuo team;
- newsletter e aggiornamenti che arrivano ogni settimana;
- un canale Slack molto attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una alla volta sempre alla stessa persona, come quelle della scuola o delle attività extrascolastiche che inoltri al partner: un riepilogo settimanale evita di doverle inoltrare;
- la stessa richiesta a cui rispondi regolarmente, per esempio un’approvazione mensile per la stessa persona.

Ogni suggerimento spiega cosa ha notato, per esempio «Richiesta 4 volte di seguito» o «Hai inoltrato 6 email a Sam in 3 settimane», ed è già stato eseguito una volta, così puoi vedere un risultato reale. Potrebbe trattarsi del riepilogo di un team, di un briefing prima della riunione settimanale, di un riepilogo dell’assistenza o dello sviluppo, di un aggiornamento sui tuoi numeri o di un riepilogo delle newsletter che ricevi.

Vengono proposte solo attività specifiche per te e chiaramente utili: un riepilogo di notizie riguarda solo le tue newsletter, mai notizie generiche. Se non trova nulla di adatto, non viene proposto alcun suggerimento.

La ricerca avviene al massimo una volta al giorno e viene proposto al massimo un nuovo suggerimento a settimana, senza notifiche. **No, grazie** impedisce che il suggerimento venga riproposto. Gli inoltri e le risposte restano nell’account da cui sono stati inviati, quindi il lavoro e l’ambito personale non vengono mescolati. Tutto rimane sulla tua Machine. Se completi regolarmente un’attività, ti viene proposta come attività ricorrente.

## Routine e attività ricorrenti

Dipende da chi svolge il lavoro ogni volta. Se lo fai tu, un’[attività ricorrente](recurring.md) te la ripropone. Se lo fa la tua Machine, usa una routine, anche quando devi comunque approvare la bozza. Se lo chiedi in una chat, la scelta viene fatta automaticamente. Usa un’attività ricorrente per «paga l’affitto il primo del mese» e una routine per «ogni venerdì, dimmi quali trattative si sono fermate».
