# Manuale utente di Alexa Surface Manager

**Versione 0.2.0-beta.1 · Candidato locale in prova**

Quando dici «Alexa, spegni le luci», si muove anche una tapparella? Una lampada continua a rispondere insieme alle luci della vecchia stanza? Alexa Surface Manager (ASM) ti aiuta a capire quali dispositivi conosce Alexa, come li riconosce e in quali gruppi li ha inseriti.

**Per un primo controllo basta leggere il catalogo, cercare il dispositivo e simulare la frase.** Puoi fermarti lì. Se trovi una differenza, confrontala con la disposizione reale della casa prima di decidere cosa cambiare.

Le immagini usano nomi e dispositivi di esempio. La lampada da lettura, prima nello Studio, ci accompagnerà fino al trasferimento in Biblioteca.

## 1. Da dove partire

ASM si apre in **Casa**. Se hai già scelto la vista classica, il browser può ricordarla. Le schermate sono della 0.1.0. I passaggi di accesso e le modifiche ai file sono cambiati.

### Se vedi Casa

- **Casa** legge l'elenco di Alexa e lo confronta con Home Assistant (HA).
- **Dispositivi** ti aiuta a riconoscere due luci con lo stesso nome, correggere una stanza o abbinare un relè a una lampadina.
- **Stanze** mostra gli Echo, i gruppi e i possibili destinatari di un comando.
- **Attività** raccoglie gli esiti, i confronti e le possibilità di recupero.
- **Strumenti** permette di cercare un controllo specifico. Puoi lasciarlo per dopo.

### Se vedi Panoramica

Se trovi il pulsante **Vista guidata**, premilo per tornare a **Casa**. **Vista classica** ripristina le tre modalità. Il browser ricorda la scelta quando il salvataggio locale è consentito.

Se manca il pulsante, verifica la versione installata. La beta.2 si apre in **Panoramica** e richiede un aggiornamento per usare la vista guidata.

## 2. Installazione e aggiornamento

Usa un account amministratore di HA. ASM ha un accesso Amazon proprio. Per pubblicare dispositivi serve un collegamento Smart Home separato.

**Alexa Media Player (AMP) è facoltativo.** Se lo usi, verifica prima di aggiornare che la versione di `alexapy` richiesta da AMP rientri nell’intervallo di ASM (`alexapy>=1.40.0,<1.43.0`). AMP 5.24.1 richiede la 1.40.0 e AMP 5.27.2 la 1.41.0. Entrambe sono compatibili. Lascia che HA installi la libreria.

Salva un backup verificato di HA e scegli un solo metodo di installazione. Attenzione alle prove con una seconda installazione di HA. Se usi lo stesso account Amazon, le modifiche confermate raggiungono i gruppi reali della casa.

### Installazione con Marketplace

Il candidato è in prova e si installa manualmente. Marketplace (HACS) propone ancora la versione pubblicata 0.1.0, che segue la procedura precedente.

### Installazione manuale

Per collaudare un pacchetto del candidato usa un ambiente di prova. Verifica la versione in `manifest.json` e l’impronta SHA-256 del pacchetto. Copia la cartella dell’integrazione sotto `custom_components`, controlla la configurazione e riavvia HA.

### Aggiornare una versione esistente

Conserva la voce esistente. Prima di attivare il candidato confronta eventuali regole personalizzate con i file in `alexa_surface_manager/` e trasferisci a mano quelle corrette. Se usavi una cartella personalizzata, apri **Configura** e spunta **Ho verificato i file delle regole di ASM** dopo il confronto. Fino alla conferma restano sospesi il salvataggio delle regole e i comandi alle luci composte. Se hai configurato ASM solo in YAML, dopo la verifica ripristina la cartella predefinita oppure crea una voce con le impostazioni desiderate.

Puoi usare gli strumenti locali senza collegare Amazon. Per accedere al catalogo apri la voce ASM e scegli **Riconfigura**.

## 3. Collegare l'account giusto

In **Impostazioni → Dispositivi e servizi → Aggiungi integrazione** scegli **Alexa Surface Manager**. Aggiungi una sola configurazione.

1. Scegli il sito Amazon che usi per Alexa. Con **Solo locale** puoi rimandare il collegamento.
2. Seleziona **Apri Amazon** e accedi in una nuova scheda. Se hai scelto `amazon.it`, accedi su `www.amazon.com` in italiano. Il catalogo resta quello italiano. Inserisci password e codici solo su Amazon.
3. Per l’Italia l’indirizzo finale inizia con `https://www.amazon.com/ap/maplanding?`. Controlla che l’inizio corrisponda a quello indicato da ASM. Copia **l’intero indirizzo** dalla barra del browser anche se la pagina è vuota o mostra «Page Not Found» con un cane.
4. Torna nella scheda di ASM e incollalo solo nel campo **Indirizzo finale di Amazon** entro dieci minuti. Premi **Invia**. Evita di condividere l’indirizzo in chat o negli screenshot.
5. Amazon registra ASM come dispositivo. HA conserva il token di rinnovo nella configurazione di ASM. In **Casa** leggi il catalogo per verificare l’account.

### Rinnovare l’accesso o cambiare la cartella dei report

**Riconfigura** rinnova l’accesso per lo stesso account e sito. Per cambiare la **Cartella dei report** usa le opzioni avanzate. Le regole rimangono in `alexa_surface_manager/`. Dopo il salvataggio ripeti la lettura, controlla i nomi e genera nuove anteprime.

## 4. Leggere il catalogo per la prima volta

![Casa al primo accesso](screenshots/first-use.png)

1. In **Casa** premi **Leggi dispositivi e stanze**. ASM verifica l'accesso quando serve e salva in HA l'elenco restituito da Alexa. Le luci e le assegnazioni restano come sono.
2. Controlla la data dell'ultima lettura e il numero di dispositivi e gruppi. Cerca un nome che conosci per verificare di essere nell'account giusto.
3. Premi **Confronta con Home Assistant**. Ora puoi controllare le stanze di Alexa accanto alle aree di HA. Una differenza di nome può essere intenzionale.

Al controllo successivo troverai **Aggiorna elenco** e **Ripeti confronto**. Dopo un riavvio ripeti la lettura. Se compare **Inventario incompleto**, aspetta che il collegamento sia stabile e aggiorna prima di decidere quali voci mancano.

## 5. Riconoscere il dispositivo

![Scheda di un dispositivo con nome, stanza e funzioni](screenshots/device-card.png)

Cerca in **Casa** il nome che pronunci. Puoi anche usare un alias, il produttore, la stanza o l'identificativo dell'entità HA. Apri il risultato. **Torna ai risultati** conserva la ricerca.

Nella scheda confronta la stanza Alexa con l'area HA, poi controlla il tipo e le funzioni indicate da Alexa. Se HA regola il bianco di una lampadina ma Alexa dichiara solo accensione e spegnimento, verifica quale entità hai esposto.

### Ci sono due nomi uguali

In **Dispositivi** attiva **Nomi o alias in comune**. Distingui le voci per produttore, stanza ed entità collegata. **Solo da esaminare** include anche altri avvisi. **Azzera filtri** torna all'elenco completo.

Se il nome resta ambiguo, distingui le voci nell'app Alexa e aggiorna l'elenco. Due lampade omonime possono essere entrambe necessarie.

L'editor mostra 50 risultati per pagina. Anche se l'elenco arriva in blocchi da 250 righe, la ricerca comprende le altre pagine caricate.

## 6. Capire quali luci potrebbero rispondere

![Simulazione dei comandi nella stanza scelta](screenshots/room-simulation.png)

In **Stanze** scegli l'ambiente in cui parli. Verifica che compaia l'Echo che usi abitualmente. Controlla anche i gruppi inclusi. Un dispositivo può essere raggiungibile da più percorsi.

Seleziona **Alexa, spegni le luci** e premi **Simula**. La prova usa il catalogo salvato e lascia fermi i dispositivi.

- **Possibili destinatari** raccoglie le voci con le funzioni richieste.
- **Esclusi dal comando diretto** spiega perché una voce resta fuori.
- **Dati insufficienti** indica dove serve un controllo ulteriore.

Se trovi una tapparella fra le luci, apri **Scheda** e controlla la categoria. Usa **Torna alla stanza** e confronta con **Alexa, alza le tapparelle**. Dopo una nuova lettura ripeti la simulazione. Solo una prova con l'Echo conferma come Alexa interpreta la frase.

## 7. Spostare una lampada

![Spostamento della Lampada da lettura dallo Studio alla Biblioteca](screenshots/room-move.png)

Hai portato la **Lampada da lettura** in Biblioteca, ma Alexa la include ancora fra le luci dello Studio. Prima di procedere controlla in **Stanze** che i due gruppi corrispondano agli ambienti giusti.

1. Cerca la lampada e apri la scheda. Scegli **Modifica nome o stanza su Alexa**.
2. In **Operazione** scegli **Sposta in un’altra stanza**.
3. Imposta **Stanza di partenza** su **Studio** e **Stanza di destinazione** su **Biblioteca**.
4. Premi **Prepara spostamento**. Controlla il dispositivo e le due stanze nella proposta.

Puoi ancora fermarti. **Rivedi la coda** riapre la proposta se hai cambiato sezione. La modifica riguarda Alexa. L'area, gli identificativi e le automazioni in HA restano invariati.

Se scegli un altro dispositivo nell'editor, **Torna alla scheda iniziale** riapre la prima lampada. Per esaminare la seconda aprila dall'elenco.

## 8. Confermare o fermarsi

![Controllo dello spostamento prima della conferma](screenshots/room-review.png)

1. Premi **Verifica anteprima**. Controlla la proposta. Con più righe puoi trovare **Anteprima coda**. Le voci sotto **Escluse dall’invio** restano fuori.
2. Quando l'anteprima è valida, digita `EXECUTE` in maiuscolo senza spazi. Premi **Apri riepilogo finale**. Leggi di nuovo nome, partenza e destinazione.
3. Per procedere premi **Conferma spostamento**. ASM aggiunge la lampada alla Biblioteca e verifica che sia presente prima di rimuoverla dallo Studio.

**Annulla** chiude il riepilogo, svuota il campo di conferma e conserva la proposta. **Scarta proposta** elimina la bozza. Per una coda multipla controlla tutte le righe prima di svuotarla.

L'anteprima dura al massimo cinque minuti e scade prima se il piano raggiunge le 24 ore. Se modifichi la bozza in un'altra scheda, il riepilogo si chiude. Rivedi la proposta e ripeti l'anteprima. Se la pagina si chiude durante l'invio, verifica prima entrambe le stanze.

## 9. Verificare lo spostamento

![Attività e risultati delle operazioni](screenshots/activity.png)

In **Attività**, senza bozze aperte, **Vedi ultimo esito** mostra l'ultima esecuzione della sessione. Cerca **Verificato su Alexa**. Se l'esito è incerto, usa **Rileggi le stanze** per lo spostamento o **Ricontrolla il dispositivo** per una rinomina, se disponibile. Puoi anche aggiornare l'elenco in **Casa**. Se trovi già la modifica, evita di ripeterla.

- **Solo Biblioteca**. La posizione è quella desiderata. Se compare **Stanze ricontrollate**, la lettura successiva ha confermato il trasferimento. Evita di ripeterlo.
- **Entrambe le stanze**. Controlla che la voce in Biblioteca sia quella giusta. Se vuoi finire il trasferimento, rimuovi solo l'assegnazione allo Studio.
- **Solo Studio o nessuna delle due**. Verifica l'identità della lampada e la data della lettura prima di preparare una nuova proposta.

Se nella coda c'erano altre modifiche, controllane gli esiti uno per uno. Il riscontro sulla lampada riguarda soltanto quello spostamento.

## 10. Cambiare nomi e assegnazioni

### Scegliere l'operazione

Dalla scheda usa **Modifica nome o stanza su Alexa**. Per orientarti tra molti risultati, **Cerca un altro dispositivo** riapre la selezione nell'editor. **Torna alla scheda** permette di ricontrollare le informazioni.

- **Rinomina su Alexa** cambia il nome del dispositivo. Scegli un nome libero, premi **Prepara rinomina** e controlla eventuali alias ancora condivisi.
- **Aggiungi a una stanza** conserva le altre appartenenze. Seleziona la destinazione e premi **Prepara aggiunta**.
- **Rimuovi da una stanza** toglie una sola appartenenza. Scegli la partenza e premi **Prepara rimozione**. Il dispositivo rimane nel catalogo.
- **Sposta in un’altra stanza** abbina un'aggiunta e una rimozione, come nell'esempio della Biblioteca.

Per ogni operazione verifica l'anteprima, digita `EXECUTE` e controlla nel riepilogo l'azione indicata sul pulsante finale. La [guida operativa](USO_QUOTIDIANO_IT.md#rinominare-o-spostare-un-dispositivo) descrive anche il percorso classico.

### Rinominare un gruppo

In **Stanze** cerca **Rinomina un gruppo Alexa**. Premi **Aggiorna gruppi**, scegli il gruppo e indica il nuovo nome. Premi **Prepara la rinomina**. Dopo la conferma verifica il nome e i dispositivi assegnati. L'area in HA conserva il suo nome originale.

Se cambi gruppo, il campo del nuovo nome si svuota. Dopo un riavvio o un cambio di account aggiorna l'elenco prima di proporre modifiche.

## 11. Quando i nomi delle stanze sono diversi

Una stanza Alexa raggruppa dispositivi per i comandi vocali. Un'area HA indica dove si trova un dispositivo o un'entità. Anche quando i nomi coincidono, le due assegnazioni restano indipendenti.

### Descrivere una corrispondenza

Immagina che HA chiami una stanza «Sala di lettura» e Alexa la chiami «Biblioteca». Se indicano lo stesso luogo, conserva entrambi i nomi. Nelle opzioni di ASM apri **Avanzate → Corrispondenze tra stanze**. Inserisci il nome dell'area e quello della stanza nella stessa riga. Salva e ripeti il confronto.

Usa ogni area una sola volta. **Corrispondenze in JSON** è un modo alternativo per modificare la stessa mappa. Se usi entrambi i campi, i valori devono coincidere.

### Decidere cosa modificare

In **Stanze** scegli la direzione in base a quale elenco descrive davvero la casa.

- **Proponi stanze Alexa dalle aree di Home Assistant** prepara le modifiche alle appartenenze su Alexa. La sincronizzazione modifica i membri dei gruppi esistenti senza creare, eliminare o rinominare i gruppi.
- **Proponi aree di Home Assistant dalle stanze Alexa** suggerisce le aree da assegnare in HA. Verifica prima se l'entità eredita l'area dal dispositivo.

Se più aree corrispondono alla stessa stanza, decidi manualmente quale sia corretta. Evita di applicare due proposte opposte allo stesso dispositivo. Genera un nuovo confronto dopo ogni intervento.

## 12. Abbinare un relè e una lampadina

![Scelta dell'alimentazione e delle funzioni della lampadina](screenshots/composite-wizard.png)

Un relè dà corrente e la lampadina regola la luce. Per presentarli insieme apri **Dispositivi → Abbina relè e lampadina**, oppure scegli **Prepara una luce composta** nella scheda della luce.

1. Scegli il **Relè di alimentazione** e la **Lampadina smart**. Controlla che il relè dia corrente proprio a quella lampadina. Se parti da una luce già composta, scegli la lampadina fisica. Il modulo lascia vuoto quel campo.
2. Controlla le funzioni rilevate. Per una lampadina con bianco regolabile verifica luminosità e temperatura del bianco. Attiva il colore solo quando supportato.
3. Scegli un terzo identificativo libero per la luce unica. Dopo `light.` usa minuscole, numeri e trattini bassi. Il nome per Alexa è quello che pronuncerai.
4. Premi **Genera anteprima YAML**. Otterrai il codice da installare separatamente. La luce rimane invariata.

## 13. Installare e provare la luce composta

### Scegliere come controllarla

**Con gli script di Home Assistant** richiede gli script indicati nel modulo per accendere, spegnere e gestire le funzioni scelte. Verifica ciascuno script prima di installare la luce.

**Lampadina Matter tramite gli stati di Home Assistant** richiede una lampadina Matter abbinata a un solo relè e a una sola luce composta. Se la lampadina supporta i formati di colore HS e XY, per passare dal bianco a un colore intenso ASM può inviare un unico comando XY equivalente.

**ASM con verifica tramite Home Assistant** usa gli stati di una lampadina singola registrata in HA, per esempio tramite Tuya o Zigbee. Se la lampada ha solo il bianco regolabile, seleziona **Luminosità** e **Temperatura del bianco**. Lascia **Colore** deselezionato anche se HA lo suggerisce.

Al ritorno della corrente ASM aspetta un nuovo stato in HA. Il limite è di 120 secondi per Matter, inclusa una breve stabilizzazione, e di 25 secondi per le altre lampadine. Un comando valido di spegnimento annulla l’accensione in attesa.

ASM invia il comando una sola volta e attende la conferma per 6 secondi. Solo se una lampadina Matter appena rialimentata non invia alcun aggiornamento, ASM aspetta per il tempo rimasto dei 120 secondi iniziali. Al primo aggiornamento tardivo concede fino a 6 secondi perché i valori si stabilizzino. Controlla il colore a vista anche se HA lo conferma. Se manca la conferma, verifica il relè prima di riprovare. Può essere rimasto acceso.

### Controllare i tre frammenti

Rivedi il codice della luce, il collegamento tra le entità e la configurazione per Alexa. Salva una copia dei file e inserisci ciascun frammento nella posizione indicata. Verifica la configurazione di HA prima di caricarla.

Se aggiorni una luce esistente, conserva il suo ID e il suo `unique_id`. Aggiorna la relazione esistente senza duplicarla. In modalità HA conserva `ha_state_platform`.

Esponi ad Alexa soltanto la luce composta. Se ASM segnala che un componente è già in catalogo, controlla da quale integrazione proviene. Se l'elenco è incompleto, aggiornalo prima di escludere un doppione.

### Provare in sicurezza

In un momento adatto, parti con il relè spento e accendi la luce composta da HA. Attendi che la lampadina torni raggiungibile. Prova luminosità minima e massima, bianco caldo e freddo, poi il colore se previsto. Spegni e verifica anche il relè.

I nuovi modelli con verifica HA adattano il bianco ai limiti dichiarati dalla lampadina. Se chiedi 7000 K e la lampadina arriva a 6500 K, ASM usa 6500 K. Per le luci esistenti confronta il blocco `set_temperature` con una nuova anteprima. L'aggiornamento lascia invariato il tuo YAML.

### Perché leggo «Spenta» e «accesa» insieme?

![Con il relè spento, «accesa» è il dato precedente della lampadina](screenshots/light-status.png)

In **Dispositivi → Stato delle luci composte** premi **Aggiorna stato**. ASM legge Home Assistant senza inviare comandi. Trovi la stessa informazione nella scheda della luce abbinata.

- **Spenta per alimentazione interrotta.** Il relè ha tolto corrente. La riga sotto mostra l'ultimo riscontro della lampadina e il suo orario. Alla prima lettura questo dato può mancare.
- **In attesa di conferma.** Il relè è tornato acceso. Attendi la riconnessione e aggiorna lo stato. La lampadina può restare spenta anche con il relè acceso.
- **Stato stimato.** HA ha una stima. L'ultimo riscontro rimane separato.
- **Alimentazione incerta.** Controlla il relè in HA. Se il suo stato manca, è stimato o proviene da un ripristino, ASM ferma la richiesta di accensione. Puoi ancora chiedere lo spegnimento con un abbinamento valido.
- **Stato da verificare.** Il relè è acceso. Controlla che la lampadina si sia ricollegata alla rete.

Se la sezione manca, controlla il file `semantic_devices.yaml` nella cartella dei report di ASM. Serve un abbinamento con una luce principale, un relè e una lampadina. Se ASM segnala regole illeggibili, correggi il file e premi di nuovo **Aggiorna stato**.

ASM conserva l'ultimo riscontro in memoria tra le letture. Un riavvio o una riconfigurazione azzera questa memoria.

Se un comando sembra fallito, guarda la luce prima di riprovare. Un aggiornamento può arrivare in ritardo. Dopo la prova in HA controlla il catalogo Alexa e prova dall'Echo.

## 14. Trovare lo strumento giusto

![Ricerca e indice dei comandi in Strumenti](screenshots/tool-index.png)

Cerca cosa vuoi fare, per esempio «doppioni», «spegni le luci» o «rele lampadina». Funzionano anche i nomi precedenti e i codici dei servizi. **Indice completo** rispetta la ricerca e i filtri. Usa **Azzera filtri** per rivedere tutte le voci.

Apri la scheda e controlla i requisiti e l'effetto. Alcuni strumenti leggono e salvano un report, altri preparano un piano o simulano una modifica. Le voci informative indicano dove procedere.

Per un controllo esteso cerca **Analisi completa**. I 35 passaggi comprendono controlli facoltativi. Se manca la relativa configurazione, consulta i risultati disponibili. Uno stato sconosciuto invita a verificare il dispositivo. Non dimostra che un comando vocale sia fallito.

## 15. Un dispositivo manca su Alexa

### Prima controlla Home Assistant

Assicurati che l’entità esista, sia disponibile e funzioni in HA. Verifica quale collegamento Smart Home la presenta ad Alexa. Dopo aver modificato il filtro avvia la ricerca tramite Alexa e aggiorna l’inventario in ASM.

### Poi controlla cosa viene presentato

- **Strumenti → Esposizione e YAML** mostra i controlli del file `alexa.yaml`. Se usi questo metodo, verifica filtri, nomi ed entità incluse. Se il controllo manca, aprilo con il pulsante indicato. Zero avvisi ha senso solo dopo il controllo.
- **Strumenti → Compatibilità Alexa** simula come apparirebbero i dispositivi e come verrebbero interpretati i comandi. I dispositivi restano fermi.
- **Strumenti → Ricerca Alexa (AASKA)** serve se usi la relativa skill. Inserisci il suo identificativo anche per **Esegui una prova**. Questa simulazione prepara la richiesta senza avviare la ricerca su Amazon.

### Infine controlla cosa Alexa ha aggiunto

Dopo una ricerca reale, scegli **Casa → Aggiorna elenco**. Cerca il dispositivo e controlla nome, tipo, stanza e funzioni. L'accettazione della richiesta di ricerca da parte di Amazon non garantisce che il dispositivo sia entrato nel catalogo. Se compare due volte, verifica la provenienza di entrambe le voci.

## 16. Leggere, conservare e confrontare i report

In **Attività** filtra per **Da verificare**, **Modifiche**, **Simulazioni** o **Report**. **Vai allo storico** permette di consultare le versioni precedenti. Il pannello riceve fino a otto versioni per tipo. Controlla sempre la data, soprattutto quando l'ultima lettura è fallita.

### Cosa è cambiato?

1. Salva una lettura in **Casa** prima dell'intervento e aggiorna l'elenco dopo.
2. In **Attività** premi **Scegli le versioni**. Servono due letture distinte. Controlla quale è la più recente.
3. Se ASM rileva differenze, usa **Vedi le differenze**. Un confronto saltato lascia la domanda aperta.

### Esportare o fare pulizia

**Esporta CSV** e **Esporta Markdown** aprono gli strumenti per salvare in HA l'ultimo confronto con Home Assistant. Puoi usare il primo per un foglio di calcolo e il secondo per leggere il testo. Conserva gli originali in privato.

**Anteprima pulizia** apre lo strumento che elenca i report da eliminare. Verifica l'elenco e conserva i report necessari per ricostruire o annullare una modifica. Il pannello si ferma alla simulazione. La cancellazione tramite `prune_reports` è definitiva e si può eseguire solo nella cartella `alexa_surface_manager/` o nelle sue sottocartelle.

## 17. Recuperare una modifica

### Tornare alla situazione precedente

Dopo una modifica diretta dalla coda aggiorna l'elenco e prepara l'operazione inversa. Ogni nuova proposta richiede un'anteprima e una conferma.

- **Rinomina**. Scegli lo stesso dispositivo o gruppo con il nome attuale e indica il nome precedente, se ancora libero.
- **Aggiunta**. Rimuovi soltanto l'appartenenza appena creata.
- **Rimozione**. Aggiungi di nuovo il dispositivo alla stanza di origine.
- **Spostamento**. Se la lampada è ormai soltanto in Biblioteca fra le due stanze, scegli Biblioteca come partenza e Studio come destinazione. Se è ancora presente in entrambe, verifica lo Studio e rimuovila solo dalla Biblioteca.

### Simulare il ripristino da un report

Per alcune correzioni e assegnazioni di area eseguite tramite un piano, apri **Attività → Scegli il report**. Seleziona un report con operazioni recuperabili e premi **Simula il ripristino**. Controlla il file indicato e le modifiche proposte. Se cambi report, ripeti la simulazione.

Il pannello mostra cosa si potrebbe recuperare. L'esecuzione richiede il servizio HA dedicato e riguarda soltanto le operazioni riuscite e reversibili del report. Le singole modifiche dalla coda richiedono l'operazione inversa.

**Operazioni irreversibili.** ASM non può ritirare una ricerca avviata su Amazon, ricreare dispositivi o gruppi eliminati o recuperare report cancellati. Ripristinare un backup di HA non annulla le operazioni già inviate ad Amazon.

## 18. File e servizi avanzati

### Quale file stai modificando?

- `alexa.yaml` determina l'esposizione quando la configurazione Smart Home usa questo file. ASM non lo crea all'avvio.
- `ignore.yaml` contiene le esclusioni dai controlli. Ignorare una voce lascia il dispositivo in Alexa.
- `semantic_devices.yaml` descrive le relazioni tra componenti. Entrambi i file delle regole si trovano in `alexa_surface_manager/` nella configurazione di Home Assistant.

Per l’esposizione apri **Mostra le modifiche ad alexa.yaml**. Controlla la riga indicata, riporta a mano le aggiunte e le rimozioni, verifica la configurazione in HA e ripeti l’analisi. Anche le variazioni di `room_name_map` in `configuration.yaml` sono manuali.

Solo le due regole di ASM possono essere salvate con i servizi dedicati. Prima di sostituire un file esistente ASM ne salva una copia. Per recuperarla cerca `backup_path` nel report.

### Chiamate dirette da Home Assistant

Leggi la scheda nel [riferimento dei servizi](RIFERIMENTO_SERVIZI_IT.md) prima di intervenire. Inizia con `execute` disattivato. Alcuni servizi richiedono anche `confirm`. Altri, compreso `rollback_apply_report`, possono eseguire modifiche con il solo `execute`. La parola `EXECUTE` appartiene alla coda del pannello.

L'impronta `expected_source_hash` consente di verificare il piano per `apply_policy`, `apply_alexa_yaml_plan` e `apply_repair_plan`. Per eseguire la sezione `physical_changes` di un piano di riparazione è obbligatoria. Se l'impronta cambia, rigenera il piano e rileggi l'anteprima prima di procedere.

## 19. Quando qualcosa non torna

### Pannello assente o accesso negato

Controlla i permessi di amministratore e i log di avvio di ASM. Se usi altre integrazioni che dipendono da `alexapy`, verifica le versioni richieste. Se disabiliti l’ultima configurazione, il pannello può restituire un errore 404.

### Accesso ad Amazon scaduto

Apri Alexa Surface Manager, scegli **Riconfigura** e accedi di nuovo sullo stesso sito Amazon. Se Amazon limita le richieste, attendi prima di aggiornare l’elenco.

### Un pulsante manca o rimane disabilitato

- Aggiorna l'elenco se incompleto o riferito a un account precedente.
- Se esiste già una proposta, apri **Rivedi la coda** e controllala prima di prepararne un'altra.
- Se due voci sono indistinguibili, assegna nomi diversi nell'app Alexa e aggiorna l'elenco.
- Se l'anteprima è scaduta, controlla il piano e premi **Ripeti anteprima**.

### Un sensore o un comando risulta incerto

Cerca in **Attività** il report che alimenta il sensore. Se manca, esegui il controllo corrispondente. Se Alexa mostra il dispositivo ma il comando fallisce, verifica in ordine la disponibilità in HA, le funzioni dichiarate nella scheda, il gruppo dell'Echo e infine il comando pronunciato.

## 20. Privacy, disinstallazione e limiti

### Proteggere i dati della casa

Limita l'accesso agli amministratori di fiducia e mantieni il pannello su una rete protetta. La pagina HTML statica può caricarsi senza autenticazione. Dati e azioni del pannello richiedono un amministratore. Altri utenti HA possono leggere gli stati delle 19 entità diagnostiche.

Anche una lettura può salvare nomi e identificativi nei report locali. Prima di chiedere assistenza prepara un esempio fittizio. Tieni privati report originali, indirizzi, identificativi, schermate reali, cookie, credenziali e dati di sessione.

### Disattivare o rimuovere ASM

Disabilita o rimuovi la voce in **Impostazioni → Dispositivi e servizi**. I file locali rimangono sul disco. Se il pannello e i servizi restano attivi, cerca una dichiarazione esplicita di `alexa_surface_manager` in `configuration.yaml`. Questa configurazione può riprendere il controllo quando disabiliti quella creata nell'interfaccia.

### Limiti delle verifiche

Le interfacce private di Amazon possono cambiare. Una sessione valida conferma l'accesso. Per confermare il risultato di una modifica rileggi il catalogo. Per sapere cosa succede davvero in una stanza serve una prova sul posto.

Consulta la [matrice dei comandi](MATRICE_COMANDI_IT.md) per trovare un percorso e la [verifica del pannello](VERIFICA_PANNELLO_IT.md) per distinguere i controlli simulati dalle prove eseguite.

## 21. Glossario

- **Entità**. Una funzione controllabile o leggibile in Home Assistant. Una lampadina può avere anche entità per il consumo e la qualità del collegamento.
- **Dispositivo Alexa**. La voce che compare nel catalogo Amazon. Un dispositivo virtuale può rappresentare più entità HA, come un interruttore e una lampadina.
- **Area e stanza**. L'area descrive la collocazione in HA. La stanza Alexa è un gruppo che può includere anche l'Echo a cui parli.
- **Esposizione**. La scelta delle entità che HA presenta tramite il collegamento Smart Home. La ricerca di Alexa prova ad aggiungerle al catalogo.
- **Inventario**. Una lettura del catalogo a una data precisa. Aggiornarla permette di verificare un cambiamento.
- **Anteprima**. Il controllo della proposta prima di inviarla. La coda conserva le azioni selezionate per il riesame.
- **Ripristino**. Un'operazione inversa o il recupero di un file da una copia di sicurezza. Dipende da cosa è stato modificato.

## 22. Scheda rapida

### Voglio solo capire cosa succede

1. In **Casa** leggi i dispositivi e confrontali con HA.
2. Cerca il dispositivo, apri la scheda e controlla nome, tipo e stanza.
3. In **Stanze** scegli l'ambiente dell'Echo e premi **Simula**. A questo punto puoi fermarti.

### Ho individuato una stanza sbagliata

1. Apri **Modifica nome o stanza su Alexa** e scegli **Sposta in un’altra stanza**.
2. Controlla partenza e destinazione, prepara lo spostamento e verifica l'anteprima.
3. Conferma solo quando il riepilogo è corretto. Per fermarti usa **Annulla**.
4. In **Attività** apri **Vedi ultimo esito**. Se il risultato è incerto, controlla entrambe le stanze prima di riprovare.
