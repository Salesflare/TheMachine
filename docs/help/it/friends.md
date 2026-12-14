---
title: Amici e Network
area: fleet
summary: Aggiungi amici tramite nome utente, trova persone che conosci e che hanno una Machine e abbina una Machine sul tuo computer.
covers: friends
code: friends.py, network.py, meet.py, meet_app.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: 3bc4e8662c75de25
---
## Amici

Aggiungi qualcuno usando il suo nome utente esatto, nella scheda **Fleet**, sotto Amici. Gli amici possono chiedere chi conosce una persona, ricevere informazioni utili per le riunioni e presentazioni, e vedere quando sei occupato (solo gli orari, mai i dettagli). I giorni che il calendario non indica risultano sconosciuti, mai liberi. Puoi rimuovere o bloccare un amico in qualsiasi momento.

## Trova persone che conosci

In **Fleet**, sotto **Network**:

- «Controlla quali dei miei contatti hanno una Machine» suggerisce persone che conosci.
- «Consenti a chi ha la mia email di trovarmi» permette alle altre persone di trovarti.

Entrambe le opzioni sono attive per impostazione predefinita e disattivate al livello di sicurezza Prudente. Puoi disattivare una delle due in qualsiasi momento; la tua scelta viene salvata. Le persone possono trovarti tramite l'email che usi per accedere (sempre attiva) e gli indirizzi collegati, ciascuno con un proprio interruttore sotto **Trovabile da**. Gli indirizzi condivisi, come info@, restano disattivati finché non li attivi.

Quando attivi l'opzione, le persone che conosci compaiono subito come attività, così come quelle che si iscrivono in seguito. Per ognuna puoi scegliere **Amico** e **Famiglia** (**Collega** per un collega), **Non ora** o **Non suggerire mai** nel menu ⋯. Quando diventate amici, non ricevi più suggerimenti su quella persona. **Lascia il Network** ti rimuove dal Network.

Le persone che trova compaiono nell'elenco delle persone con lo stato **Ha una Machine**. La tua Machine controlla gli indirizzi nei tuoi messaggi e quelli che hai aggiunto al profilo di una persona con **Modifica**. Se qualcuno si è registrato con un altro indirizzo, aggiungilo al suo profilo. Nella pagina di una persona trovata, **Aggiungi come amico** invia la stessa richiesta di **Collega**. L'opzione **Aggiungi come famiglia** si trova nel menu ⋯.

Per chi non ha una Machine, compare **Invita su The Machine**. Si apre l'email che riceverà con la schermata **Inviare questa email?**. È la stessa email usata per qualsiasi attività e puoi modificarla. Non viene inviata finché non tocchi **Invia ora**. Chiudi la schermata e l'invito resta in sospeso come attività. Se non hai una casella da cui inviare email, puoi scegliere **Copia** o **Apri nella tua email**.

Sono inclusi anche i numeri di telefono: quelli nelle chat WhatsApp con persone a cui hai scritto o che hai incontrato, e quelli che hai aggiunto con **Modifica**. Il tuo numero WhatsApp collegato e quelli nella sezione Informazioni su di te ti rendono trovabile; ognuno ha un proprio interruttore sotto **Trovabile da**. Un numero permette di trovare una persona solo se anche quella persona ha cercato te oppure se siete amici, così nessuno può provare numeri a caso per scoprire chi ha una Machine.

## Pianificare con altre Machine

Quando qualcuno con una Machine scrive «vediamoci la prossima settimana», la tua Machine chiede alla sua quali orari hai liberi e ne trova uno che vada bene a entrambi, durante il tuo orario di lavoro. Ognuno riceve un'attività, ad esempio «Incontra Alex Example», con l'orario sotto. Tocca **Prenota**, **Altro orario** o **Non serve**. L'invito viene inviato solo dopo che entrambi avete toccato **Prenota**.

Vengono condivisi solo gli orari in cui sei libero o occupato, con crittografia end-to-end, per un massimo di 14 giorni e arrotondati ai 15 minuti. Gli eventi privati risultano occupati. Una Machine può fare una richiesta solo se vi siete scambiati email in entrambe le direzioni. Imposta questa opzione in **Cosa possono chiedere altre Machine alla mia**: **Libero/occupato per pianificare** oppure **Disattivata**, insieme alla durata della riunione, al margine e agli orari preferiti. Ogni richiesta compare in Attività, sotto Calendario.

Un orario risulta libero solo se lo indica il calendario. La tua Machine non propone orari se non hai collegato un calendario, se non è stato possibile leggerlo per un giorno o se l'orario è a più di 30 giorni. Gli eventi di tutto il giorno risultano occupati se contrassegnati come occupati, mentre quelli contrassegnati come liberi non lo sono mai. Un evento di tutto il giorno aggiunto da un'attività risulta libero, a meno che tu non sia in ferie o abbia già preso quei giorni: in quel caso, prima che tu lo aggiunga, viene indicato come «occupato».

Se l'altra persona non ha una Machine o non risponde, la bozza dell'email include un link che le permette di scegliere uno dei tuoi orari liberi. La sua scelta diventa un'attività con **Prenota**; non viene prenotato nulla finché non tocchi il pulsante.

Il link mostra solo gli orari liberi, secondo le stesse regole, e nessun'altra informazione su di te. Scade quando la riunione viene prenotata o dopo 14 giorni. Nell'email appare come «Scegli un orario». In fondo alla pagina compare la frase «La Machine di Alex ha trovato questi orari. Scopri la tua.», con il tuo nome. Puoi disattivarla con **Piè di pagina nei link di prenotazione**. Ogni link e ogni scelta compaiono in Attività.

## Una Machine sul tuo computer

Per entrare nel Network da una Machine che gestisci tu:

1. Nella dashboard della tua Machine, apri **Impostazioni** e premi **Unisciti al Network**.
2. Nella pagina che si apre, accedi (oppure crea un account) e conferma. La tua Machine rileva la modifica automaticamente, senza riavviarsi.

Se il Network smette di riconoscere una Machine che avevi già abbinato, apri **Fleet** e premi **Abbina di nuovo**. Accedi e conferma nella pagina che si apre.

Puoi anche usare il metodo con il codice: premi **Abbina una Machine gestita da te** nella pagina del tuo account su app.themachine.computer, poi esegui `assistant fleet-pair` con il codice sul tuo computer e riavvia. Il codice funziona una sola volta, per 15 minuti.

Puoi avere fino a 5 Machine per account. Puoi disconnetterle da lì.
