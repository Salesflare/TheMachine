---
title: Amici e Network
area: fleet
summary: Aggiungi amici tramite nome utente, trova persone che conosci che hanno una Machine e abbina una Machine sul tuo computer.
covers: friends
code: machine/fleet/friends.py, machine/fleet/network.py, meet.py, machine/app/meet.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: 8690138bf0dcdb78
---
## Amici

Aggiungi qualcuno con il suo nome utente esatto dalla scheda **Fleet**, nella sezione Amici. Gli amici possono chiedere chi conosce una persona, ricevere informazioni utili per le riunioni e presentazioni, e vedere quando non sei disponibile (solo gli orari, mai i dettagli). I giorni per cui il calendario non dà informazioni risultano sconosciuti, mai liberi. Puoi rimuovere o bloccare un amico in qualsiasi momento.

## Trova persone che conosci

In **Fleet**, nella sezione **Network**:

- «Controlla quali dei miei contatti hanno una Machine» suggerisce persone che conosci.
- «Permetti a chi ha la mia email di trovarmi» permette agli altri di trovarti.

Entrambe le opzioni sono attive per impostazione predefinita e disattivate con il livello di sicurezza Prudente. Puoi disattivarle in qualsiasi momento: la tua scelta viene mantenuta. Le persone possono trovarti tramite l’email con cui accedi (sempre attiva) e gli indirizzi collegati, ognuno con il proprio interruttore in **Trovabile da**. Fanno eccezione gli indirizzi condivisi, come info@, che restano disattivati finché non li attivi.

Quando attivi l’opzione, le persone che conosci compaiono subito come attività e, in seguito, man mano che si iscrivono. Per ognuna puoi scegliere **Amico** e **Famiglia** (**Collega** per un collega), **Non ora** oppure **Non suggerire mai** dal menu ⋯. Quando diventate amici, non riceverai più suggerimenti su quella persona. **Lascia il Network** ti rimuove dal Network.

Le persone trovate compaiono nell’elenco Persone con l’etichetta **Ha una Machine**. La ricerca controlla gli indirizzi presenti nei tuoi messaggi e quelli che hai aggiunto al profilo di una persona con **Modifica**. Se qualcuno si è iscritto con un altro indirizzo, aggiungilo al suo profilo. Nella pagina di una persona trovata, **Aggiungi come amico** invia la stessa richiesta di Collega; trovi **Aggiungi come famiglia** nel menu ⋯.

Per chi non ha una Machine, compare **Invita su The Machine**. Si apre l’email che riceverà, in **Inviare questa email?**, come per qualsiasi attività, e puoi modificarla. L’email non parte finché non selezioni **Invia ora**. Se chiudi la finestra, l’invito resta tra le attività. Se non hai una casella di posta da cui inviare email, puoi scegliere **Copia** o **Apri nella tua email**.

Contano anche i numeri di telefono: quelli delle chat WhatsApp con le persone a cui hai scritto o che hai incontrato, e quelli che hai aggiunto con **Modifica**. Il tuo numero WhatsApp collegato e quelli inseriti nella sezione Informazioni su di te ti rendono trovabile, ciascuno con il proprio interruttore in **Trovabile da**. Un numero permette di trovare qualcuno solo se anche quella persona ha cercato te o se siete amici, così nessuno può provare numeri a caso per scoprire chi ha una Machine.

## Pianifica con altre Machine

Quando una persona con una Machine scrive «vediamoci la prossima settimana», la tua Machine chiede alla sua quali orari hai liberi e ne trova uno adatto a entrambe, nel tuo orario di lavoro. Ognuno riceve un’attività, per esempio «Incontra Alex Example», con l’orario indicato sotto. Tocca **Prenota**, **Altro orario** o **Non serve**. L’invito parte solo quando entrambi avete toccato Prenota.

Viene condiviso solo se sei libera o occupata, con crittografia end-to-end, per un massimo di 14 giorni e con orari arrotondati a intervalli di 15 minuti. Gli eventi privati risultano occupati. Una Machine può chiedere queste informazioni solo se vi siete scambiati email in entrambe le direzioni. Configura l’opzione in **Cosa possono chiedere altre Machine alla mia**: **Libero/occupato per pianificare** oppure **Disattivata**, e imposta la durata degli incontri, il tempo di buffer e gli orari preferiti. Ogni richiesta compare in Attività, nella sezione Calendario.

Un orario risulta libero solo se lo indica il calendario. La tua Machine non propone orari se non hai collegato un calendario, se non è stato possibile leggerlo per un giorno o se la data è a più di 30 giorni. Gli eventi di un’intera giornata risultano occupati se sono contrassegnati come Occupato; quelli contrassegnati come Libero non risultano mai occupati. Gli eventi di un’intera giornata creati da un’attività risultano liberi, a meno che tu non sia fuori o abbia già occupato quei giorni: in tal caso, prima di aggiungerli, risultano «occupati».

Se l’altra persona non ha una Machine o non risponde, la bozza dell’email include un link per scegliere uno dei tuoi orari liberi. La scelta diventa un’attività con **Prenota**; non viene prenotato nulla finché non tocchi il pulsante.

Il link mostra solo gli orari liberi, secondo le stesse regole, e nessun’altra informazione su di te. Scade quando l’incontro viene prenotato o dopo 14 giorni. Nell’email è indicato come «Scegli un orario». In fondo alla pagina compare «La Machine di Alex ha trovato questi orari. Prova la tua.», con il tuo nome. Puoi disattivare questa dicitura con **Piè di pagina nei link di prenotazione**. Ogni link e ogni scelta compaiono in Attività.

## Una Machine sul tuo computer

Per collegare al Network una Machine che gestisci tu:

1. Nella dashboard della tua Machine, apri **Impostazioni** e seleziona **Unisciti al Network**.
2. Nella pagina che si apre, accedi o crea un account e conferma. La tua Machine si collega da sola, senza riavviarsi.

Se il Network smette di riconoscere una Machine che avevi già abbinato, apri **Fleet** e seleziona **Abbina di nuovo**. Accedi e conferma nella pagina che si apre.

Puoi ancora usare il codice: nella pagina del tuo account su app.themachine.computer, seleziona **Abbina una Machine autogestita**, poi esegui `assistant fleet-pair` con il codice sul tuo computer e riavvia la Machine. Il codice funziona una sola volta e scade dopo 15 minuti.

Puoi avere fino a 5 Machine per account. Puoi scollegarle da lì.
