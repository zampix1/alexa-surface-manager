# Manuale utente di Alexa Surface Manager

**Versione 0.2.0 · Edizione stabile**

Hai spostato una lampada in Biblioteca e Alexa continua a spegnerla insieme alle luci dello Studio? Con Alexa Surface Manager (ASM) puoi vedere in quale stanza la trova Alexa, confrontarla con Home Assistant (HA) e simulare la frase che usi di solito.

**Per capire cosa succede, fermati alla simulazione.** Se vuoi correggere la stanza, i capitoli 8–10 ti accompagnano dalla proposta al controllo del risultato. Le undici schermate usano dati di esempio.

## 1. Da dove partire

![Casa in modalità locale. Il link Apri Alexa Surface Manager porta alla configurazione dell’integrazione.](screenshots/local-mode.png)

Accedi a Home Assistant come amministratore e apri **Alexa Surface Manager** dalla barra laterale. Se vedi **Panoramica**, premi **Vista guidata** per tornare a **Casa**. Il browser può ricordare la scelta.

Il pannello segue automaticamente la modalità chiara o scura di HA. Su uno schermo touch puoi sfogliare **Dispositivi** senza aprire la tastiera. Tocca il campo di ricerca quando vuoi scrivere.

- **Prima installazione o aggiornamento dalla 0.1.0 o dalla 0.2.0-beta.1**. Segui il capitolo 2.
- **Controlla il collegamento ad Alexa**. Se hai scelto **Solo locale**, puoi già consultare i report salvati in **Attività** e preparare una luce composta in **Dispositivi**. Per leggere Alexa segui il capitolo 3.
- **Cosa vede Alexa in casa?** Puoi iniziare la lettura al capitolo 4.

## 2. Installazione e aggiornamento

**Con la 0.2.0 puoi usare ASM senza Alexa Media Player (AMP).** AMP era obbligatorio nella 0.1.0. HA installa `alexapy` dalla 1.40.0 alla 1.43.0 esclusa. AMP 5.24.1 richiede la 1.40.0 e AMP 5.27.2 la 1.41.0.

Fai una prova su una copia di HA. Salva un backup di HA, report e regole. Sospendi le automazioni che inviano modifiche. Usa un solo metodo di installazione.

### Marketplace (HACS)

Se manca il repository personalizzato, apri **Impostazioni → Marketplace → Aggiungi da link** e incolla `https://github.com/zampix1/alexa-surface-manager`.

Apri **Alexa Surface Manager** e disattiva le pre-release. Per aggiornare dalla 0.1.0 o dalla 0.2.0-beta.1 apri **Impostazioni → Aggiornamenti**. Sia alla prima installazione sia per l’aggiornamento verifica che la versione proposta sia **0.2.0**, conferma e riavvia HA.

Su Core 2026.12.2, con il repository personalizzato e le pre-release disattivate, Marketplace ha selezionato automaticamente la **0.2.0** in tre prove. Dopo la prima installazione senza AMP e dopo l’aggiornamento dalla 0.1.0, ASM è ripartito in modalità locale. Dalla 0.2.0-beta.1 con AMP e Amazon già collegato, ASM ha conservato la registrazione e gli identificativi delle entità.

### Installazione manuale dallo ZIP

1. Dalla [pagina della versione 0.2.0](https://github.com/zampix1/alexa-surface-manager/releases/tag/0.2.0) scarica `alexa_surface_manager-0.2.0.zip` e `SHA256SUMS.txt`. Confronta l’impronta SHA-256 dello ZIP con quella nel file di testo. Se non coincidono, fermati.
2. Estrai lo ZIP e copia l’intera cartella `alexa_surface_manager` dentro `custom_components` nella configurazione di HA. Verifica che `custom_components/alexa_surface_manager/manifest.json` riporti `0.2.0`. Controlla la configurazione e riavvia HA.

### Dopo il riavvio

**Prima installazione.** Apri **Impostazioni → Dispositivi e servizi → Aggiungi integrazione** e cerca **Alexa Surface Manager**. In **Sito Amazon** scegli **Solo locale** oppure segui il capitolo 3.

**Dalla 0.2.0-beta.1.** Conserva la voce ASM. Se Amazon era collegato, verifica la sessione e rileggi il catalogo. Se usavi **Solo locale**, puoi continuare senza collegare Amazon.

**Dalla 0.1.0.** Conserva la voce esistente. ASM riparte in modalità locale. Usa **Riconfigura** per collegare Amazon da ASM, anche se AMP è già collegato.

- Se usavi una cartella personalizzata, confronta `ignore.yaml` e `semantic_devices.yaml` con quelli in `alexa_surface_manager/` nella configurazione di HA. Copia lì le regole che vuoi conservare, integrandole con quelle presenti. Tieni gli originali.
- In **Configura**, se richiesto, spunta **Ho verificato i file delle regole di ASM** dopo il confronto. Fino alla conferma restano bloccati il salvataggio delle regole e i comandi alle luci composte.
- Rivedi le automazioni che modificavano i tuoi file YAML o pubblicavano una singola entità. Ora le modifiche a quei file sono manuali. Per pubblicare dispositivi usa il tuo collegamento Smart Home. Riattiva le automazioni dopo aver controllato stanze e regole.

## 3. Collegare l'account giusto

In **Casa** premi **Apri Alexa Surface Manager** e scegli **Riconfigura** sulla voce esistente. Se stai aggiungendo ASM per la prima volta, parti direttamente dal punto 1.

1. In **Sito Amazon** scegli il sito del tuo account Alexa, per esempio **amazon.it**. Per rinnovare l’accesso usa lo stesso sito e lo stesso account.
2. Seleziona **Apri Amazon** in una nuova scheda. Per l’Italia accedi su `www.amazon.com` in italiano e il catalogo resta su `amazon.it`. Inserisci password e codici solo su Amazon.
3. Dopo l’accesso controlla l’inizio dell’indirizzo nella barra del browser. Deve corrispondere a quello indicato da ASM. Per l’Italia è `https://www.amazon.com/ap/maplanding?`. Se leggi `/ap/register` sei ancora in una pagina intermedia.
4. Quando l’inizio coincide, copia **tutto l’indirizzo**, anche se la pagina è vuota o mostra «Page Not Found» con un cane. Incollalo solo in **Indirizzo finale di Amazon** nella scheda ASM entro dieci minuti e premi **Invia**. Se il link scade o viene rifiutato, usa il nuovo link.
5. Torna in **Casa** e premi **Ricontrolla configurazione** se compare ancora. Leggi il catalogo per riconoscere i tuoi dispositivi.

### Se il collegamento non riesce

- **Il pannello chiede ancora di collegare Amazon.** Apri **Riconfigura** sulla voce ASM. **Configura** serve per le cartelle e le stanze.
- **L’indirizzo viene rifiutato.** Riparti dal nuovo link mostrato da ASM. Controlla l’inizio dell’indirizzo e copia anche tutto ciò che segue il punto interrogativo. Evita di riutilizzare un indirizzo precedente.
- **L’account è diverso.** Al rinnovo usa lo stesso sito e lo stesso account della registrazione esistente.

Tieni privati il link di accesso, l’indirizzo finale e i backup. Amazon registra ASM come dispositivo e HA conserva i dati per rinnovare l’accesso. **Anche una copia di prova di HA può modificare i gruppi reali dello stesso account.**

## 4. Leggere il catalogo per la prima volta

![Casa dopo il collegamento ad Amazon, prima della lettura del catalogo.](screenshots/first-use.png)

1. In **Casa** premi **Leggi dispositivi e stanze**. ASM verifica l’accesso quando serve e salva in HA l’elenco restituito da Alexa. Luci e assegnazioni restano invariate.
2. Controlla la data dell’ultima lettura e il numero di dispositivi e gruppi. Cerca un nome che conosci. Se riconosci una casa diversa, fermati e controlla l’account.
3. Premi **Confronta con Home Assistant**. ASM rilegge Alexa e salva il confronto tra stanze e aree. Una differenza può essere voluta.

Per aggiornare i dati usa **Aggiorna elenco** e **Ripeti confronto**. Se vedi **Analisi della sessione precedente**, i report sono storici anche se risalgono a pochi minuti fa. Dopo un riavvio rileggi dispositivi e stanze con l’account attuale. Se compare **Inventario incompleto**, controlla la connessione e ripeti la lettura.

Per un controllo più ampio premi **Avvia analisi completa** o **Aggiorna analisi**. Mentre i 35 passaggi sono in corso, un doppio clic non avvia una seconda analisi. Attendi l’esito prima di chiedere un’altra lettura in **Casa**.

## 5. Verificare il collegamento a Home Assistant

![In Dispositivi, il filtro Entità non trovata mostra la Luce libreria.](screenshots/device-filter.png)

In **Dispositivi** apri **Collegamento a Home Assistant**. Il filtro e la scheda usano i dati di questa installazione.

- **Entità trovata**. HA ha restituito uno stato.
- **Entità non disponibile**. HA conosce l’entità ma la segnala indisponibile o manca lo stato corrente.
- **Entità non trovata**. Alexa indica un’entità che qui manca sia negli stati sia nel registro.
- **Collegamento da verificare**. C’è un riferimento, ma mancano dati affidabili.
- **Nessun riferimento HA**. ASM non riconosce un collegamento ad HA.

La **Luce libreria** potrebbe provenire da un’altra installazione. Verificalo prima di rimuovere qualsiasi voce. **Azzera filtri** ripristina l’elenco completo.

## 6. Riconoscere il dispositivo

![La Lampada da lettura è nello Studio per Alexa. Home Assistant la chiama Lampada poltrona e la colloca in Biblioteca.](screenshots/device-card.png)

Cerca in **Casa** o **Dispositivi** il nome che pronunci. Puoi usare anche un altro nome della lampada, la stanza, il produttore o l’identificativo dell’entità HA. Premi **Apri dispositivo**. **Torna ai risultati** conserva la ricerca.

Confronta **Stanze e gruppi** con **Area**. Nell’esempio la lampada ha due nomi diversi. Verifica l’entità, il tipo e le funzioni indicate da Alexa per riconoscerla.

### Ci sono due nomi uguali

In **Dispositivi** seleziona **Nomi o alias in comune**. Distingui le voci per produttore, stanza ed entità collegata. **Solo da esaminare** comprende anche altri avvisi.

La lista guidata mostra fino a 10 risultati per pagina. Nell’editor trovi fino a 50 risultati e il filtro **Solo nomi duplicati**. La ricerca copre l’intero inventario caricato, anche quando arriva in blocchi da 250 righe.

Se ASM non distingue due voci, blocca le modifiche. Controllale nell’app Alexa, assegna nomi diversi a quelle che riconosci e rileggi l’elenco.

## 7. Capire quali luci potrebbero rispondere

![Simulazione della frase «Alexa, spegni le luci» nello Studio.](screenshots/room-simulation.png)

In **Stanze** scegli l’ambiente in cui parli. Controlla che compaia l’Echo che usi, poi verifica i gruppi inclusi nella stanza.

Seleziona **Alexa, spegni le luci** e premi **Simula**. La prova usa il catalogo salvato e lascia fermi i dispositivi.

- **Possibili destinatari** mostra due luci, **Lampada studio** e **Lampada da lettura**.
- **Esclusi dal comando diretto** spiega perché una voce resta fuori. Un gruppo può comunque includerla.
- **Dati insufficienti** indica dove serve un altro controllo.

Apri **Scheda** per la Lampada da lettura e verifica l’avviso su Biblioteca. Con **Torna alla stanza** puoi provare un’altra frase. Solo una prova con l’Echo conferma cosa succede davvero.

## 8. Spostare una lampada

![Spostamento della Lampada da lettura dallo Studio alla Biblioteca.](screenshots/room-move.png)

Hai portato la **Lampada da lettura** in Biblioteca, ma Alexa la include ancora fra le luci dello Studio. Prima di procedere controlla in **Stanze** che i due gruppi corrispondano agli ambienti giusti.

1. Apri la scheda della lampada e premi **Modifica nome o stanza su Alexa**.
2. In **Operazione** scegli **Sposta in un’altra stanza**.
3. Imposta **Stanza di partenza** su **Studio** e **Stanza di destinazione** su **Biblioteca**.
4. Premi **Prepara spostamento**. Controlla il dispositivo e le due stanze nella proposta.

Puoi fermarti qui. **Rivedi la coda** riapre la proposta se hai cambiato sezione. La modifica riguarda Alexa. L’area, gli identificativi e le automazioni in HA restano invariati.

## 9. Confermare o fermarsi

![Anteprima dello spostamento. Controlla la direzione Studio → Biblioteca.](screenshots/room-review.png)

1. Premi **Verifica anteprima** e controlla la proposta. Con più righe puoi trovare **Anteprima coda**.
2. Quando l’anteprima è valida, digita `EXECUTE` in maiuscolo senza spazi. Premi **Apri riepilogo finale**. Controlla nome, partenza e destinazione. Le voci sotto **Escluse dall’invio** restano fuori.
3. Per procedere premi **Conferma spostamento**. ASM aggiunge la lampada alla Biblioteca e verifica che sia presente prima di rimuoverla dallo Studio.

**Annulla** chiude il riepilogo, svuota il campo di conferma e conserva la bozza. **Scarta proposta** elimina la bozza.

L’anteprima vale una volta, al massimo cinque minuti. Scade prima se il piano raggiunge le 24 ore. Se ricarichi la pagina, rivedi la proposta e ripeti l’anteprima. Se l’invio si interrompe, controlla entrambe le stanze prima di riprovare.

## 10. Verificare lo spostamento

![Attività raccoglie gli esiti e i controlli disponibili.](screenshots/activity.png)

In **Attività**, quando la coda è vuota, **Vedi ultimo esito** mostra l’ultima esecuzione della sessione. Cerca **Verificato su Alexa**. In caso di dubbio premi **Rileggi le stanze** se disponibile, oppure aggiorna l’elenco in **Casa**.

- **Solo Biblioteca**. Lo spostamento è riuscito. Anche **Stanze ricontrollate** indica che una lettura successiva ha confermato il trasferimento.
- **Entrambe le stanze**. Controlla che la voce in Biblioteca sia quella giusta. Per finire il trasferimento rimuovi solo l’assegnazione allo Studio.
- **Solo Studio o nessuna delle due**. Verifica l’identità della lampada e la data della lettura. Se manca da entrambe, per collocarla in Biblioteca basta un’aggiunta.

Se nella coda c’erano altre modifiche, controlla ciascun esito. Per una singola rinomina, aggiunta o rimozione dall’esito incerto puoi trovare **Ricontrolla il dispositivo**.

## 11. Cambiare nomi e assegnazioni

### Scegliere l'operazione

Dalla scheda premi **Modifica nome o stanza su Alexa**. Per cambiare dispositivo usa **Cerca un altro dispositivo**. **Torna alla scheda iniziale** riapre il primo dispositivo.

- **Rinomina su Alexa** cambia il nome del dispositivo. In **Nuovo nome** scrivi un nome libero, poi premi **Prepara rinomina**.
- **Aggiungi a una stanza** conserva le altre appartenenze. Scegli la destinazione e premi **Prepara aggiunta**.
- **Rimuovi da una stanza** toglie una sola assegnazione. Scegli la partenza e premi **Prepara rimozione**. Il dispositivo rimane nel catalogo.
- **Sposta in un’altra stanza** unisce aggiunta e rimozione, come nell’esempio della Biblioteca.

Verifica l’anteprima e leggi il riepilogo prima di confermare. La [guida operativa](USO_QUOTIDIANO_IT.md#rinominare-o-spostare-un-dispositivo) descrive anche il percorso classico.

### Rinominare un gruppo

In **Stanze** cerca **Rinomina un gruppo Alexa**. Premi **Aggiorna gruppi**, scegli **Gruppo Alexa**, compila **Nuovo nome** e premi **Prepara la rinomina**. Dopo la conferma verifica il nome e i dispositivi assegnati. L’area in HA conserva il suo nome originale.

### Quando i nomi delle stanze sono diversi

Se HA chiama un ambiente «Sala di lettura» e Alexa lo chiama «Biblioteca», puoi mantenere entrambi i nomi. Nella pagina dell’integrazione apri **Configura → Avanzate → Corrispondenze tra stanze**. Inserisci **Area Home Assistant** e **Stanza Alexa** sulla stessa riga. Usa ogni area una volta sola. Salva e ripeti il confronto.

### Decidere cosa modificare

Se la collocazione è davvero sbagliata, in **Stanze** scegli da quale elenco partire.

- **Proponi stanze Alexa dalle aree di Home Assistant** suggerisce come cambiare le assegnazioni ai gruppi Alexa esistenti.
- **Proponi aree di Home Assistant dalle stanze Alexa** suggerisce le aree in HA. Verifica se l’entità eredita l’area dal dispositivo.

Se più aree corrispondono alla stessa stanza, decidi manualmente quale sia corretta. Ripeti il confronto dopo ogni intervento.

## 12. Abbinare un relè e una lampadina

![Per Lampada studio scegli il relè Alimentazione studio e la lampadina fisica Lampadina studio.](screenshots/composite-wizard.png)

Il relè dà corrente e la lampadina regola la luce. Per presentarli come una sola luce apri **Dispositivi → Abbina relè e lampadina**. Puoi farlo anche in modalità locale.

1. Scegli **Relè di alimentazione** e **Lampadina smart**. Verifica che il relè dia corrente proprio a quella lampadina. Se parti dalla scheda con **Prepara una luce composta**, controlla i campi già compilati.
2. Scegli come controllarla seguendo il capitolo 13. Verifica le funzioni rilevate. Per una lampadina con il solo bianco regolabile seleziona **Luminosità** e **Temperatura del bianco**.
3. In **ID della nuova luce** indica un terzo identificativo libero. Dopo `light.` usa minuscole, numeri e trattini bassi. Il nome per Alexa è quello che pronuncerai.
4. Premi **Genera anteprima YAML** e leggi gli avvisi. Puoi chiudere il modulo senza installare nulla.

## 13. Installare e provare la luce composta

### Scegliere come controllarla

**ASM con verifica tramite Home Assistant** usa gli stati di una singola lampadina registrata in HA, per esempio tramite Tuya o Zigbee. Scegli la lampadina fisica. Un gruppo o una luce virtuale non sono adatti.

**Lampadina Matter tramite gli stati di Home Assistant** richiede una lampadina registrata da Matter. Anche in questo caso ASM usa le informazioni di HA e deve restare attivo per comandare la luce.

**Con gli script di Home Assistant** richiede gli script elencati nell’anteprima. Verifica di averli già installati per l’accensione, lo spegnimento e ciascuna funzione scelta.

### Controllare i tre frammenti

Salva una copia dei file. Apri le tre sezioni dell’anteprima e integra a mano il codice nelle posizioni indicate. Mantieni le righe già necessarie agli altri dispositivi.

1. **Luce composta** definisce la nuova luce in HA. Se aggiorni una luce esistente conserva il suo ID e il suo `unique_id`.
2. **Relazione tra le entità** collega la luce, il relè e la lampadina in `alexa_surface_manager/semantic_devices.yaml`. Inserisci un solo abbinamento. Se hai scelto la verifica tramite HA conserva `ha_state_platform`.
3. **Esposizione ad Alexa** indica quale luce presentare. Esponi soltanto la luce composta. Se il relè o la lampadina sono già nel catalogo controlla da quale integrazione provengono.

Controlla la configurazione in HA prima di caricarla. Se hai dubbi su dove inserire un frammento, conserva l’anteprima e lascia invariati i file.

### Provare in sicurezza

Scegli un momento adatto. Parti con il relè spento e accendi la luce composta da HA. Con le modalità di verifica ASM attende che la lampadina torni a comunicare, fino a 120 secondi per Matter e 25 per le altre. Evita comandi ripetuti. Una richiesta valida di spegnimento annulla l’accensione in attesa.

Prova luminosità minima e massima, bianco caldo e freddo e, se previsto, colore. Osserva la luce, poi spegni e verifica anche il relè. Se manca una conferma, il relè potrebbe essere rimasto acceso.

### Perché leggo «Spenta» e «accesa» insieme?

![Lampada studio è spenta. La riga «Ultimo stato noto della lampadina» conserva la lettura precedente.](screenshots/light-status.png)

In **Dispositivi → Stato delle luci composte** premi **Aggiorna stato**. ASM legge Home Assistant senza inviare comandi. Confronta l’ora di **Lettura HA** con quella dell’ultimo riscontro.

- **Spenta** con alimentazione interrotta. Il relè ha tolto corrente. La riga sotto mostra l’ultimo riscontro della lampadina e il suo orario. Alla prima lettura questo dato può mancare.
- **In attesa di conferma.** Il relè è tornato acceso. Attendi la riconnessione e aggiorna lo stato. La lampadina può restare spenta anche con il relè acceso.
- **Stato stimato.** HA ha una stima. L’ultimo riscontro rimane separato.
- **Alimentazione incerta.** Controlla il relè in HA. Se il suo stato manca, è stimato o proviene da un ripristino, ASM ferma la richiesta di accensione. Puoi ancora chiedere lo spegnimento con un abbinamento valido.
- **Stato da verificare.** Il relè è acceso. Controlla che la lampadina si sia ricollegata alla rete.

Se la sezione manca, controlla il file `alexa_surface_manager/semantic_devices.yaml` nella configurazione di HA. La cartella dei report può trovarsi altrove. Serve un abbinamento con una luce principale, un relè e una lampadina. Se ASM segnala regole illeggibili, correggi il file e premi di nuovo **Aggiorna stato**.

ASM conserva l’ultimo riscontro in memoria tra le letture. Un riavvio o una riconfigurazione azzera questa memoria.

Se un comando sembra fallito, guarda la luce prima di riprovare. Un aggiornamento può arrivare in ritardo. Dopo la prova in HA controlla il catalogo Alexa e prova dall’Echo.

## 14. Trovare lo strumento giusto

![In Strumenti la ricerca «spegni le luci» restringe anche le voci dell’Indice completo.](screenshots/tool-index.png)

Cerca cosa vuoi fare, per esempio «doppioni», «spegni le luci» o «rele lampadina». Funzionano anche i nomi precedenti e i codici dei servizi. **Indice completo** rispetta la ricerca e i filtri. Usa **Azzera filtri** per rivedere tutte le voci.

Apri la scheda e controlla i requisiti e l’effetto. Alcuni strumenti leggono e salvano un report, altri preparano un piano o simulano una modifica. Le voci informative indicano dove procedere.

Per un controllo esteso cerca **Analisi completa**. I 35 passaggi comprendono controlli facoltativi. Se manca la relativa configurazione, consulta i risultati disponibili. Per i dispositivi con stato sconosciuto verifica il collegamento in HA.

## 15. Un dispositivo manca su Alexa

### Prima controlla Home Assistant

Assicurati che l’entità esista, sia disponibile e funzioni in HA. Verifica quale collegamento Smart Home la presenta ad Alexa. Se usi più installazioni, apri quella da cui la condividi.

### Poi controlla cosa viene presentato

- **Strumenti → Esposizione e YAML** mostra i controlli del file `alexa.yaml`. Se usi questo metodo, verifica filtri, nomi ed entità incluse. Per le correzioni segui il capitolo 18.
- **Strumenti → Compatibilità Alexa** simula come apparirebbero i dispositivi e come verrebbero interpretati i comandi. I dispositivi restano fermi.
- **Strumenti → Ricerca Alexa (AASKA)** serve se usi la relativa skill. Inserisci il suo identificativo in **Skill ID**. **Esegui una prova** prepara la richiesta senza avviare la ricerca su Amazon.

### Infine controlla cosa Alexa ha aggiunto

Dopo aver caricato il filtro corretto, avvia la ricerca dei dispositivi con il tuo collegamento abituale. Torna in **Casa** e aggiorna l’elenco. Cerca il dispositivo e controlla nome, tipo, stanza e funzioni. L’accettazione della richiesta di ricerca da parte di Amazon non garantisce che il dispositivo sia entrato nel catalogo. Se compare due volte, verifica la provenienza di entrambe le voci.

## 16. Leggere, conservare e confrontare i report

In **Attività** filtra per **Da verificare**, **Modifiche**, **Simulazioni** o **Report**. **Vai allo storico** permette di consultare le versioni precedenti. Il pannello riceve fino a otto versioni per tipo. Controlla sempre la data, soprattutto quando l’ultima lettura è fallita.

### Cosa è cambiato?

1. Salva una lettura in **Casa** prima dell’intervento e aggiorna l’elenco dopo.
2. In **Attività** premi **Scegli le versioni**. Seleziona le due letture in ordine di tempo e premi **Confronta le versioni**.
3. Se ASM rileva differenze, usa **Vedi le differenze**. Se ASM salta il confronto, riprova dopo due letture complete.

### Esportare o fare pulizia

**Esporta CSV** e **Esporta Markdown** aprono gli strumenti per salvare in HA l’ultimo confronto con Home Assistant. Puoi usare il primo per un foglio di calcolo e il secondo per leggere il testo. Conserva gli originali in privato.

**Anteprima pulizia** apre lo strumento che elenca i report da eliminare. Verifica l’elenco e conserva i report necessari per ricostruire o annullare una modifica. Il pannello si ferma alla simulazione. La cancellazione tramite `prune_reports` è definitiva e si può eseguire solo nella cartella `alexa_surface_manager/` o nelle sue sottocartelle.

## 17. Recuperare una modifica

### Tornare alla situazione precedente

Dopo una modifica diretta dalla coda aggiorna l’elenco e prepara l’operazione inversa. Ogni nuova proposta richiede un’anteprima e una conferma.

- **Rinomina**. Scegli lo stesso dispositivo o gruppo con il nome attuale e indica il nome precedente, se ancora libero.
- **Aggiunta**. Rimuovi soltanto l’appartenenza appena creata.
- **Rimozione**. Aggiungi di nuovo il dispositivo alla stanza di origine.
- **Spostamento**. Se la lampada risulta soltanto in Biblioteca, spostala dalla Biblioteca allo Studio. Se è ancora presente in entrambe, verifica lo Studio e rimuovila solo dalla Biblioteca.

### Simulare il ripristino da un report

Per alcune correzioni e assegnazioni di area eseguite tramite un piano, apri **Attività → Scegli il report**. Seleziona un report con operazioni recuperabili e premi **Simula il ripristino**. Controlla il file indicato e le modifiche proposte. Se cambi report, ripeti la simulazione.

Il pannello mostra cosa si potrebbe recuperare. L’esecuzione richiede il servizio HA dedicato e riguarda soltanto le operazioni riuscite e reversibili del report.

**Operazioni irreversibili.** ASM non può ritirare una ricerca avviata su Amazon, ricreare dispositivi o gruppi eliminati o recuperare report cancellati. Ripristinare un backup di HA non annulla le operazioni già inviate ad Amazon.

## 18. File e servizi avanzati

### Quale file stai modificando?

Se usi `alexa.yaml`, in **Strumenti** cerca **Prepara le modifiche ad alexa.yaml**, poi **Mostra le modifiche ad alexa.yaml**. Premi **Simula** e leggi il confronto. Salva una copia, riporta a mano solo le modifiche desiderate, verifica la configurazione in HA e ripeti il controllo. Anche le variazioni di `room_name_map` in `configuration.yaml` sono manuali.

I servizi di ASM possono salvare due file YAML nella cartella fissa `alexa_surface_manager/` della configurazione HA.

- `ignore.yaml` contiene le esclusioni dai controlli. Ignorare una voce lascia il dispositivo in Alexa.
- `semantic_devices.yaml` descrive le relazioni tra componenti, comprese le luci composte.

Prima di sostituire un file di regole esistente ASM ne salva una copia. Per recuperarla cerca `backup_path` nel report. Cambiare **Configura → Avanzate → Cartella dei report** lascia le regole al loro posto e i vecchi report nella cartella originale. Scegli una cartella privata fuori da `www`.

### Chiamate dirette da Home Assistant

Leggi la scheda nel [riferimento dei servizi](RIFERIMENTO_SERVIZI_IT.md) prima di intervenire. Inizia con `execute` disattivato. Alcuni servizi richiedono anche `confirm`. Altri, compreso `rollback_apply_report`, possono eseguire modifiche con il solo `execute`. La parola `EXECUTE` appartiene alla coda del pannello.

L’impronta `expected_source_hash` permette di controllare che il piano sia quello esaminato. È obbligatoria per eseguire `physical_changes` in un piano di riparazione. Se cambia, rigenera il piano e rileggi l’anteprima.

## 19. Quando qualcosa non torna

### Pannello assente o accesso negato

Accedi come amministratore e apri ASM dalla barra laterale di HA. Sostituisci eventuali vecchi preferiti che puntano alla pagina HTML interna. Se compare il pulsante **Riprova ad aprire il pannello**, usalo dopo aver verificato l’accesso. Se la voce manca, controlla che l’integrazione sia attiva e leggi gli errori di avvio in HA.

### Accesso ad Amazon scaduto

Scegli **Riconfigura** sulla voce ASM. Accedi con lo stesso account e sito Amazon. Se Amazon limita le richieste, attendi prima di aggiornare l’elenco.

### Un pulsante manca o rimane disabilitato

- Se vedi **Apri Dispositivi e servizi**, controlla se ASM è configurato solo in YAML. Aggiungi l’integrazione riportando cartella e stanze in **Avanzate**. Se la voce esiste già, riattivala.
- Se l’inventario è incompleto o storico, ripeti la lettura in **Casa**.
- Se esiste già una proposta, apri **Rivedi la coda** e controllala prima di prepararne un’altra.
- Se due voci sono indistinguibili, assegna nomi diversi nell’app Alexa e aggiorna l’elenco.
- Se l’anteprima è scaduta, controlla il piano e premi **Ripeti anteprima**. Dopo 24 ore prepara una nuova proposta.

### Un sensore o un comando risulta incerto

Cerca in **Attività** il report che alimenta il sensore. Se manca, esegui il controllo corrispondente. Se Alexa mostra il dispositivo ma il comando fallisce, verifica in ordine la disponibilità in HA, le funzioni dichiarate nella scheda, il gruppo dell’Echo e infine il comando pronunciato.

## 20. Privacy, disinstallazione e limiti

### Proteggere i dati della casa

Riserva il pannello agli amministratori di fiducia e usalo su una rete protetta. Gli utenti che vedono le entità diagnostiche di HA possono leggerne stati e conteggi. I report possono contenere nomi e identificativi anche dopo una semplice lettura. Per chiedere assistenza prepara un esempio fittizio. Tieni privati report, schermate reali, link di accesso e credenziali.

### Disattivare o rimuovere ASM

In **Impostazioni → Dispositivi e servizi** puoi disabilitare o rimuovere la voce. Rimuovendola, ASM chiede ad Amazon di revocare la registrazione. Se la richiesta fallisce, controlla gli avvisi di HA e i dispositivi registrati su Amazon. Rimuovi solo la registrazione inutilizzata che riconosci. I file locali restano sul disco.

Se il pannello e i servizi restano attivi, cerca una dichiarazione esplicita di `alexa_surface_manager` in `configuration.yaml`. Questa configurazione può riprendere il controllo quando disabiliti quella creata nell’interfaccia.

### Limiti delle verifiche

Le interfacce private di Amazon possono cambiare. Una sessione valida conferma l’accesso. Per confermare il risultato di una modifica rileggi il catalogo. Per sapere cosa succede davvero in una stanza serve una prova sul posto.

Consulta la [matrice dei comandi](MATRICE_COMANDI_IT.md) per trovare un percorso e la [verifica del pannello](VERIFICA_PANNELLO_IT.md) per distinguere i controlli simulati dalle prove eseguite.

## 21. Glossario

- **Entità**. Una funzione controllabile o leggibile in Home Assistant. Una lampadina può avere anche entità per il consumo e la qualità del collegamento.
- **Dispositivo Alexa**. La voce che compare nel catalogo Amazon. Un dispositivo virtuale può rappresentare più entità HA, come un interruttore e una lampadina.
- **Area e stanza**. L’area descrive la collocazione in HA. La stanza Alexa è un gruppo che può includere anche l’Echo a cui parli.
- **Esposizione**. La scelta delle entità che HA presenta tramite il collegamento Smart Home. La ricerca di Alexa prova ad aggiungerle al catalogo.
- **Inventario**. Una lettura del catalogo a una data precisa. Aggiornarla permette di verificare un cambiamento.
- **Anteprima**. Il controllo della proposta prima di inviarla. La coda conserva le azioni selezionate per il riesame.
- **Ripristino**. Un’operazione inversa o il recupero di un file da una copia di sicurezza. Dipende da cosa è stato modificato.

## 22. Scheda rapida

### Voglio solo capire cosa succede

1. In **Casa** leggi i dispositivi e confrontali con HA.
2. Cerca il dispositivo, apri la scheda e controlla nome, tipo e stanza.
3. In **Stanze** scegli l’ambiente dell’Echo e premi **Simula**. A questo punto puoi fermarti.

### Ho individuato una stanza sbagliata

1. Apri **Modifica nome o stanza su Alexa** e scegli **Sposta in un’altra stanza**.
2. Controlla partenza e destinazione, prepara lo spostamento e verifica l’anteprima.
3. Conferma solo quando il riepilogo è corretto. Per fermarti usa **Annulla**.
4. In **Attività** apri **Vedi ultimo esito**. Se il risultato è incerto, controlla entrambe le stanze prima di riprovare.
