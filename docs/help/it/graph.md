---
title: Il Graph
area: graph
summary: Le persone, le organizzazioni e i progetti nei tuoi messaggi, sempre aggiornati automaticamente.
covers: tab:people
code: machine/graph/core.py, machine/graph/updates.py, machine/people/crm.py, machine/people/crm_import.py, crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: d6cc83122e111b92
---
La tua Machine crea una mappa delle persone con cui hai a che fare e di quello che succede, partendo dai tuoi messaggi, dalle riunioni e dalle decisioni. Non devi configurare nulla e tutto resta sulla tua Machine.

- [Persone](people.md): tutte le persone con cui sei in contatto, con un riepilogo e una cronologia per ciascuna.
- [Organizzazioni](organizations.md): le aziende in cui lavorano, con le relative persone e i progetti.
- [Progetti](projects.md): quello che succede, organizzato in bacheche con varie fasi, come le trattative in un CRM.

Le modifiche che fai tu compaiono subito. Le nuove persone, i nuovi messaggi nelle loro cronologie e i dettagli cercati compaiono entro 30 minuti.

## Torna a dove eri

La pagina di una persona, un’organizzazione, un progetto o una promessa ha un solo link per tornare indietro, sia da computer che da telefono. Ti riporta alla scheda da cui hai aperto la pagina, per esempio **Posta in arrivo**, **Attività** o **Calendario**, oppure al relativo elenco, come **‹ Persone**.

**‹ Posta in arrivo** ti riporta allo stesso filtro, alla conversazione aperta e allo stesso punto dell’elenco. Anche il pulsante Indietro del browser fa lo stesso.

## Cerca

Il campo di ricerca in Persone, Organizzazioni o Progetti cerca in tutto il tuo Graph. Prima mostra i risultati della pagina, poi gli altri in **Altrove nel tuo Graph**.

Puoi anche descrivere chi o cosa cerchi, nella tua lingua: *fondatori di aziende software in Belgio con cui non parlo dall’estate*. Se non trova nulla con quel nome, premi Invio o **Filtra le persone per «…»** e la tua Machine imposta i filtri. Li trovi sopra l’elenco, come gli altri filtri, così puoi vedere cosa ha capito.

Se non può applicare un filtro, oppure non trova corrispondenze nel tuo Graph, te lo dice in una riga e applica comunque gli altri filtri. Una nuova descrizione sostituisce i filtri già impostati. In **Team**, e senza un modello, il campo serve solo per cercare.

Il tuo modello riceve la frase e i valori dei filtri che hai impostato, come settori, tag e bacheche. Non riceve mai le persone, le organizzazioni o i progetti nell’elenco.

## Aggiornato oggi

In cima a ogni elenco, una breve riga indica cosa ha aggiornato oggi la tua Machine, per esempio **Oggi ha aggiornato 4 persone**. Tocca la riga per vedere chi e cosa è cambiato. Aprendo un nome, si va alla pagina con **Modifiche recenti** già aperto. Un piccolo punto indica ogni riga e riquadro della bacheca modificato oggi. Il conteggio include solo le modifiche fatte dalla tua Machine, a partire da mezzanotte.

## Filtra e ordina

**Filtra**, accanto alle schede, restringe l’elenco. Ogni elenco ha i suoi filtri.

- Persone: ruolo, cosa rappresenta per te, organizzazione, settore, paese, città, vicinanza, ultimo contatto, proprietario, tag e **Ha un progetto aperto**.
- Organizzazioni: settore, specialità, cosa rappresenta per te, dimensioni, paese, città, ultimo contatto, proprietario, tag e **Ha un progetto aperto**.
- Progetti: proprietario, bacheca, fase, tag, organizzazione, valore, data di chiusura prevista e **Senza risposta da oltre 10 giorni**.

**Ruolo**, **Cosa rappresenta per te** e **Città** accettano più parole separate da virgole, come *fondatore, CEO*. Il settore di una persona è quello della sua organizzazione, così come il paese e la città, se non si conoscono i suoi. **In contatto da** e **Nessun contatto da** accettano una data.

I filtri selezionati compaiono sopra l’elenco. Tocca un filtro per modificarlo, **×** per rimuoverlo oppure **Cancella** per rimuoverli tutti. Nei Progetti, elenco e bacheca condividono gli stessi filtri. Sul telefono, i filtri si aprono in un pannello.

Il menu dell’ordinamento permette di ordinare l’elenco. Persone e Organizzazioni si possono ordinare per vicinanza, contatto più recente o meno recente e nome. Le Organizzazioni anche per dimensioni. I Progetti si possono ordinare per ultima attività, nome, fase, **Valore** e **Data di chiusura**. **Scarica CSV**, sotto il menu dell’ordinamento, salva la scheda aperta come foglio di calcolo.

## Campi e tag

Nella sezione Campi della pagina di una persona, organizzazione o progetto, fai clic su un valore per modificarlo: **Salva** o Invio per salvare, **Annulla** o Esc per annullare, **Rimuovi** per cancellarlo.

**Gestisci campi** (**Aggiungi un campo** se non ce ne sono) aggiunge o rimuove campi per tutti i record di quel tipo. **Nuovo campo** ne aggiunge uno: testo, numero, data o una scelta da un elenco.

**+ Tag** aggiunge un tag, per esempio VIP o partner. **×** lo rimuove. I tag compaiono negli elenchi (sul telefono, i tag di una persona sono visibili nella sua pagina) e puoi trovarli con **Filtra**.

## Compleanno

Il compleanno di una persona compare in Contatti, insieme alla fonte: il suo contatto Google, un compleanno su Google Calendar (la routine Compleanni lo salva per i contatti con cui sei in contatto), un’importazione da Facebook, le tue note o tu. **Modifica** permette di impostarlo o correggerlo: mese e giorno, e anche l’anno se lo conosci (in tal caso viene mostrata anche l’età).

Il dato inserito da te ha la precedenza su tutte le fonti e resta salvato. **Rimuovi** lo elimina. Un contatto o un’importazione non lo aggiungono di nuovo.

Se non è presente, **Aggiungi compleanno** nella sezione Campi permette di aggiungerlo. La routine Compleanni usa lo stesso compleanno mostrato nella pagina. Il compleanno è un dato personale: non viene mai condiviso con il team, nemmeno in un record condiviso.

## Importa un foglio di calcolo

**Importa CSV…**, sotto il menu dell’ordinamento in Persone, Organizzazioni o Progetti, aggiunge un foglio di calcolo salvato in formato CSV.

1. Controlla le colonne. La tua Machine prova a capire a cosa corrispondono in base alle intestazioni e al loro contenuto. Puoi modificare le corrispondenze. Se il tuo modello è disponibile, controlla le colonne e indica brevemente i casi di incertezza. Vede solo le intestazioni, alcuni valori per colonna e le celle che le regole non sono riuscite a leggere.
2. Controlla le correzioni. **Rivedi** le mostra prima e dopo: spazi extra, nomi in maiuscolo, numeri di telefono in formato internazionale, errori negli indirizzi email (gmial.com), siti web convertiti nel loro dominio, date e valori in qualsiasi formato («€12k» diventa 12000), più tag nella stessa cella, una fase scritta in modo diverso e la stessa riga ripetuta. Deseleziona un tipo di correzione o una riga per lasciarli invariati.
3. Controlla l’anteprima. Ogni riga viene aggiunta, corrisponde a un record già presente nel tuo Graph oppure viene ignorata, con la relativa spiegazione. Una persona corrisponde tramite email (altrimenti tramite nome e organizzazione), un’organizzazione tramite sito web o nome e un progetto tramite nome.
4. **Importa** aggiunge i nuovi record e completa quelli corrispondenti. Le celle vuote non modificano nulla.

Puoi usare **Annulla** subito dopo l’importazione oppure **Annulla l’ultima importazione** sotto il menu dell’ordinamento per annullarla, se i record non sono stati modificati nel frattempo. Se questo comporterebbe la sovrascrittura di una correzione successiva, ti viene spiegato il motivo. Il file resta sulla tua Machine.

## Proprietario

In una Fleet di lavoro, ogni persona, organizzazione e progetto ha un proprietario: trovi **Proprietario** nella sezione Con te della pagina. Il proprietario sei tu, a meno che tu non scelga una persona della tua Fleet di lavoro. Il filtro **Proprietario** mostra solo i record di cui sei proprietario. Ogni modifica compare nella relativa cronologia.

## Team

**Team**, accanto a Personale, mostra ciò che condividono i tuoi colleghi, con le stesse schede e lo stesso menu dell’ordinamento. **Filtra** restringe i risultati in base a chi li ha condivisi, a un’organizzazione (Persone) o allo stato (Progetti). Quello che aggiungi qui resta tuo.

Il lavoro con i clienti viene condiviso con le Machine dei tuoi colleghi, insieme al proprietario, ai campi e ai tag. I loro contenuti compaiono anche nella tua. Ogni thread indica **Team** o **Solo tu**. Scopri di più in [Graph del team](team-graph.md).

Nella **Cronologia** di un record, **Team** mostra i messaggi condivisi insieme ai tuoi. Se più Machine hanno lo stesso messaggio, la cronologia e i relativi filtri lo conteggiano una sola volta. Passa il cursore sull’elenco **via** abbreviato, o toccalo, per vedere chi l’ha condiviso.
