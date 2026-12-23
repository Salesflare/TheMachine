---
title: Il Graph
area: graph
summary: Le persone, le organizzazioni e i progetti nei tuoi messaggi, che si aggiornano da soli.
covers: tab:people
code: machine/graph/core.py, machine/graph/updates.py, crm.py, machine/people/crm_import.py, crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: 7ff4a3b1ce8b34b2
---
La tua Machine crea una mappa delle persone con cui hai contatti e di quello che succede, a partire dai tuoi messaggi, dalle riunioni e dalle decisioni. Non devi configurare nulla e tutto resta sulla tua Machine.

- [Persone](people.md): tutte le persone con cui hai contatti, con un riepilogo e una cronologia per ciascuna.
- [Organizzazioni](organizations.md): le aziende in cui lavorano, con le relative persone e i progetti.
- [Progetti](projects.md): quello che succede, organizzato in bacheche con fasi, come le trattative in un CRM.

Le modifiche che fai tu compaiono subito. I nuovi contatti, i nuovi messaggi nelle loro cronologie e i dettagli recuperati compaiono entro 30 minuti.

## Torna al punto in cui eri

La pagina di una persona, un’organizzazione, un progetto o una promessa ha un solo link per tornare indietro, sia da computer che da telefono. Ti riporta alla scheda da cui hai aperto la pagina, per esempio **Posta in arrivo**, **Attività** o **Calendario**, oppure al relativo elenco, come **‹ Persone**.

**‹ Posta in arrivo** ti riporta allo stesso filtro, alla conversazione aperta e allo stesso punto dell’elenco. Anche il pulsante Indietro del browser fa lo stesso.

## Cerca

Il campo di ricerca in Persone, Organizzazioni o Progetti cerca in tutto il tuo Graph. Prima mostra i risultati della pagina, poi gli altri sotto **Altrove nel tuo Graph**.

Puoi anche descrivere chi o cosa cerchi nella tua lingua: *fondatori di aziende software in Belgio con cui non parlo dall’estate*. Se non trova nulla con quel nome, premi Invio o **Filtra le persone per «…»**: la tua Machine imposta i filtri per te. Li vedrai sopra l’elenco, come qualsiasi altro filtro, così puoi controllare cosa ha capito.

Se non può applicare un filtro o non trova corrispondenze nel tuo Graph, lo segnala con una riga e applica il resto. Una nuova descrizione sostituisce i filtri che avevi impostato. In **Team**, se non è disponibile un modello, il campo serve solo per cercare.

Il modello riceve la tua frase e i valori dei filtri che hai impostato, come i tuoi settori, tag e bacheche. Non riceve mai le persone, le organizzazioni o i progetti dell’elenco.

## Aggiornato oggi

Una riga discreta in cima a ogni elenco indica cosa ha aggiornato oggi la tua Machine, per esempio **Aggiornate 4 persone oggi**. Tocca la riga per vedere chi e cosa è cambiato. Aprendo un nome, si apre la relativa pagina con **Modifiche recenti** già visibile. Un piccolo punto segna ogni riga e riquadro della bacheca modificati oggi. Il conteggio include solo le modifiche fatte dalla tua Machine, dalla mezzanotte.

## Filtri e ordinamento

**Filtra**, accanto alle schede, restringe l’elenco. Ogni elenco ha i suoi filtri.

- Persone: ruolo, cosa rappresenta per te, organizzazione, settore, paese, città, vicinanza, ultimo contatto, proprietario, tag e **Ha un progetto aperto**.
- Organizzazioni: settore, specialità, cosa rappresenta per te, dimensioni, paese, città, ultimo contatto, proprietario, tag e **Ha un progetto aperto**.
- Progetti: proprietario, bacheca, fase, tag, organizzazione, valore, data di chiusura prevista e **Senza risposta da oltre 10 giorni**.

**Ruolo**, **Cosa rappresenta per te** e **Città** accettano più parole separate da virgole, per esempio *fondatore, CEO*. Il settore di una persona è quello della sua organizzazione, così come il paese e la città se non sono noti quelli della persona. **In contatto da** e **Nessun contatto da** accettano una data.

I filtri selezionati compaiono sopra l’elenco. Tocca un filtro per modificarlo, **×** per rimuoverlo oppure **Cancella** per rimuoverli tutti. Nei Progetti, l’elenco e la bacheca condividono lo stesso filtro. Sul telefono, i filtri si aprono in un pannello.

Il menu di ordinamento permette di ordinare l’elenco. Persone e Organizzazioni si possono ordinare per vicinanza, contatto più recente o più lontano nel tempo e nome. Le Organizzazioni anche per dimensioni. I Progetti si possono ordinare per ultima attività, nome, fase, **Valore** e **Data di chiusura**. **Scarica CSV**, sotto il menu di ordinamento, salva la scheda che stai visualizzando come foglio di calcolo.

## Campi e tag

Nella sezione Campi di una persona, organizzazione o progetto, fai clic su un valore per modificarlo: **Salva** o Invio lo conferma, **Annulla** o Esc annulla la modifica, **Rimuovi** lo svuota.

**Gestisci campi** (**Aggiungi un campo** se non ce ne sono) aggiunge o rimuove campi da tutti i record di quel tipo. **Nuovo campo** ne aggiunge uno: testo, numero, data o una scelta da un elenco.

**+ Tag** aggiunge un tag, per esempio VIP o partner. **×** lo rimuove. I tag compaiono negli elenchi (sul telefono, quelli di una persona compaiono sulla sua pagina) e **Filtra** permette di trovarli.

## Compleanno

Il compleanno di una persona compare in Contatti, insieme alla fonte: i suoi contatti Google, un compleanno in Google Calendar (la routine dei compleanni lo salva per le persone con cui hai più confidenza), un’importazione da Facebook, le tue note o tu. **Modifica** permette di aggiungerlo o correggerlo: inserisci mese e giorno e, se lo conosci, anche l’anno. In quel caso comparirà anche l’età.

La data inserita da te ha la priorità su tutte le fonti e resta salvata. **Rimuovi** la elimina. Un contatto o un’importazione non la aggiungerà di nuovo.

Se non c’è, **Aggiungi compleanno** nella sezione Campi permette di inserirla. La routine dei compleanni legge la stessa data mostrata nella pagina. Il compleanno è un dato personale: non viene mai condiviso con il team, nemmeno in un record condiviso.

## Importa un foglio di calcolo

**Importa CSV…**, sotto il menu di ordinamento in Persone, Organizzazioni o Progetti, aggiunge un foglio di calcolo salvato in formato CSV.

1. Controlla le colonne. La tua Machine prova a capire a cosa corrisponde ciascuna in base alle intestazioni e ai contenuti; puoi modificare qualsiasi scelta. Se il modello è disponibile, le controlla anche lui e indica brevemente i casi incerti. Può vedere solo le intestazioni, alcuni valori per colonna e le celle che non è riuscito a leggere.
2. Controlla le correzioni. **Rivedi** le mostra prima e dopo: spazi in eccesso, nomi in maiuscolo, numeri di telefono in formato internazionale, errori negli indirizzi email (gmial.com), siti web convertiti nel relativo dominio, date e valori in qualsiasi formato («€12k» diventa 12000), più tag nella stessa cella, fasi scritte in modo diverso e righe duplicate. Deseleziona un tipo di correzione o una riga per lasciarli invariati.
3. Controlla l’anteprima. Ogni riga è nuova, corrisponde a un record già presente nel tuo Graph oppure viene ignorata, con una spiegazione. Una persona corrisponde all’indirizzo email (altrimenti al nome e all’organizzazione), un’organizzazione al sito web o al nome e un progetto al nome.
4. **Importa** aggiunge i nuovi record e completa quelli corrispondenti. Le celle vuote non modificano nulla.

Subito dopo l’importazione puoi usare **Annulla** oppure **Annulla l’ultima importazione**, sotto il menu di ordinamento, per annullarla, purché quei record non siano stati modificati nel frattempo. Se l’annullamento sovrascriverebbe una correzione successiva, la tua Machine te lo spiega. Il file resta sulla tua Machine.

## Proprietario

In una Fleet di lavoro, ogni persona, organizzazione e progetto ha un proprietario, indicato come **Proprietario** nella sezione Con te della relativa pagina. Sei tu, a meno che tu non scelga qualcuno della tua Fleet di lavoro. Il filtro **Proprietario** mostra solo i record di cui sei proprietario. Ogni modifica compare nella relativa cronologia.

## Team

**Team**, accanto a Personali, mostra ciò che i tuoi colleghi condividono, con le stesse schede e lo stesso menu di ordinamento. **Filtra** restringe l’elenco in base a chi ha condiviso il record, all’organizzazione (Persone) o allo stato (Progetti). Quello che aggiungi qui è tuo.

Il lavoro con i clienti viene condiviso con le Machine dei tuoi colleghi, insieme al proprietario, ai campi e ai tag. Quello che condividono loro compare nella tua. Ogni conversazione indica **Team** o **Solo tu**. Scopri di più in [Graph del team](team-graph.md).

Nella **Cronologia** di un record, **Team** aggiunge i messaggi condivisi ai tuoi. Se più Machine hanno lo stesso messaggio, la cronologia e i relativi filtri lo contano una volta sola. Passa il cursore o tocca l’elenco abbreviato **tramite** per vedere chi l’ha condiviso.
