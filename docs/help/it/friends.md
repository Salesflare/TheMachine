---
title: Amici e Network
area: fleet
summary: Aggiungi amici con il loro nome utente esatto, trova persone che conosci e che hanno una Machine e abbina una Machine sul tuo computer.
covers: friends
code: machine/fleet/friends.py, machine/fleet/network.py, meet.py, meet_app.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: d4161294fb86b9e7
---
## Amici

Aggiungi una persona inserendo il suo nome utente esatto, nella scheda **Fleet**, sotto Amici. Gli amici possono chiedere chi conosce una certa persona, ricevere informazioni utili per gli incontri e presentazioni, e vedere quando hai impegni (solo gli orari, mai i dettagli). I giorni che non risultano nel calendario vengono indicati come sconosciuti, mai come liberi. Puoi rimuovere o bloccare un amico in qualsiasi momento.

## Trova le persone che conosci

In **Fleet**, sotto **Network**:

- «Controlla quali dei miei contatti hanno una Machine» ti suggerisce persone che conosci.
- «Permetti alle persone che hanno la mia email di trovarmi» permette loro di trovarti.

Entrambe le opzioni sono attive per impostazione predefinita e disattivate al livello di sicurezza Prudente. Puoi disattivarle in qualsiasi momento; la tua scelta viene salvata. Le persone possono trovarti tramite l’email con cui accedi (sempre attiva) e i tuoi indirizzi collegati, ognuno con un interruttore nella sezione **Trovabile da**. Gli indirizzi condivisi, come info@, restano disattivati finché non li attivi.

Quando attivi l’opzione, le persone che conosci compaiono subito come attività e, in seguito, man mano che si iscrivono. Per ognuna puoi scegliere **Amico** o **Famiglia** (**Collega** per un collega), **Non ora** o **Non suggerire mai** dal menu ⋯. Quando diventate amici, non ti viene più suggerita. **Lascia il Network** ti rimuove dal Network.

Le persone trovate hanno l’etichetta **Ha una Machine** nell’elenco Persone. Vengono controllati gli indirizzi presenti nei tuoi messaggi e quelli che hai aggiunto a una persona con **Modifica**. Se qualcuno si è iscritto con un altro indirizzo, aggiungilo alla sua scheda. Nella pagina di una persona trovata, **Aggiungi come amico** invia la stessa richiesta di Collega (**Aggiungi come famiglia** si trova nel menu ⋯).

Per chi non ha una Machine, compare **Invita su The Machine**. Si apre l’email che riceverà, nella schermata **Inviare questa email?**, la stessa usata per qualsiasi attività, che puoi modificare. L’email parte solo dopo aver premuto **Invia ora**. Se chiudi la schermata, l’invito resta in attesa come attività. Se non hai una casella da cui inviare email, puoi scegliere **Copia** o **Apri nella tua email**.

Valgono anche i numeri di telefono: quelli delle chat WhatsApp con le persone a cui hai scritto o che hai incontrato, e quelli che hai aggiunto con **Modifica**. Il tuo numero WhatsApp collegato e i numeri nella sezione Informazioni su di te ti rendono trovabile, ognuno con il proprio interruttore in **Trovabile da**. Un numero permette di trovare qualcuno solo se quella persona ti ha cercato a sua volta o se siete amici. Così nessuno può provare numeri a caso per scoprire chi ha una Machine.

## Pianificare con altre Machine

Quando una persona con una Machine scrive «vediamoci la prossima settimana», la tua Machine chiede alla sua quali orari sono liberi e ne trova uno adatto a entrambe, durante il tuo orario di lavoro. Ricevi un’attività a testa, ad esempio «Incontra Alex Example», con l’orario indicato sotto. Tocca **Prenota**, **Altro orario** o **Non serve**. L’invito parte solo dopo che entrambi avete toccato Prenota.

Vengono condivisi solo gli orari liberi o occupati, con crittografia end-to-end, per un massimo di 14 giorni e con intervalli di 15 minuti. Gli eventi privati risultano occupati. Una Machine può chiedere queste informazioni solo se vi siete scambiati email in entrambe le direzioni. Imposta l’opzione in **Cosa possono chiedere altre Machine alla mia**: **Libero/occupato per pianificare** o **Disattivata**, insieme alla durata degli incontri, al tempo di intervallo e agli orari preferiti. Ogni richiesta compare in Attività, sotto Calendario.

Un orario risulta libero solo se lo indica il calendario. La tua Machine non propone orari se non hai collegato un calendario, se non è stato possibile leggerlo per un giorno o per date oltre i 30 giorni. Gli eventi di un’intera giornata contano come occupati se sono contrassegnati come Occupato; quelli contrassegnati come Libero non contano mai. Un evento di un’intera giornata aggiunto da un’attività è Libero, a meno che tu non sia via o abbia già occupato quei giorni. In quel caso, l’attività indica «occupato» prima che tu la aggiunga.

Se l’altra persona non ha una Machine o non risponde, la bozza dell’email include un link per scegliere uno dei tuoi orari liberi. La scelta diventa un’attività con **Prenota**; l’incontro non viene prenotato finché non tocchi il pulsante.

Il link mostra solo gli orari liberi, secondo le stesse regole, e nessun’altra informazione su di te. Scade quando l’incontro viene prenotato o dopo 14 giorni. Nell’email viene mostrato come «Scegli un orario». In fondo alla pagina compare «La Machine di Alex ha trovato questi orari. Prova la tua.», con il tuo nome. Puoi disattivarlo con **Piè di pagina nei link di prenotazione**. Ogni link e ogni scelta compaiono in Attività.

## Una Machine sul tuo computer

Per unire al Network una Machine che gestisci tu:

1. Nella dashboard della tua Machine, apri **Impostazioni** e premi **Unisciti al Network**.
2. Nella pagina che si apre, accedi (o crea il tuo account) e conferma. La tua Machine si aggiorna automaticamente, senza riavviarsi.

Se il Network smette di riconoscere una Machine che avevi già abbinato, apri **Fleet** e premi **Abbina di nuovo**. Accedi e conferma nella pagina che si apre.

Puoi ancora usare il metodo con il codice: premi **Abbina una Machine self-hosted** nella pagina del tuo account su app.themachine.computer, poi esegui `assistant fleet-pair` con il codice sul tuo computer e riavvia. Il codice può essere usato una sola volta e scade dopo 15 minuti.

Puoi avere fino a 5 Machine per account. Puoi scollegarle da quella pagina.
