---
title: App per smartwatch Wear OS
area: getting-started
summary: Parla con The Machine, gestisci le attività più importanti e registra gli appunti delle riunioni dal tuo smartwatch Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: b9344e7aafa97fc2
---
L’app complementare per Wear OS è inclusa in [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Usa l’accesso già attivo sul tuo telefono Android associato, senza bisogno di associare o accedere separatamente dallo smartwatch.

Lo smartwatch non conserva mai l’indirizzo della tua Machine, i cookie o le credenziali. Ogni richiesta passa dallo smartwatch all’app sul telefono tramite Google Wearable Data Layer, poi il telefono comunica con la tua Machine.

## Configurazione

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sullo smartwatch Wear OS e installa The Machine dalla sezione App sul telefono.
3. Apri The Machine sullo smartwatch una volta. Le attività arrivano automaticamente dal telefono.
4. Facoltativo: aggiungi il riquadro **Parla**, il riquadro **Attività** e la complicazione **Attività** al quadrante.

## Parla dal vivo dal polso

Tocca **Parla** nella schermata principale o nel riquadro **Parla**, oppure imposta The Machine come app assistente digitale dello smartwatch da avviare tenendo premuto, per aprire la funzione Parla completa nella barra laterale. Scorre le attività in **Per te** una alla volta, legge e modifica le bozze, le posticipa, le segna come fatte, aggiunge attività, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta i comandi «fallo» e «segnala un bug». Consulta [Parla dal vivo](talk-live.md#on-your-watch).

Quando un’altra app apre The Machine, Parla aspetta che tocchi **Parla**.

Apri un’attività sullo smartwatch e tocca **Parla** per parlarne solo con la tua assistente (fino a 10 minuti; Parla nella barra laterale dura fino a 30 minuti, con un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dello smartwatch oppure, se presenti, gli auricolari Bluetooth collegati. Viene trasmesso tramite il telefono Android associato. Puoi interrompere la tua assistente parlando. Il microfono dello smartwatch è attivo solo mentre **Dal vivo** è attivo e non è disattivato, e l’audio non viene mai salvato. Un’attività in corso mantiene Parla attivo a schermo spento; per terminare, basta salutare.

L’invio vocale segue le stesse regole della tua Machine: la bozza completa viene letta ad alta voce (destinatari, Cc, Bcc, oggetto, file e testo), l’invio avviene solo dopo un sì chiaro, **Annulla** mostra un conto alla rovescia sullo schermo dello smartwatch e tramite voce, e le bozze troppo lunghe restano in attesa sul telefono o sul computer.

## Attività al polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ci sono in **Per te**. Il riquadro **Attività** mostra i titoli delle prime 3.

Tocca un’attività per leggerne il titolo, il riepilogo in una riga e la scadenza («Scade domani», «Scade gio.»), poi tocca **Parla**, **Segna come fatto** o **Posticipa**. Sullo smartwatch non c’è un pulsante per inviare direttamente: l’invio avviene solo dopo la lettura e la conferma tramite Parla, oppure dal telefono o dal computer.

Per risparmiare batteria, lo smartwatch non controlla mai gli aggiornamenti a intervalli regolari. Il telefono invia le attività aggiornate quando arrivano notifiche, dopo un’azione e al massimo ogni 15 minuti mentre uno smartwatch è associato.

## Registra gli appunti delle riunioni

Tocca **Registra riunione** sullo smartwatch o nel riquadro **Parla**. Sullo schermo appare un promemoria che invita ad avvisare le persone presenti che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, lo smartwatch mostra un timer in tempo reale, il pulsante **Ferma** e un indicatore di attività sul quadrante. La registrazione può durare fino a 2 ore.

L’audio viene trasmesso al telefono in clip di 30 secondi. La tua Machine lo trascrive come descritto in [Input vocale](voice-input.md), lo abbina alla riunione di calendario che si sovrappone alla registrazione (solo se ce n’è esattamente una) e crea gli appunti della riunione e le attività da svolgere. Se non c’è una sola riunione sovrapposta, gli appunti vengono salvati come tuoi.

L’audio viene eliminato dallo smartwatch e dal telefono non appena la tua Machine conferma di aver ricevuto ogni clip. Non viene inviato a terzi, al di fuori del provider IA configurato per la tua Machine.

## Quando il telefono non è vicino

Se il telefono non è vicino, sullo smartwatch appare **Telefono non connesso**. Per usare Parla **Dal vivo** serve il telefono, quindi la funzione non si avvia finché non si riconnette. Le azioni come **Segna come fatto**, **Posticipa** e le clip delle riunioni registrate restano in coda sullo smartwatch, in modo privato, e vengono inviate automaticamente quando il telefono si riconnette. Se non è possibile raggiungere la tua Machine, restano in coda e il tentativo viene ripetuto.

Una registrazione in attesa di invio non viene mai eliminata automaticamente. In **Registra riunione** è elencata con le opzioni **Invia ora** e **Scarta**.

Tutto ciò che è in attesa appartiene alla Machine a cui era collegato il telefono quando l’hai creato. Se nel frattempo hai effettuato l’accesso a un’altra Machine dal telefono, lo smartwatch lo elimina e te lo segnala, invece di inviarlo a quella Machine.
