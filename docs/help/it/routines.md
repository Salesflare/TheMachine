---
title: Routine
area: cards
summary: Attività che la tua Machine svolge da sola a intervalli regolari, come un riepilogo del lunedì delle trattative aperte. Si limita a leggere.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, machine/routines/routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 43aa386c76410362
---
## Crearne una

Apri **Routine** nella barra laterale e descrivi in una riga cosa deve fare e quando: «ogni lunedì alle 9, riepiloga le mie trattative aperte» oppure «ogni mattina nei giorni feriali, elenca le email a cui devo ancora rispondere». Poi tocca **Aggiungi**.

Se non indichi un orario, viene eseguita alle 8:00. L’orario segue quello della tua Machine. La prima esecuzione le assegna un nome breve.

**Aggiungi** esegue prima una prova, così puoi vedere il risultato prima di conservarla. Non viene inviato né salvato nulla. Poi **Aggiungi** la mantiene attiva secondo la frequenza scelta, **Cambia** prova altre parole o un nuovo nome e **Annulla** la elimina.

## Chiederne una in una chat

Nella chat di un’attività, nella chat con The Machine o in [Talk](talk-live.md), basta chiedere: «possiamo ripeterlo ogni settimana?», «tienilo d’occhio», «fallo ogni primo lunedì fino al 15 giugno». Si attiva subito, senza una prova, e la chat mostra il nome, la frequenza e il prossimo orario, con **Apri** e **Cambia**.

Una routine richiesta per un’attività si basa su di essa: a ogni esecuzione legge il risultato dell’attività e a chi hai già scritto, così nessuno riceve due volte lo stesso messaggio. L’attività mostra «Si ripete ogni mercoledì», anche dopo essere stata completata. Tocca la dicitura per aprire la routine.

Quando un’esecuzione deve preparare dei messaggi, fino a tre vengono raccolti in un’unica attività, pronta da leggere e **Invia**. Non viene inviato nulla automaticamente. Se il risultato non contiene messaggi, ricevi una notifica. Se non ci sono novità, la routine non ti avvisa.

Puoi chiedere informazioni sulle routine allo stesso modo: «cosa fai per me ogni settimana?», «spostala alle 9», «mettila in pausa», «eseguila ora», «smetti di ripeterla». Quando una risposta dice che qualcosa è programmato, è così: prima che tu la veda, The Machine controlla la risposta rispetto alle tue routine.

## Quando succede qualcosa

Una routine può essere eseguita anche quando arriva un messaggio. Inizia con «ogni volta che», poi descrivi cosa succede, aggiungi una virgola e indica cosa fare: «ogni volta che un cliente segnala un bug, controlla se ci sono segnalazioni simili su GitHub e prepara un messaggio di risposta». Puoi aggiungere una condizione con «solo se»: «ogni volta che arriva una fattura, solo se supera 1.000, aggiungila al mio foglio».

La prova è una **Verifica con la cronologia**: elenca i messaggi degli ultimi 14 giorni che avrebbero attivato la routine, senza eseguire nulla. Se la posta in arrivo è molto attiva, controlla gli ultimi centinaia di messaggi e indica fino a che punto è arrivata. Se i tuoi messaggi iniziano più tardi, per esempio perché hai appena collegato una casella di posta, indica da dove iniziano. **Verifica con la cronologia** sulla scheda ripete il controllo. La scheda mostra **Quando** e cosa succede al posto della frequenza.

Con **Provala sull’ultima**, la routine viene eseguita davvero sul messaggio più recente trovato e mostra il risultato, indicando cosa ha letto e cosa ha tralasciato. Non invia né salva nulla. **Provalo sul prossimo** usa un altro messaggio.

Per eseguire una skill in questo modo, seleziona **Esegui quando…** sulla skill in Apprendimento > Skills. La scheda della routine mostra il nome della skill.

La routine controlla email e chat, a meno che tu non indichi un servizio («su Slack», «via email») o una riunione («un invito a una riunione»). Indica un indirizzo o un dominio («chiunque abbia un indirizzo acme.com») per controllare solo quei mittenti. Indica un’azienda, Lavoro o Personale per limitare la ricerca a quell’area.

Controlla solo i messaggi arrivati dopo che l’hai aggiunta o ripresa. Non viene mai eseguita sulla cronologia importata, sui messaggi iniziali di un account appena collegato, sui tuoi messaggi o su contenuti creati da The Machine, come una bozza di una routine.

Ogni esecuzione resta nell’area dei messaggi che l’hanno attivata: legge solo i messaggi di quell’area e usa solo ciò che The Machine ha imparato lì. Le bozze restano in attesa in un’attività, come per qualsiasi altra routine.

Prima vengono eseguiti controlli semplici: il tipo di messaggio, il mittente e l’area. Solo quando le tue parole richiedono una valutazione, per esempio «segnala un bug», un piccolo modello di IA legge i nuovi messaggi, in gruppi e con un limite giornaliero, per contenere i costi.

I messaggi di una conversazione avviano una sola esecuzione. Una conversazione che ne ha avviata una non ne avvia un’altra per 12 ore. Un messaggio diretto su Slack conta come una conversazione, mentre un canale viene suddiviso in base ai thread. Una nuova risposta del cliente in una conversazione su Intercom conta come un nuovo messaggio, e il piccolo modello legge quella risposta.

Se un’esecuzione è ancora in attesa, include i nuovi messaggi della stessa conversazione. Quando arrivano messaggi da più conversazioni contemporaneamente, ognuna avvia una propria esecuzione, una dopo l’altra.

La scheda indica quante esecuzioni può avviare al giorno: fino a 50, a meno che tu non scelga un altro numero. **Cambia quando** offre l’opzione Esecuzioni al giorno: 20, 50, 100 o Nessun limite. Esaurite le esecuzioni giornaliere, la scheda mostra In pausa per oggi e conta i messaggi esclusi. Aumentando il limite, la routine riparte subito.

Anche con Nessun limite, restano validi il limite giornaliero di messaggi controllati dal piccolo modello, il budget di utilizzo e il budget giornaliero di ogni routine: una volta esaurito quest’ultimo, la routine viene messa in pausa fino al giorno successivo.

**Cambia quando** permette di passare da una frequenza a una regola «ogni volta che…», o viceversa. **Metti in pausa** interrompe il controllo; dopo **Riprendi**, la routine riparte dai messaggi in arrivo.

## Modelli

In fondo alla sezione Routine, **Aggiungi** sotto **Modelli** attiva una routine preimpostata. Viene eseguita subito una volta, poi ogni mattina alle 7:30 (Pulizia spam ogni ora, Occasioni di seconda mano ogni 3 ore, Unire i puntini, Cos’è cambiato? e Scoperte una volta alla settimana, Abbonamenti e prove una volta al mese). La scheda mostra le sue istruzioni, come per qualsiasi routine, e **Modifica** permette di cambiarle o di rinominarla.

Se hai collegato GitHub o Stripe, l’elenco inizia con un esempio di routine che si attiva quando succede qualcosa:

- «Ogni volta che un controllo non riesce su main in GitHub, dimmi cosa si è rotto e perché»
- «Ogni volta che un pagamento Stripe non va a buon fine, prepara un’email gentile per il cliente»

**Aggiungi** mostra prima la verifica con la cronologia. Toccando **Aggiungi** anche lì, la routine viene attivata. Il risultato appare sulla scheda e in una notifica; un’eventuale bozza resta in attesa in un’attività. L’esempio scompare quando una tua routine viene eseguita su quel servizio.

Quando arrivano molte newsletter e Pulizia newsletter è disattivata (almeno 25 in una settimana, da almeno 5 mittenti), sopra le attività compare una riga che indica quante ne sono arrivate e cosa farebbe la routine, con **Attiva** e **No, grazie**.

Pulizia spam viene proposta allo stesso modo quando in una settimana hai spostato manualmente nello spam almeno 5 email. **Attiva** la aggiunge come fa **Aggiungi** qui. Se tocchi **No, grazie**, non viene più proposta. I modelli che avevi già usato non vengono mai riproposti.

**Pulizia newsletter** crea un’attività per ogni area, Lavoro e Personale, con le newsletter dell’ultimo giorno. Per ognuna puoi scegliere **Tieni** o **Disiscriviti**. La disiscrizione usa il link diretto presente nella mailing list oppure invia un’email di disiscrizione dal tuo indirizzo, se l’invio è attivo. Altrimenti, The Machine si disiscrive dalla pagina della mailing list usando il proprio browser. Se la pagina richiede l’accesso, un CAPTCHA o una scelta, dovrai occupartene tu: la riga ne spiega il motivo e mostra **Apri la pagina di disiscrizione**.

Se vuoi solo evitare che una mailing list generi attività, ma continuare a riceverne le email, scrivi «Da questa lista non serve creare attività» nella chat di una di quelle email.

Ricevute, ordini e avvisi di pagamento vengono esclusi. Le email ricevute tramite un indirizzo di gruppo, per esempio un Google Group, vengono elencate sotto il nome di chi le ha scritte. Non ti viene mai rimossa l’iscrizione al gruppo. Se il mittente non offre un modo per disiscriversi, la riga mostra **Disiscriviti a mano**.

**Pulizia spam** crea un’attività per ogni area con le email di mittenti sconosciuti che sembrano spam. Per ognuna puoi scegliere **Spam** o **Non è spam**. Outlook sposta lo spam in Posta indesiderata, mentre Gmail lo contrassegna come spam. Il controllo avviene ogni ora, quindi di solito lo spam viene individuato prima che tu lo veda. Le nuove email di spam vengono aggiunte alla stessa attività finché è aperta.

Se Gmail è collegato in sola lettura, come su una Machine ospitata, non è possibile spostare le email nello spam. In quel caso, **Spam** mostra un link per contrassegnare l’email in Gmail e The Machine ricorda il mittente come spam. Se non hai collegato un account email, al posto di **Aggiungi** il modello mostra **Collega la posta**.

Un mittente è sconosciuto se non gli hai mai scritto. «Re:» conta come conversazione solo in un thread a cui hai partecipato. Le email ricevute tramite un indirizzo di gruppo, per esempio un Google Group, vengono attribuite a chi le ha scritte, non al gruppo.

Non ti viene chiesto di nuovo cosa fare con un mittente per cui hai scelto **Non è spam** in quella casella di posta. Se un mittente che avevi contrassegnato come spam, nell’attività o nella posta, riesce di nuovo a raggiungere quella casella, la sua email appare nell’attività successiva come **Già segnato come spam**, con **Spam** già selezionato. Basta un tocco per confermare.

**Spam** sposta solo quell’email, non il resto della conversazione. Le email provenienti da un gruppo o da una mailing list vengono valutate da zero ogni volta. Le email che hai spostato personalmente nello spam aiutano anche a individuare messaggi simili.

Non cambia nulla finché non confermi nell’attività o non dici di sì in [Talk](talk-live.md). Tocca il mittente per leggere prima l’email: resterà non letta e non cambierà nulla. Puoi leggere una newsletter mentre carica le immagini. Da Pulizia spam le immagini sul web non vengono caricate, così il mittente non può sapere che l’hai aperta.

Non ti viene più chiesto cosa fare con i mittenti su cui hai già deciso. Se in un giorno non arrivano newsletter o spam, non viene creata un’attività. Queste attività non inviano mai notifiche.

Quando hai deciso cosa fare per ogni mittente, l’attività indica che è stata completata e mostra **Segna come completata**.

**Riepilogo giornaliero** seleziona una volta al giorno le poche newsletter che vale la pena leggere e le raccoglie in un’unica attività. Per ognuna spiega in una riga perché può interessarti. Tocca una newsletter per leggere l’email oppure usa **Apri nella tua posta**. Include solo newsletter, mai email di persone, ricevute o mittenti da cui ti sei disiscritto, e mai email che hai già letto. Se non trova nulla di interessante, non crea un’attività.

La routine impara cosa ti interessa da ciò che apri, aggiungi ai preferiti o archivi senza leggere, e dai pulsanti **Altri così** e **Meno così** su ogni elemento. Gli argomenti selezionati sono indicati nella scheda della routine, sotto **Più su** e **Meno su**. Puoi rimuoverne uno con × o aggiungerne di tuoi. Quelli tratteggiati sono stati appresi automaticamente. Un nuovo riepilogo sostituisce quello ancora aperto e non invia mai notifiche.

Legge solo il mittente, l’oggetto e l’inizio di ogni nuova newsletter, poi pone alla tua IA una breve domanda al giorno, entro un limite, per contenere i costi. **Cambia quando** imposta l’orario. Quando modifichi le istruzioni, la routine viene eseguita come qualsiasi altra, seguendo le tue indicazioni.

**Compleanni** crea un’attività per ogni persona vicina a te che compie gli anni oggi: persone a cui scrivi tu, come amici, familiari e contatti abituali. Per ognuna prepara un breve messaggio nel canale che usi di solito per parlarle, per esempio la chat WhatsApp o il thread email, nella sua lingua. Il messaggio viene inviato solo quando lo invii tu. Se non ci sono compleanni, non viene creata un’attività.

I compleanni provengono dai tuoi calendari (gli eventi compleanno di Google e il calendario Compleanni, controllati ogni mattina anche se non sono sincronizzati, e il calendario Compleanni di Outlook), dai tuoi contatti Google su una Machine ospitata in proprio e da un campo data chiamato Birthday su una persona nel Graph. Se nessuna di queste fonti contiene ancora un compleanno, il risultato mostra **Nessuna informazione sui compleanni** e spiega come aggiungerne.

**Importa i compleanni da Facebook**: dopo aver attivato Compleanni, un’attività propone di leggere la pagina dei compleanni di Facebook. Tocca **Importa** e The Machine apre Facebook nel proprio browser, scorre la pagina finché non sono caricati tutti i mesi e legge il nome e il compleanno di ogni amico. Indica quanti ne ha trovati e quali corrispondono a persone nel tuo Graph in base a nome e cognome. I nomi associati a più persone vengono ignorati e mostrati nell’elenco.

Solo **Salva** li aggiunge alla pagina di ogni persona: il compleanno e la foto del profilo Facebook, se la persona non ha ancora una foto. I compleanni e le foto che hai già aggiunto restano invariati e una foto già presente non viene mai sostituita. Non viene scritto nulla su Facebook.

La pagina non viene riletta automaticamente: per farlo, tocca **Importa di nuovo** nell’attività. Devi aver effettuato l’accesso a Facebook nel browser. Se non hai effettuato l’accesso, tocca **Accedi a Facebook** nell’attività e accedi. Una volta effettuato l’accesso, la pagina viene letta automaticamente. The Machine non accede mai al tuo posto.

Gli amici che non sono presenti nel Graph vengono conteggiati e ne vengono mostrati alcuni nomi. **Aggiungi … come contatti personali** li aggiunge tutti insieme, anche dopo aver toccato Salva: ognuno con nome e compleanno, mai condiviso con un Fleet di lavoro. Un nome già presente nel Graph o appartenuto a qualcuno che hai eliminato definitivamente viene ignorato. I promemoria dei compleanni arrivano comunque solo per le persone a cui scrivi.

**Annulla** nell’attività rimuove esattamente le persone appena aggiunte, anche dopo aver toccato **Importa di nuovo**.

**Abbonamenti e prove** esamina una volta al mese le ricevute, le fatture e gli avvisi di rinnovo e raccoglie i tuoi abbonamenti in un’unica attività: il costo di ognuno, la prossima data di addebito e un avviso quando finisce una prova o aumenta il prezzo. Elenca solo quelli di cui è sicura. Se non trova nulla, non crea un’attività.

Per ciascuno, scegli **Tieni** o **Disdici**. Non ti verrà chiesto di nuovo di un abbonamento che hai scelto di tenere, a meno che il prezzo non cambi. **Disdici** mostra la pagina per disdire oppure prepara una bozza per chiedere la disdetta. L’email viene inviata solo quando la invii tu. Tra un controllo e l’altro, la routine controlla ogni giorno e crea un’attività quando una prova o un rinnovo verrà addebitato entro 7 giorni.

Per completare l’operazione sul sito, per esempio passando a un piano gratuito, chiedi nella chat dell’attività. La richiesta vale come autorizzazione: The Machine procede dal proprio browser e ogni operazione che va oltre quanto hai chiesto resta in attesa della tua conferma. Vedi [Fallo](do-it.md).

**Restare in contatto** ti ricorda ogni tanto di farti sentire da una persona a cui tieni, solo quando c’è un motivo concreto. Nella scheda scegli chi includere da un breve elenco di persone con cui ti scrivi direttamente da mesi, in entrambe le direzioni, oppure tocca **Qualcun altro** per cercare per nome o indirizzo nel Graph. Invio aggiunge il primo risultato e Esc chiude. I contatti di lavoro e i colleghi non compaiono. Per rimuovere una persona, tocca ×.

Ricevi un promemoria solo quando è passato molto più tempo del solito dall’ultima conversazione e c’è qualcosa di preciso di cui parlare: notizie che ha condiviso, anche nel riepilogo sulla sua pagina, una promessa ancora in sospeso o un messaggio a cui non hai mai risposto.

Se una notizia riguarda una data futura, per esempio un trasloco il mese prossimo, la routine la ricontrolla appena dopo quella data, insieme ai messaggi più recenti. Crea un’unica attività con il motivo e un breve messaggio nella chat che usi di solito con quella persona, nella sua lingua. Il messaggio viene inviato solo quando lo invii tu. Se non c’è nulla da dire, non viene creata un’attività.

Invia al massimo due promemoria a settimana, uno per persona al mese, e nessuno a chi hai sentito di recente. **Non serve** su un promemoria fa aspettare più a lungo prima di ricontattare quella persona. Ogni volta, l’attesa aumenta.

Non invia mai notifiche e resta in Personale: non viene mai condivisa con un Fleet di lavoro, non si basa mai sul lavoro (contenuti ricevuti nei tuoi account di lavoro, promesse o fatti sul lavoro) e, se possibile, prepara le bozze in una conversazione fuori dal lavoro.

**Occasioni di seconda mano** controlla le ricerche su siti di articoli usati, come Marktplaats, Vinted, eBay o Facebook Marketplace. Cerca sul sito con i filtri che preferisci, copia l’indirizzo dei risultati e incollalo dopo aver toccato **Aggiungi**. Se vuoi, aggiungi filtri con parole tue, per esempio «meno di 300, entro 30 km, senza “da riparare”». Ogni ricerca è una routine a sé, quindi devi aggiungerla di nuovo per la successiva.

Ogni 3 ore, apre la ricerca nel browser di The Machine e cerca annunci che non ha ancora visto. Prezzo, distanza e parole escluse vengono controllati per primi, con codice semplice.

Ogni nuovo annuncio che supera i filtri viene aperto e la tua IA ne valuta le condizioni in base alla foto e alla descrizione, e il venditore in base alle recensioni, alla valutazione e all’età dell’account. I risultati migliori vengono raccolti in un’unica attività, ognuno con foto, titolo, prezzo e un breve giudizio. Tocca un annuncio per aprirlo nel browser di The Machine.

Finché l’attività è aperta, i nuovi risultati vengono aggiunti in cima, il conteggio aumenta e ricevi un’altra notifica, perché le buone occasioni finiscono in fretta. Quando la contrassegni come completata, la prossima occasione crea una nuova attività. Un’esecuzione senza risultati interessanti non cambia nulla.

La routine limita i controlli per contenere i costi: legge la ricerca una volta per esecuzione, apre al massimo 6 annunci per esecuzione con una pausa tra uno e l’altro e controlla al massimo 40 annunci al giorno per tutte le tue ricerche. Ogni controllo consiste in una breve domanda alla tua IA con una foto. La prima esecuzione controlla gli annunci più recenti e segna gli altri come già visti, così quelle successive mostrano solo le novità.

Se il sito ti chiede di accedere, mostra un controllo anti-robot o impedisce la lettura, un’attività te lo segnala con **Apri** per visualizzare il sito nel browser di The Machine. Accedi o completa il controllo tu stesso. La lettura riprenderà alla prossima esecuzione. The Machine non accede mai né supera controlli al posto tuo, e non contatta, non fa offerte né acquista dagli inserzionisti.

**Modifica ricerca** nella scheda della routine permette di inserire un nuovo indirizzo o nuovi filtri, mentre **Cambia quando** imposta un’altra frequenza, per esempio «ogni 6 ore».

**Riordini** legge le conferme d’ordine dei negozi online nella tua posta e individua gli acquisti ricorrenti, come caffè, cibo per animali o vitamine. Quando è probabile che sia arrivato il momento di riordinare, crea un’attività con il prodotto, il negozio, l’ultimo prezzo e la data dell’ultimo acquisto.

**Completa l’acquisto in negozio** apre [il pagamento del negozio](shop.md) con lo stesso prodotto e la stessa quantità, se The Machine riesce a verificare che si tratti del prodotto giusto. Altrimenti apre la pagina del prodotto. Controlla l’ordine e paga sul sito del negozio. The Machine non acquista mai nulla al posto tuo.

La routine richiede almeno tre ordini dello stesso prodotto a intervalli regolari, quindi un acquisto singolo o un intervallo insolito non genera un’attività. Per ora legge le email dei negozi che usano Shopify. A ogni esecuzione, la tua IA esamina solo le nuove email d’ordine di quei negozi con una breve domanda. Queste attività non inviano mai notifiche e un nuovo ordine dello stesso prodotto chiude quella ancora aperta.

**Unire i puntini** confronta ogni settimana i thread recenti per trovare situazioni di lavoro che emergono solo mettendo insieme conversazioni separate. Per esempio, tre clienti segnalano lo stesso bug e in un altro thread c’è la soluzione, oppure una data in famiglia si sovrappone a una prenotazione.

Crea al massimo quattro attività a settimana. Ognuna include i messaggi collegati e una bozza o un piano già pronto. Lavoro e Personale non vengono mai mescolati. Un collegamento poco chiaro, una data già passata o un argomento già trattato in un’attività non genera un’attività. I thread già collegati non vengono ricollegati. Se non trova nulla di chiaro, mostra **Niente di nuovo**.

Legge ogni thread una volta e lo rilegge solo quando arriva un nuovo messaggio, quindi ogni settimana pone alla tua IA poche brevi domande. **Esegui ora** avvia subito il controllo. **Provalo** in **Modifica** mostra cosa verrebbe creato, senza creare attività.

**Cos’è cambiato?** confronta ogni settimana i nuovi messaggi con quelli precedenti, tra email e chat (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e altri), anche incrociando i canali: un messaggio WhatsApp può cambiare il significato di un’email di mesi prima. Lavoro e Personale non vengono mai confrontati. La funzione non è ancora disponibile per tutti: appare in Modelli solo sulle Machine per cui è stata attivata.

Una funzionalità che hai lanciato potrebbe risolvere l’obiezione di un acquirente, una raccomandazione potrebbe rispondere a una nuova esigenza o una decisione che avevi motivato potrebbe basarsi su un presupposto che non vale più.

Un’attività spiega in modo chiaro cosa è cambiato e rispetto a cosa, per esempio «Acme dice che l’esportazione è disponibile, ma nella sua email di marzo diceva che mancava» oppure «il tuo messaggio WhatsApp di marzo». Include entrambi i messaggi e una bozza o un confronto.

Non viene inviato nulla automaticamente. Promemoria, anniversari, newsletter e notizie senza cambiamenti non creano attività. **Non serve** esclude quel thread precedente, anche se arriva un altro aggiornamento. La routine esamina un campione e crea al massimo quattro attività a settimana, quindi potrebbe non trovare alcune corrispondenze. **Ferma** interrompe i controlli.

**Scoperte** cerca sul web una volta alla settimana opportunità che potrebbero influire su quello che fai: un finanziamento o una scadenza adatti al tuo lavoro, una norma che riguarda un progetto o uno strumento migliore per un problema nelle tue attività. Tiene conto dei tuoi progetti, delle attività rimaste aperte per giorni, di ciò che ha imparato su di te e degli interessi del tuo riepilogo. È normale che non trovi nulla: in quel caso non crea un’attività.

Lavoro e Personale vengono esaminati separatamente. Ogni risultato crea un’attività discreta nella rispettiva area, con una breve spiegazione e link alle fonti. Non cerca mai la stessa cosa due volte in una settimana né ti mostra due volte la stessa pagina. **Non serve**, con un motivo, aiuta a orientare la ricerca e due elementi sullo stesso argomento la interrompono. **Fallo** su un risultato si limita a leggere e preparare una bozza: per registrarti o inviare qualcosa, aspetta la tua autorizzazione.

Le ricerche inviano solo parole semplici in inglese, parole tratte dagli argomenti del riepilogo e l’anno in corso o quello successivo, per esempio «small software firm innovation grant». Tutte le altre parole vengono escluse, inclusi nomi di persone, aziende, progetti e luoghi, domini email, numeri e indirizzi. Le parole che modifichi orientano la ricerca, ma la routine continua a usare il proprio codice e non cambiano mai ciò che può inviare durante una ricerca.

Le ricerche usano il servizio di ricerca sul web già configurato sulla tua Machine. Ogni esecuzione ha un limite di ricerche e di utilizzo dell’IA e si interrompe quando lo raggiunge.

Finché la routine di un modello mantiene le istruzioni originali, viene eseguita con il proprio codice e non usa il tuo piano IA. Pulizia spam, per esempio, elenca prima in codice le nuove email di mittenti sconosciuti e pone alla tua IA una breve domanda solo se ne trova. Restare in contatto pone domande solo sulle una o due persone che ha selezionato. Se cambi il nome, le istruzioni non cambiano. Quando modifichi le istruzioni, la routine viene eseguita come qualsiasi altra, seguendo le tue indicazioni.

Pulizia newsletter e Pulizia spam continuano a creare un’unica attività con una scelta per ogni email. Una routine Compleanni modificata mostra il risultato e al massimo una bozza, non un’attività per persona. **Torna al modello** in **Modifica** ripristina le istruzioni originali.

## Cosa fa una routine

All’orario stabilito, la tua Machine legge ciò che le serve, per esempio messaggi, riunioni e Graph, e mostra il risultato nella pagina Routine. Ogni risultato indica **Pronta**, **Niente di nuovo** con il motivo o **Non ha funzionato** con il motivo. Un’esecuzione che termina senza un risultato conta come non riuscita, mai come completata.

Le routine si limitano a leggere: messaggi, pagine web, GitHub e siti come X nel browser. Non inviano messaggi, non rispondono, non pubblicano né modificano nulla. Aprono pagine trovate in ciò che hanno letto o in una ricerca, indirizzi di pagine semplici e siti noti, mai un indirizzo creato per includere ciò che hanno letto. Solo un modello può modificare le email, e solo dopo che hai confermato nell’attività.

Quando il compito di una routine termina con un post o un messaggio, la routine arriva fino a quel passaggio e mostra la bozza, per esempio **Post da pubblicare su X:**. Dopo un’esecuzione reale, la bozza diventa un’attività da approvare; una prova la mostra soltanto.

Il nome indica l’argomento e la destinazione. **Dalla tua routine**, sotto il nome, apre la routine. Il pulsante indica il passaggio da svolgere, per esempio **Prepara il post**: prepara il contenuto, ma non pubblica nulla. Puoi pubblicarlo dal risultato. Se The Machine non può farlo al posto tuo, il pulsante nel risultato apre la pagina da cui puoi pubblicarlo.

L’attività viene creata nell’area dell’account da cui verrà inviata, per esempio Lavoro per l’account X della tua azienda, quindi non ti verrà chiesto di spostarla.

Un’esecuzione può seguire le tue [skill](skills.md) attive, selezionate in base al compito della routine: legge per intero solo quelle pertinenti. Il risultato le elenca sotto **Usate:**. Una skill non può mai far inviare o modificare qualcosa a una routine.

Le tue routine si trovano sotto **Le tue routine**, dopo gli eventuali suggerimenti. I risultati lunghi vengono abbreviati in un’anteprima. **Mostra altro** o un tocco sull’anteprima apre il risultato completo.

Ogni esecuzione conosce il risultato precedente e può indicare cosa è cambiato da allora.

Dopo un’esecuzione riuscita, la tua Machine può scriversi una procedura per le letture ripetitive, per esempio quali email o modifiche di GitHub controllare. Nelle esecuzioni successive, legge prima quei dati usando codice semplice. L’IA si limita a selezionare quelli importanti e a scrivere il risultato, usando meno token. La procedura si limita a leggere; se smette di funzionare, la routine legge da sola e la corregge. La trovi sotto **Avanzate: passaggi di script** nel menu ⋯.

## Giorni persi

Se la tua Machine era spenta o occupata, le esecuzioni saltate non si accumulano: viene eseguita una sola volta la più recente. Ogni data viene eseguita una sola volta, anche dopo un riavvio.

La routine parte di solito entro un minuto dall’orario previsto. Se due routine devono partire nello stesso momento, vengono eseguite una dopo l’altra. Come tutti i processi in background, aspettano quando il tuo piano IA ha poco utilizzo disponibile.

Su un computer di piccole dimensioni con OpenClaw, una routine può aspettare fino a mezz’ora che termini il controllo dei messaggi.

**Esegui ora** la avvia subito, prima delle esecuzioni programmate. Quando è pronto, il risultato compare sulla scheda. Se un’esecuzione si blocca o non può iniziare quel giorno, viene segnata come non riuscita e la volta successiva ci riprova.

Se un’esecuzione viene interrotta da un riavvio, dalla perdita di connessione o da un servizio IA troppo occupato, la tua Machine ci riprova lo stesso giorno, dopo 1, 10, 30 e 120 minuti, e al raggiungimento del limite del tuo piano IA, appena si libera spazio. La scheda indica quando riproverà. Conta sempre come l’unica esecuzione di quel giorno, quindi non riceverai due risultati. Non vuoi aspettare? Tocca **Esegui ora**.

Se l’esecuzione continua a non riuscire o il giorno è finito, la scheda ne indica il motivo. **Esegui ora** la esegue un’altra volta. Per una routine attivata da un evento, tocca **Esegui di nuovo**.

## Modificarla o interromperla

Queste opzioni si trovano nel menu ⋯ della routine. **Modifica** permette di cambiare il nome e cosa fa; la frequenza e i risultati precedenti restano invariati. **Cambia quando** permette di impostare una nuova frequenza con parole tue, per esempio «ogni giorno feriale alle 8». Entrambe le opzioni mostrano **Salva** e **Annulla**. Su computer, puoi annullare anche premendo Esc o facendo clic fuori dalla finestra.

In **Modifica**, **Provalo** esegue una volta le nuove istruzioni e mostra il risultato. La routine resta invariata finché non tocchi **Salva**.

**Metti in pausa** interrompe le esecuzioni fino a quando non tocchi **Riprendi** sulla scheda. Le routine in pausa si trovano sotto le tue routine, nella sezione **In pausa**. Ciò che non è stato eseguito durante la pausa non viene recuperato. **Ferma** interrompe definitivamente una routine.

Puoi avere fino a 20 routine, comprese quelle in pausa. Fermane una per aggiungerne un’altra.

Se tocchi **Chiedi modifiche** nell’attività di una routine o scrivi nella chat di una routine e il suggerimento vale per tutte le esecuzioni, per esempio «non usare mai emoji», l’attività propone **Cambia anche la routine**. L’opzione appare nell’attività e nella chat, sotto la risposta. Mostra le modifiche alle istruzioni della routine, che cambiano solo quando tocchi **Cambiala**. **Lasciala così** mantiene le istruzioni attuali. Se la correzione riguarda solo quella bozza, non viene mostrata alcuna proposta.

## Avanzate: passaggi di script

Non serve uno script: descrivi con parole tue cosa deve fare una routine e la tua Machine si occupa del resto.

Per gli utenti esperti, una routine può anche eseguire i tuoi comandi sulla tua Machine. Seleziona **Avanzate: passaggi di script** nel menu ⋯. **Modifica** mostra i passaggi solo se la routine ne contiene già. **Recupera dati** esegue prima un comando, nella sua cartella (o nella cartella Inizio, se non ne indichi una) e per il numero di secondi specificato. Il risultato stampato viene passato all’esecuzione. Se non aggiungi istruzioni, il risultato stampato diventa il risultato della routine.

Dopo due esecuzioni non riuscite per lo stesso motivo, la tua Machine controlla se una skill è disattivata, se un comando o una cartella manca o non è accessibile, oppure se manca una pagina di ricerca. Se trova un problema, te lo segnala una volta e aspetta. Apri la routine per correggerlo. Le esecuzioni automatiche riprendono quando la configurazione torna a funzionare. Una routine che hai messo in pausa resta in pausa.

Interruzioni temporanee, limiti di utilizzo, timeout del browser e **Niente di nuovo** non mettono in pausa una routine. **Provalo** non conta tra le due esecuzioni non riuscite.

**Verifica** riceve il risultato al termine dell’esecuzione. Se termina con un errore, la routine mostra **Non ha funzionato** e il messaggio restituito dal controllo. Anche un errore nel comando Recupera dati viene mostrato allo stesso modo.

Un comando è una sola riga, eseguita senza shell: non puoi usare pipe o variabili. Gli script sono tuoi e si configurano solo nella tua dashboard. Le prove e **Provalo** eseguono anche Recupera dati e te lo segnalano, ma continuano a non inviare né conservare nulla. Una routine non invia mai nulla, quindi un passaggio di script dovrebbe solo leggere.

## Dai job di OpenClaw

Se in precedenza hai creato job programmati in OpenClaw, la tua Machine li legge senza modificarli e propone come routine quelli compatibili, sotto **Suggerito**. Ognuno è stato eseguito una volta, quindi puoi vedere un risultato reale.

Mantiene le correzioni che hai apportato al job ed esclude ciò che ha inviato o pubblicato. Se un job eseguiva uno script o leggeva dati raccolti da uno script, lo include come Recupera dati. **Aggiungi** lo trasforma in una routine. **No, grazie** fa sì che il job non venga più proposto. Un job che ti ricordava di fare qualcosa viene proposto come attività ricorrente nella sezione Attività.

Prima di aggiungere un suggerimento, **Modifica** e **Cambia quando** nel menu ⋯ permettono di modificarlo come qualsiasi routine. **Esegui di nuovo** lo avvia subito con le istruzioni attuali, così puoi vedere risultati più recenti, per esempio dopo un fine settimana tranquillo. Si limita a leggere, viene eseguito una volta per ogni tocco e il nuovo risultato sostituisce quello precedente.

Se in passato la chat di un’attività ha creato un job del genere, viene proposto anche sotto **Suggerito**, con un link all’attività. Toccando **Aggiungi**, il vecchio job viene disattivato nello stesso momento, così non viene eseguito due volte.

Puoi avere al massimo tre altri suggerimenti in attesa. Dopo una settimana di esecuzioni riuscite, la routine ti chiede **Disattivare il vecchio job di OpenClaw?**. Il job viene disattivato solo se tocchi **Disattiva** e puoi riattivarlo in OpenClaw. **Tienilo** lascia in esecuzione entrambi.

## In base a quello che fai

La tua Machine nota anche le attività che svolgi con regolarità e le propone come routine sotto **Suggerito**, anche senza OpenClaw. Cerca:

- la stessa richiesta almeno tre volte di seguito, per esempio «riepiloga i ticket di assistenza aperti» ogni lunedì;
- un’email che invii regolarmente, come un resoconto settimanale al tuo team;
- newsletter e email di aggiornamento che arrivano ogni settimana;
- un canale Slack molto attivo in cui altre persone scrivono ogni settimana;
- email che inoltri una alla volta sempre alla stessa persona, come quelle della scuola e delle attività extrascolastiche al tuo partner: un riepilogo settimanale evita di inoltrarle ogni volta;
- la stessa richiesta a cui rispondi regolarmente, per esempio un’approvazione mensile per la stessa persona.

Ogni suggerimento spiega cosa ha notato, per esempio «Richiesto 4 volte di seguito» o «Inoltrate 6 email a Sam in 3 settimane», ed è già stato eseguito una volta, così puoi vedere un risultato reale. Potrebbe trattarsi di un riepilogo del team, di un promemoria prima di una riunione settimanale, di un riepilogo dell’assistenza o dello sviluppo, di un aggiornamento sui tuoi numeri o di un riepilogo delle newsletter che ricevi.

Propone solo attività specifiche per te e chiaramente utili: un riepilogo di notizie basato solo sulle tue newsletter, mai uno generico. Se non trova nulla di adatto, non crea suggerimenti.

Controlla al massimo una volta al giorno e propone al massimo una nuova routine a settimana, senza notifiche. **No, grazie** non ripropone quel suggerimento. Gli inoltri e le risposte restano associati all’account da cui sono stati inviati, quindi Lavoro e Personale non si mescolano. Tutto resta sulla tua Machine. Un’attività che completi con regolarità viene proposta come attività ricorrente.

## Routine e attività ricorrenti

Dipende da chi svolge il lavoro ogni volta. Se lo fai tu, un’[attività ricorrente](recurring.md) ricompare. Se lo fa la tua Machine, è una routine, anche quando devi ancora approvare la bozza. Se lo chiedi in chat, la tua Machine sceglie l’opzione giusta. Usa un’attività ricorrente per «paga l’affitto il primo del mese» e una routine per «ogni venerdì, dimmi quali trattative sono ferme».
