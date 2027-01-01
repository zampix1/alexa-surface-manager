# Usare Alexa Surface Manager

**[0.2.0 · Candidata al rilascio](RELEASE_NOTES_0.2.0.md).** Se hai installato
la [versione 0.1.0](https://github.com/zampix1/alexa-surface-manager/blob/0.1.0/docs/USO_QUOTIDIANO_IT.md),
segui la guida di quella versione. Per passare alla 0.2.0 leggi prima
[installazione e aggiornamento](MANUALE_UTENTE_IT.md#2-installazione-e-aggiornamento).

| Che cosa vuoi fare? | Da dove partire |
|---|---|
| Collegare Amazon o restare in locale | [Al primo avvio](#al-primo-avvio) |
| Capire perché si spengono due lampade insieme | [Vista guidata](#vista-guidata) |
| Verificare se una voce di Alexa esiste anche qui | [Filtro di Home Assistant](#trovare-un-dispositivo-e-controllare-la-stanza) |
| Cambiare nome o stanza su Alexa | [Modifica di un dispositivo](#rinominare-o-spostare-un-dispositivo) |
| Controllare se una modifica è riuscita | [Attività e recupero](#ritrovare-un-esito-o-un-vecchio-comando) |
| Capire perché Alexa non vede un dispositivo | [Esposizione e ricerca](#scegliere-che-cosa-esporre) |
| Presentare un relè e una lampadina come una sola luce | [Luce composta](#come-preparare-una-luce-composta) |

## Al primo avvio

Accedi come amministratore di Home Assistant (HA) e apri **Alexa Surface
Manager** (ASM) dalla barra laterale. Se usavi un preferito alla pagina
HTML interna, sostituiscilo con l’indirizzo del pannello aperto da HA.

Il pannello segue il tema chiaro o scuro di HA e, se manca la preferenza,
quello del dispositivo. In **Casa**, se leggi «Analisi della sessione
precedente», scegli **Leggi dispositivi e stanze** prima di usare i dati.
«Solo da esaminare» comprende anche possibili omonimi. Il conteggio può
quindi superare il numero di differenze tra stanze e aree.

### Se vedi «Controlla il collegamento ad Alexa»

Con **Solo locale** puoi già aprire **Attività → Vai allo storico** per
consultare i report salvati o preparare una luce in **Dispositivi**.
Al primo avvio lo storico può essere vuoto.
[Vedi Casa in modalità locale](screenshots/local-mode.png).

Per leggere il catalogo Alexa serve il collegamento Amazon di ASM.
Alexa Media Player (AMP) è facoltativo e mantiene il proprio accesso.
Anche una seconda installazione di HA può modificare i gruppi reali dello
stesso account Amazon.

1. Premi **Apri Alexa Surface Manager** e scegli **Riconfigura** sulla voce
   esistente. Se la configurazione è solo in YAML, scegli **Apri Dispositivi
   e servizi → Aggiungi integrazione** e cerca **Alexa Surface Manager**.
   Riporta in **Avanzate** cartella dei report e corrispondenze tra stanze.
   Se c’è già una voce disabilitata, riattivala.
2. Scegli il sito dell’account Alexa e segui i
   [passaggi per collegare Amazon](MANUALE_UTENTE_IT.md#3-collegare-laccount-giusto).
   Per **amazon.it** è previsto l’accesso su `www.amazon.com` in italiano.
   Inserisci password e codici solo su Amazon. Incolla l’intero indirizzo
   finale solo nel modulo di ASM entro dieci minuti.
3. Torna in **Casa**. Se vedi ancora l’avviso, premi **Ricontrolla
   configurazione**. Quando appare **Leggi dispositivi e stanze**, puoi
   [leggere il catalogo](screenshots/first-use.png).

Se l’accesso scade, scegli **Riconfigura** e usa lo stesso account e sito.
Se Amazon limita le richieste, attendi prima di riprovare. Tieni privati
link di accesso, indirizzi finali, backup e report.

### Se hai aggiornato dalla 0.1.0

Conserva la voce esistente. Si avvia in modalità locale anche se prima
usavi AMP. Prima di riattivare le automazioni controlla le
[regole di ASM](#dove-sono-i-file-delle-regole), aggiorna le vecchie chiamate
ai servizi e rigenera i piani. Per tornare alla versione precedente serve
il backup completo, compreso AMP. La [guida alla migrazione](../MIGRATION.md#upgrading-from-010)
descrive anche il ripristino.

## Vista guidata

Al primo accesso ASM si apre in **Casa**. Se trovi **Panoramica**, premi
**Vista guidata**. Puoi tornare alle tre modalità con **Vista classica**.
Il browser ricorda la scelta quando il salvataggio locale è consentito.

### Perché Alexa spegne anche un’altra luce?

1. In **Casa** premi **Leggi dispositivi e stanze** o **Aggiorna elenco**.
   Controlla la data dell’ultima lettura, i nomi e i gruppi. Se riconosci
   un’altra casa o leggi **Inventario incompleto**, fermati e verifica
   l’account e la connessione.
2. Premi **Confronta con Home Assistant** o **Ripeti confronto**. ASM
   rilegge Alexa e salva in HA il confronto fra gruppi Alexa e aree HA.
   Cerca la lampada e premi **Apri dispositivo**. Nella
   [scheda di esempio](screenshots/device-card.png) Alexa conosce
   **Lampada da lettura** nello Studio. HA la chiama **Lampada poltrona**
   e la colloca in Biblioteca.
3. In **Stanze** scegli **Studio** e controlla che tra gli assistenti
   compaia l’Echo a cui parli. Seleziona **Alexa, spegni le luci** e
   premi **Simula**. La [simulazione](screenshots/room-simulation.png)
   trova due possibili destinatari, **Lampada studio** e **Lampada da lettura**.

La simulazione usa l’elenco salvato e lascia le luci come sono. Puoi
fermarti qui. Se hai trasferito davvero la lampada, puoi
[correggere la stanza](#rinominare-o-spostare-un-dispositivo).
Se i nomi diversi indicano lo stesso luogo, conserva entrambi e
[abbina le stanze](#quando-la-stanza-e-larea-hanno-nomi-diversi).

### Trovare un dispositivo e controllare la stanza

Apri **Dispositivi** e cerca un nome, alias, produttore, stanza o ID
dell’entità. Un’entità è la voce con cui HA mostra o controlla una
funzione. Per esempio, una lampadina può avere una voce per la luce
e un’altra per il consumo.

Il filtro **Collegamento a Home Assistant** e la riga **Collegamento**
della scheda mostrano lo stesso stato. Il controllo riguarda
l’installazione di HA che stai usando.

| Stato | Che cosa controllare |
|---|---|
| **Entità trovata** | HA ha fornito uno stato. Se il comando fallisce, verifica che il dispositivo risponda in HA. |
| **Entità non disponibile** | HA la conosce ma la segnala indisponibile o manca lo stato corrente. Controlla alimentazione e connessione. |
| **Entità non trovata** | Il riferimento di Alexa manca sia negli stati sia nel registro locale. Verifica una rinomina o un’altra installazione prima di rimuovere qualcosa. |
| **Collegamento da verificare** | C’è un riferimento ma i dati sono insufficienti. Ripeti la lettura e controlla l’ID in HA. |
| **Nessun riferimento HA** | ASM non riconosce un riferimento a HA. Controlla se il dispositivo arriva da un’altra integrazione o direttamente dal produttore. |

Nell’[esempio con Entità non trovata](screenshots/device-filter.png) c’è un
risultato, **Luce libreria**. Alexa può ancora gestirla tramite un’altra
installazione. Premi **Apri dispositivo** e confronta l’ID con quello
dell’installazione che la condivide. **Torna ai risultati** mantiene i
filtri. Se non trovi una voce, premi **Azzera filtri** per cancellare
anche il testo di ricerca e ripartire dall’elenco completo.

La vista guidata mostra **10 dispositivi per pagina**. Il modulo di modifica
ne mostra **50**. Per gli elenchi lunghi, ASM carica i dati in blocchi da
**250**. Attendi che il caricamento finisca per cercare in tutte le pagine.

### Distinguere due luci con lo stesso nome

Seleziona **Nomi o alias in comune** e, se serve, scegli **Luce** in
**Tipo Alexa**. Controlla produttore, stanza, entità e altri nomi disponibili.
**Solo da esaminare** include anche altri avvisi. Se ASM non riesce a
distinguere le voci, la modifica è bloccata. Verifica la provenienza
nell’app Alexa e assegna nomi diversi solo ai dispositivi che riconosci.
Aggiorna l’elenco prima di riprovare.

### Capire cosa potrebbe accendersi

In **Stanze** controlla i gruppi inclusi e i percorsi indicati sotto i nomi.
Una luce raggiungibile da due gruppi può comparire più volte nell’analisi.
Solo una prova con l’Echo conferma come risponde davvero.

Se una tapparella compare tra le luci, premi **Scheda** e controlla il
tipo e le funzioni indicate da Alexa. Con **Torna alla stanza** confronta
la stessa stanza con **Alexa, alza le tapparelle**. Se compare **Dati
insufficienti**, verifica le voci interessate prima di cambiarle.

### Quando la stanza e l’area hanno nomi diversi

In **Impostazioni → Dispositivi e servizi → Alexa Surface Manager** scegli
**Configura → Avanzate → Corrispondenze tra stanze**. Scrivi sulla stessa
riga i due nomi, per esempio «Sala di lettura» in **Area Home Assistant**
e «Biblioteca» in **Stanza Alexa**. Usa ogni area una volta sola.
**Corrispondenze in JSON** permette di modificare la stessa mappa.
Modifica un formato alla volta.

Salvando le opzioni, ASM si ricarica. Le anteprime in sospeso scadono
e le letture precedenti diventano storiche. Ripeti la lettura e il
confronto in **Casa**. La corrispondenza aiuta ASM a interpretare le
assegnazioni. I nomi in Alexa e in HA restano quelli originali.

## Rinominare o spostare un dispositivo

In **Dispositivi** apri la scheda e premi **Modifica nome o stanza su Alexa**.
Nella vista classica scegli **Risolvi → Applica → Gestisci un dispositivo Alexa**.
Controlla **Dispositivo Alexa** e le stanze attuali. **Cerca un altro
dispositivo** riapre la scelta. Se cambi dispositivo, **Torna alla scheda
iniziale** riapre il primo.

| In **Operazione** scegli | Poi completa la proposta |
|---|---|
| **Rinomina su Alexa** | Scrivi un nome libero in **Nuovo nome**. Premi **Prepara rinomina**. |
| **Aggiungi a una stanza** | Scegli la destinazione e premi **Prepara aggiunta**. Le altre assegnazioni restano attive. |
| **Sposta in un’altra stanza** | Scegli partenza e destinazione, poi premi **Prepara spostamento**. |
| **Rimuovi da una stanza** | Scegli la partenza e premi **Prepara rimozione**. Il dispositivo resta nel catalogo Alexa. |

Nel [modulo di spostamento](screenshots/room-move.png) la
**Lampada da lettura** parte dallo **Studio** e va in **Biblioteca**.
La coda conserva la proposta. Se cambi sezione, premi **Rivedi la coda**.

1. Premi **Verifica anteprima**. Controlla che il nome e la direzione
   **Studio → Biblioteca** siano corretti. Nell’[anteprima verificata](screenshots/room-review.png)
   leggi anche l’ora di scadenza.
2. Se vuoi procedere, digita `EXECUTE` in maiuscolo senza spazi e premi
   **Apri riepilogo finale**. Puoi ancora premere **Annulla**. La bozza
   rimane in coda e il campo di conferma si svuota. Per eliminare la bozza
   usa **Scarta proposta**.
3. **Conferma spostamento** invia la modifica ad Alexa. ASM aggiunge la
   lampada alla Biblioteca e verifica che sia presente prima di toglierla
   dallo Studio. HA conserva nomi, entità e aree.

Se la pagina si chiude durante l’invio, rileggi entrambe le stanze
prima di riprovare. Un’interruzione può avvenire tra i due passaggi.

### Ritrovare un esito o un vecchio comando

Apri [Attività](screenshots/activity.png). Con una bozza presente trovi
**Rivedi la coda**. A coda vuota, **Vedi ultimo esito** mostra l’ultima
esecuzione della sessione. Cerca **Verificato su Alexa**.

- Per uno spostamento incerto premi **Rileggi le stanze**, se disponibile,
  oppure aggiorna l’elenco in **Casa**. **Stanze ricontrollate** indica
  che una lettura successiva ha confermato il trasferimento. L’esito
  iniziale rimane visibile.
- Dopo una singola rinomina, aggiunta o rimozione dall’esito incerto
  puoi trovare **Ricontrolla il dispositivo**. Se il risultato desiderato
  è già presente, fermati.
- Per confrontare un prima e un dopo servono due letture distinte.
  Premi **Scegli le versioni**, selezionale in ordine di tempo e premi
  **Confronta le versioni**. Se compaiono cambiamenti, apri **Vedi le
  differenze**. Se il confronto è stato saltato, ripeti la lettura.
- **Vai allo storico** apre le versioni precedenti dei report. Per
  alcune correzioni o assegnazioni di area puoi usare **Scegli il report**
  e **Simula il ripristino**. Controlla il nome del file e ripeti la prova
  se cambi report. Il pannello si ferma alla simulazione.

### Riportare la lampada nello Studio

Le modifiche dirette già inviate richiedono una
[nuova operazione](MANUALE_UTENTE_IT.md#tornare-alla-situazione-precedente).
Dopo una lettura aggiornata scegli cosa fare in base alla posizione attuale.

| Dove compare la lampada? | Per completare lo spostamento | Per tornare allo Studio |
|---|---|---|
| Solo Biblioteca | Lo spostamento è riuscito. | Spostala dalla Biblioteca allo Studio. |
| In entrambe | Verifica la Biblioteca e rimuovi la lampada solo dallo Studio. | Verifica lo Studio e rimuovi la lampada solo dalla Biblioteca. |
| Solo Studio | Controlla l’esito e prepara una nuova proposta se serve. | È già al suo posto. |
| In nessuna delle due | Verifica la lampada e aggiungila alla Biblioteca. | Verifica la lampada e aggiungila allo Studio. |

### Rinominare una stanza Alexa

In **Stanze → Rinomina un gruppo Alexa** premi **Aggiorna gruppi**.
Scegli **Gruppo Alexa**, scrivi **Nuovo nome** e premi **Prepara la rinomina**.
Rivedi l’anteprima e il riepilogo. Dopo **Conferma rinomina** aggiorna
l’elenco e verifica il nome e i dispositivi assegnati. Se hai configurato
una corrispondenza tra stanze, controlla anche quella.

## Come confermare una proposta

Per una sola lampada segui la [procedura guidata](#rinominare-o-spostare-un-dispositivo).
Per più proposte apri **Vista classica → Risolvi → Applica → Piani operativi**.

1. Controlla quante righe stai scegliendo. **Seleziona le 5 mostrate**
   prende solo quelle cinque. **Seleziona tutte le 15 filtrate** include
   anche le altre dieci. Se hai già una bozza, rivedila prima di unirle.
2. Con **Vai alla coda** controlla ogni destinatario e premi **Anteprima
   coda**. Puoi inviare rinomine di gruppi o dispositivi e modifiche alle
   assegnazioni. Controlla a parte le proposte **Escluse dall’invio**.
3. Per procedere digita `EXECUTE`, premi **Apri riepilogo finale** e
   rileggi tutte le azioni prima di confermare. Poi aggiorna l’elenco
   e verifica gli esiti uno per uno.

L’anteprima è monouso. Vale al massimo cinque minuti e scade prima se
il piano raggiunge le 24 ore. Se ricarichi la pagina o cambia la proposta,
ripeti l’anteprima. Se il piano è scaduto, aggiorna l’analisi e rigeneralo.

## Scegliere che cosa esporre

Esporre un’entità significa presentarla ad Alexa tramite il tuo
collegamento Smart Home. Se una lampada manca dal catalogo, controlla
prima che esista e funzioni in HA. Verifica quale integrazione la condivide.
Se usi una schermata di configurazione per scegliere le entità, controlla
lì le inclusioni e le esclusioni. Per consultare inventario e stanze
puoi lasciare assente `alexa.yaml`.

### Se usi alexa.yaml

In **Strumenti** puoi cercare le voci seguenti anche con i codici dei
servizi. **Indice completo** rispetta la ricerca e i filtri. Se non trovi
una voce, usa **Azzera filtri**. Aprire la scheda lascia tutto invariato.
[Vedi un esempio di ricerca](screenshots/tool-index.png).

1. Cerca **Verifica cosa HA espone ad Alexa** e premi **Esegui controllo**.
   Controlla cosa propone il filtro, inclusi i nomi e le voci escluse.
2. Cerca **Prepara le modifiche ad alexa.yaml** e premi **Prepara piano**.
   Rivedi le voci. Se scegli solo alcune proposte, in coda usa **Prepara
   il piano di esposizione**.
3. Cerca **Mostra le modifiche ad alexa.yaml** e premi **Simula**. Verifica
   quale piano e quale file sono stati letti. Se ci sono modifiche, in
   **Modifiche al file Alexa** trovi la riga originale e quella nuova.
   Il segno `-` indica le righe da togliere e `+` quelle da aggiungere.
   Se il confronto è troppo lungo, scegli meno voci e ripeti l’anteprima.
4. Salva una copia del file. Riporta a mano solo le modifiche volute,
   senza copiare i segni del confronto. Mantieni i rientri. Se il file è
   cambiato nel frattempo, riparti dal controllo.
5. Verifica la configurazione in HA prima di caricarla. Se ci sono errori,
   ripristina la copia e ricontrolla. Dopo il caricamento ripeti il controllo
   dell’esposizione.

`apply_alexa_yaml_plan` produce solo un confronto. ASM rifiuta l’esecuzione
anche se confermata. Anche le modifiche a `room_name_map` in
`configuration.yaml` sono manuali. Rimuovi dalle vecchie automazioni le
richieste di scrittura di questi file e le richieste `adopt_ha_entity`.
Rigenera i piani precedenti prima di riutilizzarli.

### Verificare che Alexa abbia aggiunto il dispositivo

Avvia la ricerca con il collegamento Smart Home che usi abitualmente.
Torna in **Casa**, aggiorna l’elenco e cerca la nuova voce. Controlla
nome, tipo, stanza e funzioni. Alexa può accettare una richiesta di ricerca
anche se il dispositivo resta assente. Se compare due volte, verifica
quali integrazioni lo presentano.

**Strumenti → Compatibilità Alexa** mostra simulazioni. Se usi la skill
AASKA, in **Ricerca Alexa (AASKA)** inserisci **Skill ID** anche per
**Esegui una prova**. Questa prova prepara la richiesta senza avviare una
ricerca su Amazon.

### Dove sono i file delle regole?

I due percorsi sono fissi e partono dalla cartella di configurazione di HA.

| File | Che cosa contiene |
|---|---|
| `alexa_surface_manager/ignore.yaml` | Esclusioni dai controlli. I dispositivi restano nel catalogo Alexa. |
| `alexa_surface_manager/semantic_devices.yaml` | Relazioni fra componenti, comprese le luci composte. |

Se nella 0.1.0 avevi una cartella personalizzata, confronta i file originali
con quelli nei percorsi fissi. Conserva una copia e trasferisci a mano le
regole che ti servono, mantenendo quelle già presenti. In **Configura**,
se richiesto, spunta **Ho verificato i file delle regole di ASM** dopo il
confronto. Fino alla conferma restano sospesi il salvataggio delle regole e
i comandi alle luci composte. Con una configurazione solo in YAML, dopo la
verifica ripristina la cartella predefinita oppure crea una voce con le
impostazioni desiderate.

**Configura → Avanzate → Cartella dei report** cambia dove ASM salva
i nuovi report. I file precedenti restano nella posizione originale.
Scegli una cartella privata, fuori da `www` e dalle sue sottocartelle.
Se in passato hai salvato report in una cartella pubblica, trasferiscili
in una posizione privata e controlla eventuali copie o link condivisi.

Nei servizi ometti i percorsi personalizzati `ignore_path` e
`semantic_policy_path`. Solo `apply_policy` e `apply_semantic_policy`
possono salvare rispettivamente i due file YAML indicati sopra. Prima di
sostituire un file esistente, ASM ne salva una copia. Per recuperarla
cerca `backup_path` nel report. Controlla sempre l’anteprima. Le chiamate
dirette seguono le conferme indicate nel
[riferimento dei servizi](RIFERIMENTO_SERVIZI_IT.md).

## Come preparare una luce composta

### Abbinare un relè e una lampadina smart

In **Dispositivi** premi **Abbina relè e lampadina**. Puoi anche aprire
la scheda della luce e scegliere **Prepara una luce composta**. Nella
vista classica, in **Strumenti avanzati → Strumenti**, cerca
**Prepara il codice per una luce composta** e premi
**Scegli le entità**. Puoi generare il codice anche prima di leggere Alexa.

1. Scegli il relè che alimenta la lampadina e la lampadina fisica che
   riceve corrente. Verifica gli identificativi. Se cominci da una luce
   già composta, scegli comunque la lampadina fisica.
2. In **Come vuoi controllare la luce?** scegli un solo metodo. Il
   [modulo di esempio](screenshots/composite-wizard.png) usa **ASM con
   verifica tramite Home Assistant**. Per la modalità con script verifica
   che siano installati tutti gli script indicati.
3. Controlla le funzioni. **Da verificare** indica informazioni insufficienti.
   Se lasci vuote tutte le caselle ASM usa il rilevamento automatico.
   Per il solo bianco regolabile scegli a mano **Luminosità** e **Temperatura
   del bianco** e lascia **Colore** deselezionato.
4. Per una nuova luce scegli un ID libero che inizi con `light.` e sia
   diverso dagli altri due. Indica il nome che pronuncerai, per esempio
   «Lampada studio».
5. Premi **Genera anteprima YAML**. Se compare **Piano bloccato**, correggi
   gli identificativi o il metodo di controllo indicato. Dopo ogni cambio
   genera una nuova anteprima.

**L’anteprima lascia invariati i file e i dispositivi.**
Per l’installazione salva una copia dei file e integra a mano i tre
frammenti nelle posizioni indicate. **Luce composta** definisce la luce
in HA. **Relazione tra le entità** collega i tre ID in
`alexa_surface_manager/semantic_devices.yaml`. **Esposizione ad Alexa**
presenta la luce composta. Tieni esclusi i due componenti e verifica che
altre integrazioni non li presentino separatamente. Controlla la
configurazione in HA prima di caricarla.

### Come leggere lo stato di una luce composta

Apri **Dispositivi → Stato delle luci composte** e premi **Aggiorna stato**.
La lettura consulta i dati di HA senza accendere la luce.
[Nell’esempio](screenshots/light-status.png) il relè ha interrotto la
corrente. Il titolo dice **Spenta** e la riga sotto ricorda che la
lampadina era accesa prima del distacco. Confronta gli orari delle due righe.

| Cosa vedi | Che cosa fare |
|---|---|
| **In attesa di conferma** | Il relè è acceso. Attendi che la lampadina si ricolleghi e aggiorna lo stato. |
| **Accesa** o **Spenta** con **Ultimo riscontro HA** | HA ha ricevuto un aggiornamento dopo il ritorno della corrente. Verifica il risultato a vista. |
| **Stato stimato** | Il valore è una stima. Leggi separatamente l’ultimo riscontro, se disponibile. |
| **Stato da verificare** | La lampadina non comunica il suo stato. Controlla la connessione. |
| **Alimentazione incerta** | Controlla il relè in HA. Se il suo stato è assente, stimato o ripristinato, ASM blocca l’accensione. |

Se la sezione manca o le regole risultano illeggibili, controlla il
[file degli abbinamenti](#dove-sono-i-file-delle-regole). Serve una
sola relazione per quella luce, quel relè e quella lampadina. L’ultimo
riscontro osservato resta in memoria fino al riavvio o alla riconfigurazione.
Alla prima lettura può mancare. Per nuovi dati premi **Aggiorna stato**.

### Verifica tramite Home Assistant

La modalità **ASM con verifica tramite Home Assistant** (`ha_state`)
richiede una singola lampadina registrata in HA, per esempio da Matter,
Tuya, ZHA o MQTT. Conserva `ha_state_platform` nella regola. Deve indicare
l’integrazione che gestisce la lampadina. Gruppi e luci virtuali non sono
adatti come lampadina fisica.

Dopo il ritorno della corrente ASM aspetta un nuovo stato fino a 25 secondi
per le lampadine diverse da Matter. Invia la regolazione una volta e
attende fino a 6 secondi per la conferma. Può accettare una nuova stima
della lampadina. Il pannello la indica come tale.

### Cosa verifica la modalità Matter

**Lampadina Matter tramite gli stati di Home Assistant** (`verified_matter`)
richiede una lampadina registrata da Matter. Vale anche per i vecchi
abbinamenti privi di `ha_state_platform`. Scegli un solo metodo di controllo.
In entrambe le modalità di verifica ASM usa i comandi e gli stati di HA.

Se la lampadina Matter ha appena riavuto corrente, può impiegare fino a
120 secondi per ricollegarsi e stabilizzarsi. Se dopo il comando manca un
aggiornamento, ASM usa il tempo rimasto dei 120 secondi iniziali per
aspettarlo, senza ripetere il comando. Dal primo aggiornamento tardivo
attende fino a 6 secondi perché i valori si stabilizzino.

**Se manca la conferma**, guarda la lampada e controlla il relè prima
di riprovare. Può essere ancora acceso. Con un abbinamento valido puoi
chiedere lo spegnimento, che annulla un’accensione in attesa. Se la
lampadina è irraggiungibile, ASM prova comunque a togliere la corrente.
Un avviso segnala quando HA ha confermato soltanto lo spegnimento del relè.

### Quando il bianco richiesto supera i limiti della lampadina

Se Alexa chiede 7000 K e la lampadina arriva a 6500 K, i nuovi modelli
con verifica tramite HA o Matter usano 6500 K. Una richiesta di 2200 K
su una lampadina che parte da 2700 K diventa 2700 K. Il modello applica
i limiti validi dichiarati dalla lampadina. Le chiamate dirette al
servizio e gli script esistenti conservano le proprie regole.

Se il cursore si ferma a 6493 K e la lampadina arriva a 6500 K, verifica
come il modello `ha_state` descrive il bianco. I nuovi modelli usano
`temperature_kelvin`, `min_kelvin` e `max_kelvin`. Nei vecchi modelli
`ha_state` sostituisci insieme le tre voci `temperature`, `min_mireds`
e `max_mireds` con le corrispondenti voci in kelvin della nuova anteprima.

### Migrare una luce già presente senza accenderla

1. Annota ID e `unique_id` della luce composta, canale del relè e
   integrazione della lampadina. A corrente interrotta la lampadina può
   risultare indisponibile. Controlla il registro e lo storico.
2. Salva il file della luce, la regola e gli script originali. Genera
   una nuova anteprima con gli stessi componenti e il metodo scelto.
   Per aggiornare la luce conserva gli identificativi esistenti e
   modifica l’abbinamento una sola volta.
3. Confronta il modello in uso con l’anteprima. Per i modelli con verifica
   controlla la regolazione del bianco in `set_temperature` e la luminosità
   in `set_level`. Il modello aggiornato evita di impostare la luminosità
   massima in assenza di un livello valido. L’aggiornamento di ASM lascia
   intatti i modelli già installati.
4. Se Alexa vede già la luce composta e i due componenti sono esclusi,
   conserva il filtro. Verifica gli altri abbinamenti e le automazioni.
   Per preparare tutto a luce spenta, fermati alle copie dei file.

Scegli un momento adatto per installare le modifiche, verificare la
configurazione e ricaricare i modelli. Il relè può dare corrente prima
che la lampadina riceva la luminosità richiesta. Prova la luce da HA,
osserva luminosità, bianco e colore se disponibile, poi verifica lo
spegnimento finale. Solo dopo controlla il catalogo e prova con l’Echo.

## Un percorso per un problema

### Capire quale problema si sta guardando

In **Strumenti** cerca **Analisi completa**. I 35 passaggi salvano
report locali. Un controllo facoltativo assente lascia disponibili gli
altri risultati. Se un file presente risulta illeggibile, correggilo
prima di ripetere l’analisi.

| Che cosa vedi | Prossimo controllo |
|---|---|
| Dispositivo senza stanza Alexa | Verifica se l’assenza è voluta. Ad ASM servono un’area HA e una corrispondenza univoca per suggerire la stanza. |
| Stanza diversa dall’area HA | Se i due nomi indicano lo stesso luogo, registra la corrispondenza. Altrimenti verifica quale assegnazione correggere. |
| Nessun avviso ma analisi incompleta | Controlla data, errori e fonti mancanti. Lo zero riguarda solo le verifiche concluse. |
| Ultimo tentativo fallito | Rileggi il catalogo. Il dispositivo potrebbe essere stato corretto in un secondo momento. |
| Un pulsante manca o rimane disabilitato | Controlla collegamento, data e completezza dell’elenco, eventuali nomi ambigui e bozze già in coda. |
| Accesso al pannello negato | Verifica di essere amministratore e riapri ASM dalla barra laterale. Controlla che l’integrazione sia attiva. |

### Risolvi nella vista classica

In **Comandi vocali** l’indicazione **SIMULAZIONE** segnala una stima
basata sui gruppi e sulle funzioni dichiarate. Uno stesso problema può
riguardare più frasi. Prima di aggiungere singole luci controlla se
la stanza contiene già un gruppo HA che le comprende. Per confrontare
più ambienti nella vista guidata, apri **Stanze → Analisi vocale di tutte
le stanze**.

**Apri esito della ricerca** mostra il report di una precedente ricerca
dei dispositivi. **Ricalcola esito dai report** rilegge i file salvati.
Il ricalcolo può riuscire e confermare che la ricerca originaria è fallita.
Per verificare la situazione attuale aggiorna il catalogo in **Casa**.

### Che cosa dimostra una verifica

Una sessione valida conferma l’accesso in quel momento. Un’anteprima
mostra una proposta. **Applicazione registrata** indica che esiste un
report di esecuzione. Rileggi il catalogo per verificare la situazione
attuale e prova sul posto per sapere se il dispositivo risponde davvero.

### Limiti ancora aperti

Le interfacce private di Amazon possono cambiare. Se una proposta usa
un’area ambigua, una vecchia assegnazione o dati parziali, controlla
l’oggetto nell’app Alexa e in HA prima di procedere. Quando chiedi aiuto,
usa nomi inventati e tieni privati i file originali.

Per approfondire consulta il [manuale illustrato](MANUALE_UTENTE_IT.md)
o il [riferimento dei servizi](RIFERIMENTO_SERVIZI_IT.md). Sono disponibili
anche il [manuale in PDF](pdf/Manuale_Utente_Alexa_Surface_Manager_IT.pdf)
e il [riferimento in PDF](pdf/Riferimento_Servizi_Alexa_Surface_Manager_IT.pdf).
Le [prove del pannello](VERIFICA_PANNELLO_IT.md), la
[matrice delle prove](MATRICE_SERVIZI_14A_IT.md) e le
[note di verifica](AI_HANDOFF.md) descrivono i controlli e i loro limiti.
