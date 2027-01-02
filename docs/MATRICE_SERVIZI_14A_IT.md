# Collaudo dei 60 servizi su Home Assistant · Fasi 14A–26

## Fase 26U · Marketplace e versione stabile

**2 gennaio 2027 · Core 2026.12.2.** Dopo lo snapshot abbiamo usato il
repository personalizzato con le pre-release disattivate. Il Marketplace
ha letto i metadati da GitHub e scaricato gli archivi pubblici. In tutti
e tre i casi ha scelto la 0.2.0 senza indicare la versione di destinazione.

| Percorso | Risultato dopo il riavvio |
|---|---|
| Installazione pulita senza AMP | Core temporaneo senza dati precedenti. Configurazione locale, `alexapy` 1.42.0, pannello, 19 entità diagnostiche e 60 servizi disponibili. |
| 0.1.0 → 0.2.0 | Secondo Core temporaneo con il codice di AMP, senza account. Conservati voce, ID, mappa di prova, regole, report e YAML. ASM si apre in modalità locale. |
| 0.2.0-beta.1 → 0.2.0 | Installazione di laboratorio già collegata. Accesso Amazon mantenuto. Sessione, lettura completa e confronto riusciti senza variazioni strutturali. AMP 5.27.2 e `alexapy` 1.41.0 caricati. |

Tutti i 54 file di ogni installazione coincidono con lo ZIP della
release. In entrambi gli aggiornamenti il Marketplace mostrava già
0.2.0 prima del riavvio, mentre Core eseguiva ancora la versione precedente.
Abbiamo controllato la versione caricata dopo il riavvio e, sul sistema
collegato, anche i 253 campi dei servizi e i vincoli di obbligatorietà.
I controlli tramite API amministrative non coprono i clic nel browser
o la ricerca nel catalogo predefinito. Il [registro tecnico](AI_HANDOFF.md#phase-26u--stable-marketplace)
riporta le verifiche di integrità e i limiti delle prove.

## Fase 26T · Pubblicazione 0.2.0

Il [pacchetto stabile](https://github.com/zampix1/alexa-surface-manager/releases/tag/0.2.0)
conserva i 60 servizi e i 253 campi della 26S. Rispetto allo ZIP
candidato cambiano soltanto il README e il changelog dell’integrazione.
La [verifica pubblica](AI_HANDOFF.md#phase-26t--public-release) ha confrontato
tutti i 54 file di installazione con il tag. Per il collaudo tramite
Marketplace vedi la fase 26U.

## Fase 26S · Candidata 0.2.0

Restano **60 servizi e 253 campi**. Le [prove locali](AI_HANDOFF.md#phase-26s--020)
coprono anche il primo piano di correzione fisica e la pulizia dopo un
errore di avvio. Il pannello evita una seconda richiesta durante l’analisi
e segnala quando i report appartengono alla sessione precedente. Le prove
Marketplace della [26R](AI_HANDOFF.md#phase-26r--marketplace) riguardano la beta.

## Fase 26 · Pre-release 0.2.0-beta.1

Le prove fino alla 25E descrivono le versioni precedenti. In particolare,
la scrittura di file YAML utente e l’adozione diretta non sono più disponibili.
I 60 servizi conservano i 253 campi. Il servizio `apply_alexa_yaml_plan`
mostra il confronto anche se il nome storico suggerisce l’esecuzione.
Le richieste di scrittura esplicita vengono bloccate. Le prove locali sono
riportate nel [registro delle verifiche](AI_HANDOFF.md#phase-26).

Sul Core isolato la verifica della sessione e l’inventario hanno usato
risposte Amazon simulate. L’anteprima YAML ha mostrato le righe e il
tentativo di esecuzione ha lasciato il file intatto. Il controller ha
pilotato una luce virtuale tramite Home Assistant. Il riepilogo storico
delle 60 chiamate resta riferito alle versioni che le avevano eseguite.

### Fase 26R

**1° gennaio 2027 · Marketplace, Core 2026.12.2.** Prove con il repository
personalizzato aggiunto tramite link. Per l’installazione iniziale
**seleziona espressamente la versione `0.2.0-beta.1`**. Per aggiornare
la 0.1.0 mantieni la voce esistente e segui la [guida alla migrazione](../MIGRATION.md#upgrading-from-010).

| Prova | Risultato osservato |
| --- | --- |
| Prima installazione senza AMP | Selezionando la beta, HA ha installato `alexapy` 1.42.0. Configurazione locale, secondo avvio e ricarica riusciti. |
| Versione omessa alla prima installazione | Con le pre-release attive il repository indicava la beta. In due prove la richiesta senza versione ha scaricato la 0.1.0. Selezionando la beta prima di riavviare, Marketplace ha sostituito i file e ASM è partito senza AMP. |
| Aggiornamento dalla 0.1.0 | Con la stabile in esecuzione, abilitare le pre-release ha attivato l’entità di aggiornamento di ASM. `update.install` senza versione ha installato la beta. Fino al riavvio Core eseguiva ancora la stabile. |
| Dopo il riavvio | Conservati la voce di configurazione, i 19 identificativi delle entità e i relativi ID univoci, la mappa di prova, le regole, il report e i file YAML utente. Avvio in modalità locale. Per collegare Amazon serve **Riconfigura**. |
| Istanza già collegata | Installazione della beta pubblica su una versione di sviluppo. Verificati pannello, protezioni, registrazione di 60 servizi con 253 campi e convivenza con AMP 5.27.2. `check_alexa_session`, `refresh_inventory` e `diff_inventory` riusciti. Nessuna variazione strutturale. |

Il [registro delle prove](AI_HANDOFF.md#phase-26r--marketplace) distingue
i Core temporanei dall’istanza collegata. Per i primi, dopo il limite
anonimo di GitHub, le risposte pubbliche sui metadati sono state salvate
in cache. L’istanza collegata ha interrogato GitHub direttamente. In tutti
i casi Marketplace ha scaricato il codice da GitHub e le 54 impronte
corrispondevano allo ZIP della rispettiva release. Le prove hanno usato
le API di Marketplace. L’inclusione nel catalogo predefinito resta da verificare.

### Fase 26N · Operazioni guidate su Home Assistant OS

| Controllo | Esito osservato |
| --- | --- |
| Registrazione | Conservati i 60 servizi con 253 campi e gli stessi campi obbligatori. Controllo degli schemi per tutti i servizi. |
| `check_alexa_session` e `refresh_inventory` | Sessione verificata dopo il riavvio, inventario completo e corrente. |
| `audit_alexa_to_ha` | Risultato aggiornato per le appartenenze alle stanze. Il filtro dei dispositivi considera anche chi è senza stanza. |
| `build_rename_advisor` e `rename_endpoint` | Preparazione e anteprima riuscite. Conferma annullata e coda svuotata. Nessuna esecuzione. |
| `diff_inventory` | Nessuna aggiunta, eliminazione, rinomina o modifica alle assegnazioni dopo la prova. |

Il [collaudo del pannello](VERIFICA_PANNELLO_IT.md#fase-26n--pannello-su-home-assistant-os)
distingue le letture sul catalogo reale dalle prove con dati sintetici.
Nessun comando fisico o aggiornamento dei dispositivi Alexa.

### Fase 26M · Controlli prima delle modifiche

| Prova | Risultato atteso e osservato |
| --- | --- |
| Chiamate ai 60 servizi con utente standard simulato | Rifiuto prima di entrare nel servizio |
| Destinazione pubblica o esterna alla configurazione | Nessuna cancellazione del dispositivo di prova, nessuna lettura del catalogo |
| Regole incomplete o report di origine danneggiato | I file delle regole restano invariati |
| Ricaricamento mentre una luce attende la riconnessione | Nessun comando successivo alla lampadina, nessun esito scritto nella nuova sessione |
| Nuova registrazione Amazon conclusa dopo la rimozione della voce | ASM tenta di revocare la registrazione inutilizzata |

Le prove usano dati sintetici. Il controllo dei permessi copre tutti i
servizi. Le prove di esecuzione riguardano i casi indicati nella tabella.
Le interazioni con le lampadine reali restano quelle della fase 26L.

### Fase 26L · Luci composte

Il controller candidato ha usato le azioni standard e gli stati di HA
tramite un adattatore esterno. Le prove hanno interessato due lampadine
Matter con relè dedicati. L’integrazione installata è rimasta invariata.

| Verifica finale per lampada | Esito su entrambe |
| --- | --- |
| Avvio senza alimentazione e riaccensione dopo il distacco | Nuovo stato e impostazioni confermate in entrambi i cicli |
| Luminosità alta e bassa | 255 e 12 su 255, con variazione della potenza misurata |
| Bianco caldo, freddo e neutro | 2702, 5524 e 4000 K riportati da HA |
| Rosso, verde e blu | Saturazione al 100% in HA, un invio per colore |
| Due spegnimenti e uno spegnimento ripetuto a relè spento | Relè spento e 0 W. La ripetizione ha controllato solo il relè |

Tutte le 13 richieste per lampada hanno dato l’esito previsto nel giro
finale. Nelle prove iniziali il primo stato utile ha richiesto anche
110 secondi. Una lettura di 0 W a bassa luminosità con il relè acceso
mostra perché il solo consumo non basta per dedurre lo spegnimento.
Manca una misura ottica indipendente di colore e luminosità.
Le prove non hanno coinvolto comandi vocali o dispositivi di altri ambienti.

## Fase 25D

**28 dicembre 2026 · Home Assistant Core 2026.12.2.** Due prove con il
Marketplace integrato e il repository personalizzato
[`zampix1/alexa-surface-manager`](https://github.com/zampix1/alexa-surface-manager).
Versioni preliminari disattivate in entrambe le installazioni. Il tag
atteso è stato usato per il confronto dei file. Il Marketplace ha scelto
la versione da installare.

### Prima installazione

Un Core temporaneo è partito con una cartella di configurazione vuota
e il codice di Alexa Media Player disponibile, senza account Amazon.
Il gestore del Marketplace di quel Core ha registrato il repository
personalizzato e ha letto le release pubbliche da GitHub senza credenziali.
Questa prova via codice copre la selezione della versione e l'installazione.
Il collegamento di GitHub dall'interfaccia e l'inclusione nel catalogo
predefinito sono passaggi separati.

| Controllo | Esito |
|---|---|
| Versioni proposte | Solo `0.1.0`. Installazione senza passare una versione. |
| File e pannello | 54 file identici allo ZIP pubblico. Pannello di 646.826 byte. |
| Nuovo processo Core | Il Marketplace ha riletto la versione installata e mantenuto le pre-release disattivate. Stessa voce, 19 coppie di identificativi diagnostici e 60 servizi. |
| Autorizzazioni | Due letture amministrative riuscite. Tre richieste senza permessi amministrativi respinte con HTTP 401. |
| Ciclo di vita | Scaricamento dalla memoria, ricaricamento e rimozione della voce riusciti nel solo ambiente temporaneo. Nessun report generato. |

Una prima prova creava un secondo gestore del Marketplace nello stesso
Core. I due gestori salvavano elenchi diversi e al riavvio mancava la
voce di ASM. Abbiamo corretto il test usando l'unico gestore avviato da
Home Assistant e ripetuto l'intera installazione da zero.

### Aggiornamento dalla beta.3

La seconda prova è partita da un'installazione della beta.3 pubblicata,
con GitHub collegato e aggiornamenti automatici disattivati. Prima del
cambio di canale il Marketplace indicava ancora la beta.3 come ultima
versione. Disattivare le pre-release ha aggiornato le informazioni del
repository e ha fatto comparire la proposta della `0.1.0`.

| Passaggio | Esito |
|---|---|
| Offerta | Home Assistant mostrava il collegamento, le note e lo SHA-256 della [release ordinaria](https://github.com/zampix1/alexa-surface-manager/releases/tag/0.1.0). |
| Download | `update.install` sull'entità di ASM senza indicare la versione. Tutti i 54 file coincidevano con lo ZIP della 0.1.0. |
| Prima del riavvio | Il Marketplace indicava `pending-restart` e versione installata 0.1.0. Il manifest letto dal Core tramite `manifest/get` riportava ancora 0.1.0-beta.3. |
| Dopo il riavvio | Il Core ha caricato la 0.1.0. Il Marketplace indicava `installed`, con pre-release disattivate e nessun aggiornamento in sospeso. |

Verificati una sola voce di ASM, la stessa entità di aggiornamento, le
opzioni predefinite, i 19 identificativi diagnostici e i contenuti dei
report. I 60 servizi e i 253 campi corrispondono alle definizioni
pubblicate, inclusi i vincoli sui campi obbligatori. L'inventario rimane
consultabile come storico. Per preparare nuove operazioni serve una
lettura aggiornata.

Il pannello è identico nelle due versioni. Per distinguere la versione
scaricata da quella caricata abbiamo confrontato i file e interrogato
il Core prima e dopo il riavvio. La prova non misura il tempo di
rilevamento su un'installazione lasciata inattiva. Non sono stati
inviati comandi ai dispositivi Alexa.

## Fase 24F

**26 dicembre 2026 · Core 2026.12.2 · Aggiornamento pubblico riuscito.**
Repository aggiunto tramite link, GitHub connesso, versioni preliminari
incluse e installazione automatica disattivata. Il laboratorio usava il
candidato locale della beta.3, ma il Marketplace indicava ancora beta.2.
Abbiamo salvato i file e reinstallato la beta.2 pubblicata tramite
**Installa un'altra versione**, mantenendo la voce esistente.

| Passaggio | Riscontro |
|---|---|
| Prima della reinstallazione | Il Marketplace indicava beta.2 sia come installata sia come disponibile. |
| Durante la reinstallazione e dopo il riavvio | È comparsa l'offerta della beta.3. Al riavvio era già presente prima di aprire la scheda del repository. In esecuzione la beta.2 con 53 file verificati, pannello di 462.595 byte, 60 servizi e 252 campi. |
| Dettagli dell'aggiornamento | Una sola voce per ASM. Collegamento, note e SHA-256 corrispondenti alla [pre-release pubblica](https://github.com/zampix1/alexa-surface-manager/releases/tag/0.1.0-beta.3). |
| Aggiornamento ordinario | `update.install` sull'entità di ASM senza indicare la versione. Il Marketplace ha scelto la beta.3. Tutti i 54 file coincidevano con lo ZIP pubblicato. |
| Prima del riavvio | Stato `pending-restart`. Offerta scomparsa e versioni già allineate sulla beta.3. Il pannello e i 252 campi caricati erano ancora quelli della beta.2. |
| Dopo il riavvio | Stato `installed`, beta.3 installata e disponibile, nessun altro aggiornamento per ASM. Pannello di 646.826 byte, 60 servizi e 253 campi. Verificati i nomi dei campi e la loro obbligatorietà. |

Il campo aggiunto è `ha_state` in `build_master_feature_create_plan`.
Il confronto dei due file `services.yaml` non mostra servizi rimossi,
nuovi campi obbligatori o variazioni dei valori predefiniti esistenti.

L'aggiornamento ha conservato la voce di configurazione, i 19 identificativi
diagnostici, le opzioni e il contenuto dei report. L'inventario salvato resta leggibile
come storico. La verifica della sessione e l'inventario richiedono una
nuova lettura. Due letture protette e un'azione senza autenticazione
hanno restituito HTTP 401.

**Rilevamento.** Nessun aggiornamento manuale dell'elenco prima di
installare la beta.3. La reinstallazione della beta.2 ha dato al
Marketplace l'occasione di controllare le versioni. Il tempo di attesa
su un sistema lasciato inattivo rimane ignoto. Un aggiornamento manuale
delle informazioni dopo l'installazione ha confermato il risultato.

**Prove separate su Core temporanei.** Installazione pulita e aggiornamento
con opzioni personalizzate hanno usato i tag pubblici selezionati
esplicitamente. Verificati riavvio, controllo dei permessi, ricaricamento
e rimozione. Con un archivio di prova danneggiato, il Marketplace ha
ripristinato tutti i 53 file della beta.2 senza perdere i report né
richiedere il riavvio.

La [verifica del pannello](VERIFICA_PANNELLO_IT.md#fase-24f) e le prove
di concorrenza hanno usato risposte simulate di Alexa. Lampade virtuali
Matter, RGB e CCT hanno coperto il ritorno dell'alimentazione, gli stati
obsoleti e lo spegnimento durante la riconnessione. Il conteggio dei
servizi descrive quanto registrato da HA. Per le singole operazioni
effettivamente eseguite su Alexa valgono le prove indicate più avanti.

## Fase 24C

**26 dicembre 2026 · Core 2026.12.2.** Il [pannello corretto](VERIFICA_PANNELLO_IT.md#fase-24c)
mantiene le stesse operazioni e conferme. La rilettura di un dispositivo
usa `refresh_inventory`. Il pulsante di apertura richiede soltanto i dati
del pannello salvati in Home Assistant.

| Prova | Risultato osservato |
|---|---|
| Marketplace in un Core temporaneo | Installazione pulita e aggiornamento dalla beta.2 pubblicata al candidato locale riusciti. Dopo il riavvio coincidono tutti i 54 file, i 19 identificativi diagnostici e le opzioni. Pannello di 646.826 byte. |
| Errore durante l'aggiornamento | Ripristinati 53 file su 53 della beta.2 dopo il rifiuto di un pacchetto senza versione. Report conservati e nessun riavvio richiesto. |
| Concorrenza | 16 letture simultanee hanno generato report distinti. Durante un'aggiunta in attesa sono stati respinti 12 tentativi di ripetizione. Una sola aggiunta e una sola rimozione verificata. |
| Caduta della connessione | Simulata prima e dopo la scrittura. Il tentativo di riusare la conferma è stato respinto. Dopo la risposta persa, una nuova lettura ha trovato il nome richiesto senza ulteriori scritture. |
| Sessione scaduta | Riconosciuta in lettura e in scrittura. Nessun riuso della conferma. |
| Core di laboratorio dopo il riavvio | 54 file e pannello identici al pacchetto, 60 servizi con 253 campi, 19 identificativi e report conservati. Accessi anonimi respinti. Nessun errore di ASM o del Marketplace rilevato al riavvio. |
| Luci virtuali | Verificati i percorsi Matter simulato, RGB e bianco regolabile, inclusi il ritorno dell'alimentazione e la distinzione tra lettura recente, valore precedente e stato stimato. |

Il catalogo temporaneo ha fornito il candidato. La beta.2 proviene da
GitHub. Per le interruzioni abbiamo usato il servizio ASM e risposte
Amazon simulate. La prova non estende le verifiche di comandi reali
riportate nelle fasi precedenti.

## Fase 24B

**26 dicembre 2026 · Core 2026.12.2, Marketplace integrato.** Per le prove
abbiamo usato il Marketplace incluso in Home Assistant, successore di HACS.
Ha scaricato la beta.2 pubblicata da GitHub. Per la beta.3, ancora priva
di tag, un catalogo temporaneo ha fornito la versione e un server locale
ha servito i metadati e l'archivio Git corretto. L'installazione e
l'aggiornamento usano il codice del Marketplace. La [fase 24F](#fase-24f)
verifica l'offerta della versione pubblicata.

| Prova | Risultato osservato |
|---|---|
| Prima installazione | Core temporaneo senza configurazione preesistente, AMP installato senza account. Verificati 54 file, una sola voce ASM, rifiuto del duplicato, 60 servizi e 19 entità diagnostiche. Nessun report generato. |
| Aggiornamento dalla beta.2 | Verificati i 53 file originali. L'entità di aggiornamento ha respinto la stessa versione e installato la beta.3 proposta nel catalogo di prova. Fino al riavvio è rimasto attivo il pannello precedente. |
| Riavvio dopo entrambi i percorsi | Un secondo processo ha riaperto la stessa configurazione. Invariati voce, opzioni e 19 coppie di ID entità e ID univoci. Il pannello servito corrisponde al candidato, 640.804 byte contro 462.595 della beta.2. Verificati anche scaricamento dalla memoria, nuovo caricamento e rimozione. |
| Opzioni della beta.2 | Corretto un errore che eliminava spazi dai nomi precompilati e poteva produrre duplicati. Verificato il salvataggio del modulo con due chiavi distinte e cartella dei report personalizzata. |
| Report preesistenti | L'inventario e la sessione sintetici sono leggibili come storico. Entrambi gli indicatori di lettura corrente restano falsi. Le impronte dei file sono invariate anche dopo la rimozione della voce. |
| Pacchetto danneggiato | Mancava la versione nel manifest dell'archivio. Il Marketplace ha ripristinato tutti i 53 file della beta.2. Nessun file aggiuntivo, nessuna richiesta di riavvio, servizi ancora attivi e report invariati. |
| Permessi | Dopo ciascun riavvio l'amministratore ha letto il riepilogo e i dati. Un utente ordinario ha ricevuto HTTP 401 per entrambe le letture e per l'azione. Le stesse tre richieste anonime sono state respinte sul Core di laboratorio. |

Abbiamo trasferito sul Core di laboratorio la sola cartella del componente
prodotta dall'aggiornamento. Dopo la verifica del backup e della configurazione,
un solo riavvio ha attivato il candidato. Abbiamo confrontato i 54 file,
l'HTML servito, i 60 servizi, i 253 campi con i rispettivi obblighi, i
19 ID e le impronte dei report. Il Marketplace principale continua a
registrare la beta.2 pubblicata. Il manifest sul disco indica beta.3.

Le prove isolate usano cartelle temporanee, porte locali e un ambiente
senza socket del Supervisor. Le prime esecuzioni hanno richiesto di
correggere il percorso dei tag nel server di prova e di riutilizzare la
porta HTTP al secondo avvio. Il Core principale e il suo socket sono
rimasti invariati durante le tre prove del Marketplace.

### Verifiche con i file installati

I test seguenti hanno caricato copie dei file installati in Core isolati.
Nessun comando ad Alexa o a dispositivi fisici.

- **Luci virtuali HA.** Verificati accensione e spegnimento, luminosità,
  colore, bianco regolabile, limiti di temperatura e riconnessione.
  Provati anche mancato riscontro, stima, ultimo valore noto e
  spegnimento durante il ritorno dell'alimentazione.
- **Matter simulato.** Il servizio e l'adattatore reali hanno usato
  un client e dispositivi simulati. Verificati permessi, conferma,
  abbinamento, risposta del relè, luminosità, bianco e colore.
  Una risposta incompleta non ha aggiornato lo stato.
- **Coda.** Con risposte Alexa simulate, 16 letture simultanee e 12
  tentativi di reinvio durante un'aggiunta. Verificati anche sessione
  scaduta, perdita della risposta e controlli fra utenti e schede.
- **Core principale.** Dopo il riavvio nessun avviso del watchdog e
  nessun errore ASM o Marketplace nel periodo osservato.

**Regressioni.** Superati 1.107 test di integrazione. Passano anche
i 70 test del repository, 69 su Windows e quello sui permessi di
lettura ripetuto con utente senza privilegi su Linux. Sette test prima
esclusi dal repo pubblico verificano ora i manuali distribuiti e le
regole di esempio in cartelle temporanee. La verifica dei 60 servizi
confronta nomi, campi e obblighi. Le prove di esecuzione sui dispositivi
restano quelle documentate nelle rispettive fasi.

Vedi anche la [verifica del pannello](VERIFICA_PANNELLO_IT.md#fase-24b).

## Fase 24A

**26 dicembre 2026 · Candidato `0.1.0-beta.3` verificato localmente.**
Confronto con il tag `0.1.0-beta.2`, chiamate simulate e verifica dei
modelli. Le prove precedenti su Core e sui dispositivi restano riferite
alle revisioni indicate nelle rispettive sezioni.

| Controllo | Esito |
|---|---|
| Catalogo HA | Gli stessi 60 servizi. Da 252 a 253 campi nei moduli. Il solo nuovo campo è `ha_state` in `build_master_feature_create_plan`, facoltativo e disattivato per impostazione predefinita. |
| Regole delle luci | Il validatore controlla anche `ha_state_platform`. Un elemento malformato a fianco di uno valido impedisce di impartire il comando. |
| Riscontri di alimentazione | Entrambi i controller bloccano l'accensione se il relè è incerto. Il controllo HA scarta i valori ripristinati della lampadina. Una nuova stima della lampadina può soddisfare il controllo HA e viene distinta nel pannello. |
| Dispositivi esterni | Un identificativo coincidente da solo non conferma la presenza della luce HA in Alexa e non basta per suggerire di rimuovere un relè da un gruppo. |
| Riferimento dei servizi | 60 schede e 59 esempi convalidati senza esecuzione. Le due proposte di eliminazione sono commentate. Per il controller interno si descrivono i parametri senza fornire un comando da copiare. |

Consulta la [verifica del pannello](VERIFICA_PANNELLO_IT.md#fase-24a).
La [fase 24B](#fase-24b) ha verificato il pacchetto corretto dopo la
revisione delle opzioni della beta.2.

## Fase 23H

**Lettura delle luci composte.** Il pannello legge gli stati locali di HA.
I 60 servizi e i relativi parametri restano invariati. La lettura non
esegue il servizio di controllo e non richiede una nuova analisi Alexa.

| Prova | Riscontro |
|---|---|
| Laboratorio, Core 2026.12.2 | Risposta completa del pannello e aggiornamento della sola lettura. Nessun comando aggiunto alla sequenza del relè o della lampadina. |
| Relè spento e ultimo valore acceso | La luce risulta spenta per alimentazione interrotta. Il valore precedente resta nello storico anche se la lampadina diventa irraggiungibile. |
| Ritorno della corrente | Il dato precedente resta in attesa. Un nuovo riscontro della lampadina spenta a relè acceso è valido. |
| Stato incerto | Il pannello distingue stime e lampadina irraggiungibile. I test locali coprono anche ripristino, relè incerto, orari incoerenti, cambio di abbinamento e cambio di account durante la lettura. |
| Interfaccia con dati sintetici | Riepilogo, scheda dispositivo e aggiornamento in sola lettura verificati a 320, 380 e 1366 pixel di larghezza. |
| Lampada fisica con misuratore sul relè | Dopo l'accensione il lettore passa dall'attesa al riscontro acceso con assorbimento misurato. Allo spegnimento legge 0 W e relè spento mentre la lampadina riporta ancora accesa. Alla lettura successiva anche la lampadina riporta spenta. |

Per la prova fisica il codice di lettura è stato eseguito localmente
sugli stati HA acquisiti durante il ciclo. L'impianto ha utilizzato il
controller già installato. Il misuratore indica l'assorbimento del carico,
senza misurare la luce emessa. Nessun test vocale in questa fase.

## Fase 23G

**26 dicembre 2026 · Limiti del bianco.** Il servizio 27 genera l'azione
`set_temperature` per i controller HA e Matter. L'azione legge i limiti
della lampadina prima di inviare la richiesta al servizio 59. Il servizio
continua a verificare i comandi diretti. Le prove precedenti restano
valide per le versioni indicate.

| Prova | Riscontro |
|---|---|
| Laboratorio, Core 2026.12.2 | Installazione verificata dopo il riavvio. 54 file, 60 servizi, 253 campi, 19 ID diagnostici e report conservati. |
| Luce virtuale da 2000 a 6500 K | Alla prima accensione 7000 K diventano 6500 K. A luce accesa 1500 K diventano 2000 K. Il valore 4321 K resta invariato. Un invio per richiesta. |
| Cambio dei limiti durante la prova | La stessa luce passa a 2700–5000 K. Le richieste di 2200 e 6500 K diventano rispettivamente 2700 e 5000 K. |
| Protezioni | La richiesta diretta di 1500 K al servizio 59 resta bloccata. Le prove locali coprono anche limiti assenti o incoerenti e valori in mired. |
| Luce fisica con verifica HA | Richiesti 7100, 1700 e 4000 K. Il dispositivo riporta 6500, 2000 e 3999 K. Livello costante a 20/255. |
| Echo tramite comandi testuali | Bianco freddo 6500 K, bianco caldo 2199 K. Nessun comando ad altre luci o tapparelle durante le richieste. Spegnimento finale e assorbimento di 0 W. |

Il riscontro dei Kelvin proviene dall'integrazione della lampadina.
Il misuratore sul relè conferma l'assorbimento. Non sono state eseguite
misure ottiche o prove del microfono. Per il percorso Matter la nuova
conversione è stata verificata con simulazioni locali.

## Fase 23F

**22 dicembre 2026 · Preparazione in sola lettura.** Nessun comando
fisico, riavvio, aggiornamento o modifica della configurazione attiva.
I test sulle copie locali usano servizi simulati.

| Controllo | Esito |
|---|---|
| Compatibilità | Il servizio di controllo esiste anche su versioni precedenti. Verificare che il piano offra `ha_state` prima di sostituire gli script. |
| Identità e dipendenze | Conservati ID, `unique_id`, gruppo e filtro di esposizione nel piano. Verificati anche i controlli diretti della lampadina nelle viste secondarie. |
| Servizio 27, generatore locale | Template per luminosità e bianco regolabile, senza comandi colore. Una sola nuova associazione nella copia delle regole. |
| Servizio 59, simulazione locale | Anteprima senza invii, livello minimo e temperatura insieme, luminosità separata, bianco senza livello forzato e spegnimento. Le associazioni Matter preesistenti mantengono il proprio metodo. |
| Storico | Le transizioni osservate aiutano a stimare la riconnessione. Valori invariati nello storico non dimostrano l'assenza di aggiornamenti. |

Resta aperto il collaudo fisico dopo il ritorno della corrente. Non sono
stati prodotti nuovi esiti HTTP per i servizi 27 e 59.

## Fase 23E

**22 dicembre 2026 · Core 2026.12.2, entità virtuali.** Dopo il riavvio
del laboratorio abbiamo confrontato i 54 file installati con lo ZIP e
controllato i 60 servizi e i 253 campi. I 19 identificativi diagnostici,
le opzioni e i report sono rimasti invariati. Per le prove funzionali
abbiamo caricato una copia dei file installati in un Core temporaneo
senza account Amazon. Il relè e le lampadine erano virtuali. Il registro,
il motore dei template, i servizi e gli eventi erano quelli di HA.

| Prova | Riscontro |
|---|---|
| Servizio 27, piano della luce | Il template caricato e la regola di abbinamento coincidono con quelli generati dal servizio per i due profili. |
| Servizio 59, protezioni | L'anteprima non aziona il relè. Conferma assente, colore su una luce solo bianca e temperatura fuori intervallo vengono respinti prima di dare corrente. |
| Accensione e regolazione | Dopo il ritorno del relè, ASM attende la lampadina. Un solo comando regola insieme luminosità e temperatura. Verificati anche il livello minimo e un nuovo ciclo di alimentazione. |
| Bianco regolabile | La conversione in mired interi riduceva il massimo da 6500 a 6493 K. Dopo la correzione la luce composta riporta esattamente 2000, 2700, 4000, 4321 e 6500 K. |
| Colore e bianco | Rosso RGB, bianco a 4321 K e verde HS. La luminosità impostata rimane invariata durante i cambi di modalità. |
| Riconnessione assente o stato vecchio | `readiness_timeout` senza invio alla lampadina. Se la lampadina è irraggiungibile allo spegnimento, `power_only_off` conferma il solo relè. |
| Richiesta di spegnimento durante la riconnessione | La richiesta in attesa diventa `superseded`. Il relè viene spento senza inviare l'accensione alla lampadina. |
| Risposta incoerente o valore già corretto ma mai aggiornato | `ha_feedback_timeout` senza ripetere il comando. Un esito incerto può lasciare il relè acceso. |

Una lampadina con `assumed_state` può confermare la richiesta in HA anche
senza una misura fisica. Resta da provare un dispositivo reale non Matter.
Le righe storiche 27 e 59 conservano gli esiti HTTP delle prove precedenti.

## Fase 23D

**18 dicembre 2026 · Simulazioni locali.** Il servizio 27 aggiunge il
campo facoltativo `ha_state`. Il catalogo conta 60 servizi e 253 campi.
Il servizio interno 59 usa il metodo indicato nella regola. Restano
obbligatori l'abbinamento esatto e le due conferme per l'esecuzione.

| Prova simulata | Riscontro |
|---|---|
| Anteprima e ripristino della regola | Il modello conserva l'integrazione scelta. Se si seleziona il solo bianco regolabile, non genera comandi colore. |
| Ritorno dell'alimentazione | Uno stato precedente all'accensione del relè non basta. ASM aspetta la lampadina e verifica luminosità e temperatura insieme. |
| Risposta mancante o errata | Il comando non viene ripetuto. Una richiesta più recente può interrompere l'attesa. |
| Spegnimento | Se manca la conferma della lampadina, il taglio dell'alimentazione verificato produce `power_only_off`. |

Gli esiti HTTP della tabella storica restano quelli misurati nelle fasi
indicate. Il nuovo metodo richiede ancora prove con integrazioni reali.

## Fase 22C

**16 dicembre 2026 · Core 2026.12.2.** Il collaudo ha usato le API HTTP
e i servizi effettivi di un Core isolato. Un simulatore ha riprodotto le
risposte di Alexa, comprese le interruzioni prima e dopo la scrittura.

| Prova | Risultato osservato |
|---|---|
| 16 letture contemporanee dell’inventario | 16 file distinti, ciascuno con il contenuto della richiesta corretta. |
| Aggiunta a una stanza in attesa di risposta | Respinti 12 riusi della conferma, il tentativo da una seconda scheda e la scrittura concorrente da un servizio HA. La lettura è rimasta disponibile. |
| Spostamento e sessioni | Una sola aggiunta, poi rimozione verificata. Una sessione di un altro utente non può usare la conferma. |
| Sessione Alexa scaduta, rete interrotta prima o dopo la modifica | Messaggio dedicato, nessun riuso della conferma. La rilettura distingue il comando già ricevuto da quello mai arrivato. |
| Installazione sul Core di laboratorio | Dopo il riavvio controllati 54 file e il contenuto del pannello servito. Convalidati gli schemi dei 60 servizi e 252 campi. Invariati 19 identificativi diagnostici, opzioni e report salvati. |

Le tre API protette hanno respinto le richieste anonime con HTTP 401.
Nessun errore ASM o Marketplace nei log del nuovo avvio e nessun avviso
del watchdog. Le prove di concorrenza non hanno comandato dispositivi
fisici. Vedi anche i [29 scenari del pannello](VERIFICA_PANNELLO_IT.md#fase-22c).

## Fase 22B

**16 dicembre 2026 · Core 2026.12.2 e Marketplace integrato.** Le prove
distinguono i download da GitHub dalla revisione locale `c07f649`.
La beta.2 e la revisione locale dichiarano entrambe `0.1.0-beta.2`.

| Prova | Risultato osservato |
|---|---|
| Download pubblico della beta.2 | Il comando di installazione del Marketplace ha scaricato 53 file su 53 nella cartella vuota del componente. La voce ASM esistente è rimasta configurata. Verificati lo stato di riavvio richiesto e il pannello effettivamente servito dopo il riavvio. |
| Da beta.1 a beta.2, in un Core temporaneo | Impostati i due tag come riferimenti del catalogo di prova. Il Marketplace ha scaricato da GitHub i 151 file della beta.1. L’entità di aggiornamento ha installato i 53 file della beta.2, eliminando i 98 file di test. Controllati la stessa voce e la richiesta di riavvio. Il processo temporaneo è terminato a questo punto. |
| Prima installazione del candidato | In un altro Core vuoto, con AMP installato e senza account, il Marketplace ha installato la revisione dai sorgenti locali. Verificati configurazione, rifiuto del duplicato, scaricamento dalla memoria, nuovo caricamento e rimozione. Registrati 60 servizi e 19 entità diagnostiche. Nessun report generato. |
| Da beta.2 al candidato | L’entità di aggiornamento del Marketplace ha respinto la stessa versione e accettato il riferimento completo al commit. La prova è partita da una copia verificata dei 53 file della beta.2. Nell’archivio aggiornato le 54 impronte coincidono con lo ZIP manuale, compresa la nuova traduzione `translations/it.json`. |
| Errore durante l’aggiornamento | In una prova separata, un archivio di test senza la versione nel manifest ha provocato il ripristino automatico dei 53 file originali. La beta.2 è rimasta caricata con 60 servizi, senza file residui né richiesta di riavvio. |
| Permessi | Nel Core temporaneo, due utenti attivi si sono autenticati su HA. L’amministratore ha letto il riepilogo e i dati. L’utente ordinario ha ricevuto HTTP 401 su entrambe le letture e sulla richiesta di azione. Sul Core di laboratorio anche le tre richieste anonime sono state respinte. |

Per il candidato il Marketplace di un processo separato ha letto
`hacs.json`, manifest e archivio Git da un server locale temporaneo.
Abbiamo trasferito sul Core di laboratorio solo la cartella del componente
prodotta dall’aggiornamento. Prima di ogni riavvio abbiamo controllato
backup e configurazione. Il Marketplace del Core principale continua a
mostrare la beta.2. La prova di aggiornamento a una nuova versione
pubblicata richiederà un nuovo tag.

Dopo i riavvii di installazione sono rimasti invariati la voce di configurazione,
le opzioni predefinite, i 19 ID diagnostici e le impronte dei report.
Verificati ASM e AMP caricati, una sola registrazione nel Marketplace,
60 servizi, 252 campi e relativi obblighi. L’HTML servito è passato da
462.595 a 627.971 byte e coincide in entrambi i casi con il codice atteso.
Le [prove nel browser](VERIFICA_PANNELLO_IT.md#fase-22b) hanno usato
dati sintetici. Nessun comando inviato ai dispositivi o ad Alexa.

### Isolamento dei test

Durante le prime prove il watchdog ha riavviato Core altre due volte.
Le istanze temporanee avevano ereditato il percorso del socket usato
dal Supervisor. Alla chiusura del server HTTP, Core può rimuovere quel
percorso anche se il profilo e la porta TCP sono separati. Abbiamo
corretto l’avvio dei processi di prova usando un ambiente vuoto e
controllando l’assenza del socket del Supervisor nella configurazione
HTTP di ciascuna istanza temporanea. Il watchdog è rimasto attivo.

Ripetute le quattro prove di installazione pulita, passaggio fra tag,
aggiornamento alla revisione e ripristino. Dopo ciascuna prova il socket
e l’ora di avvio del Core principale sono rimasti invariati. Durante
la ripetizione non sono comparsi avvisi del watchdog o errori di ASM
e del Marketplace.

## Fase 22A

La [guida dei servizi](RIFERIMENTO_SERVIZI_IT.md) descrive i 60 servizi
registrati e i 252 campi dei moduli HA. Gli schemi accettano anche
[dieci campi di compatibilità](MATRICE_COMANDI_IT.md#campi-e-conferme).
Il test confronta le schede con i servizi registrati e valida 59 esempi
YAML senza invocare i servizi. Per le due eliminazioni verifica anche
che nel manuale tutto l'esempio sia commentato. Il controller interno
delle luci composte è documentato senza un esempio eseguibile.

La fase riguarda il pannello e i documenti. Restano distinti i risultati
delle [letture di laboratorio](#fase-21h) e delle
[modifiche su oggetti temporanei](#fase-21f).

## Fase 21H

La [revisione dei testi e degli esiti](VERIFICA_PANNELLO_IT.md#fase-21h)
modifica solo il pannello. Verificate le definizioni dei 60 servizi,
i 252 campi e la rispettiva obbligatorietà. Il controller per i template
rimane interno. Le tre richieste anonime alle API sono state respinte.

| Verifica | Servizi eseguiti in laboratorio | Esito |
|---|---|---|
| Primo accesso dal pannello a 380 px | `check_alexa_session`, `refresh_inventory`, `audit_alexa_to_ha` | Confermati file e revisione per ogni risposta. Ricerca, simulazione e collegamenti agli strumenti senza altri invii. |
| Stanze e comandi | `list_rooms`, `build_voice_command_report` | Cinque simulazioni per stanza. Gli stati sconosciuti nel laboratorio limitano le previsioni. |
| Luce composta | `build_master_feature_create_plan` | Tre sezioni YAML con identificativi sintetici. Nessuna installazione di luci. |
| Controllo esteso | `run_voice_ready_check` | 22 passi riusciti, 13 facoltativi non disponibili, zero errori e zero blocchi. |

Le prove di coda e ripristino di questa fase usano risposte simulate.
Per le scritture reali e le operazioni inverse resta valida la
[prova della fase 21F](#fase-21f). Ripristinate le opzioni e verificati
i report originali e gli identificativi delle entità di diagnostica.

## Fase 21G

Il cambio della [vista iniziale](VERIFICA_PANNELLO_IT.md#fase-21g) interessa
solo il pannello. Verificati 54 file, 60 definizioni di servizi, 252 campi
con le rispettive obbligatorietà e tre accessi anonimi respinti.

| Percorso | Esecuzione di laboratorio | Limite della prova |
|---|---|---|
| Primo accesso | `check_alexa_session`, `refresh_inventory`, `audit_alexa_to_ha` | Controllati file e revisione del report restituito da ogni chiamata |
| Stanze e simulazioni | `list_rooms`, `build_voice_command_report` | Cinque tipi di comando per stanza. Gli stati sconosciuti nel laboratorio restano da verificare |
| Luce composta | `build_master_feature_create_plan` | Tre sezioni YAML con identificativi di esempio. Nessun dispositivo installato |
| Controllo esteso | `run_voice_ready_check` | Su 35 passi, 22 riusciti e 13 facoltativi non disponibili. Nessun errore o blocco |

Opzioni, report iniziali e identificativi delle entità di diagnostica
verificati a fine prova. Per le scritture reali su oggetti temporanei fa
fede la [fase 21F](#fase-21f). La 21G ha ripetuto i casi di modifica e di
esito incerto con dati sintetici.

## Fase 21F

Il [collaudo della vista guidata](VERIFICA_PANNELLO_IT.md#fase-21f)
ha usato oggetti temporanei. Gli schemi dei 60 servizi e dei 252 campi
sono stati confrontati con quelli caricati da Home Assistant.

| Servizio | Percorso verificato | Riscontro |
|---|---|---|
| `check_alexa_session`, `refresh_inventory` | Lettura da Casa e aggiornamento dopo le modifiche | Inventario completo, riferimenti e conteggi confrontati con le letture precedenti |
| `build_rename_advisor`, `rename_group` | Stanze, anteprima e conferma del cambio di nome | Identificativo del gruppo invariato, nome ripristinato con una seconda proposta |
| `build_rename_advisor`, `rename_endpoint` | Scheda del dispositivo virtuale | Nuovo nome verificato e nome iniziale ripristinato |
| `build_room_membership_editor`, `add_endpoint_to_group`, `remove_endpoint_from_group` | Aggiunta, spostamenti di andata e ritorno, rimozione | Entrambe le appartenenze presenti a metà di ogni spostamento. Controllo finale dopo la rimozione |
| `build_repair_plan`, `apply_repair_plan` | Preparazione tramite servizi amministrativi ASM | Creazione di un gruppo vuoto per piano con anteprima, impronta del piano e verifica dell'identità |
| `delete_group`, `delete_endpoint` | Pulizia tramite servizi amministrativi ASM | Anteprima e conferma solo sugli oggetti di prova identificati. Gruppi controllati vuoti prima della cancellazione |

Il ritorno allo stato iniziale per le modifiche dirette usa nuove azioni
inverse. La procedura non usa `rollback_apply_report` e non estende le
operazioni ammesse nella coda del pannello.

## Fase 21E

Su Core 2026.12.2 abbiamo confrontato la registrazione dei 60 servizi e
dei 252 campi, inclusi i vincoli sui campi obbligatori. La fase riguarda il
[percorso di conferma](VERIFICA_PANNELLO_IT.md#fase-21e). Le prove di
esecuzione precedenti restano identificate dalle rispettive fasi.

| Operazione | Prova | Risultato |
|---|---|---|
| Sessione, inventario, confronto HA | Laboratorio autenticato, cartella report inizialmente vuota | Report associati alle richieste. Configurazioni incoerenti respinte. |
| `build_rename_advisor` e `rename_group` | Proposta e anteprima sul catalogo reale | Revisione del piano verificata, esito `DRY_RUN`. Una nuova lettura ha confermato nomi e identificativi invariati. |
| Conferma della rinomina | Pannello e risposte del laboratorio riprodotti offline con credenziali fittizie | Esc su desktop e Annulla su mobile, zero richieste di esecuzione. |
| Rinomina e appartenenze dei dispositivi | Esecuzione simulata in entrambe le viste | Verifiche su ordine, doppio clic, scadenza, selezione cambiata e mancato riscontro nella destinazione. |
| Stanze, voce e luce composta | Report su Core e coppia di prova con identificativi sintetici | Tre anteprime YAML. Nessuna installazione di frammenti o comando fisico. |
| Controllo esteso | 35 passaggi | 22 riusciti, 13 facoltativi non disponibili, zero errori e zero blocchi. |

## Fase 21D

Il [confronto delle interfacce](VERIFICA_PANNELLO_IT.md#fase-21d) riguarda
il pannello. I 60 servizi, i 252 campi e i vincoli di esecuzione restano
invariati. Le prove di questa fase integrano le righe storiche.

| Ambito | Evidenza della fase |
|---|---|
| Sessione, inventario, confronto HA | Letture autenticate con report associati alla richiesta. |
| Stanze e voce | Lettura stanze e report vocale su Core. Simulazioni locali nelle due viste senza invio di comandi vocali. |
| Controllo esteso | 35 passaggi, 22 riusciti, 13 facoltativi non disponibili, zero errori o blocchi. |
| Luci composte | Tre frammenti YAML da ID sintetici su Core. Nessuna installazione o attuazione. |
| Coda e modifiche | Client simulati per anteprima, annullamento, esecuzione e mancata conferma della destinazione. |
| Confronto inventari e recupero | Verifiche dell'interfaccia con report sintetici, inclusi confronto saltato e origine non più disponibile. |

## Fase 21C

Confermati 60 servizi, 252 campi e gli stessi requisiti di esecuzione.
Le 61 voci della [nuova navigazione](MATRICE_COMANDI_IT.md#fase-21c)
riusano il catalogo esistente. `control_master_light` resta interno.

Sul laboratorio sono stati richiamati dal percorso API del pannello
`check_alexa_session`, `refresh_inventory`, `audit_alexa_to_ha`,
`list_rooms`, `build_voice_command_report`, `build_master_feature_create_plan`
e `run_voice_ready_check`. Verificata la corrispondenza tra richiesta,
file e revisione del report. L'analisi estesa ha restituito 22 passaggi
riusciti e 13 facoltativi non disponibili, senza errori o blocchi.
Il piano luce usa ID sintetici. Le prove di scrittura e ripristino della
21C sono simulate. Le prove reali delle fasi precedenti restano distinte.

## Fase 21B

Verificati sul laboratorio i 54 file installati, il contenuto del pannello
servito e gli schemi di tutti i 60 servizi con 252 campi. Le tre API per
dati, riepilogo e azioni hanno negato le richieste anonime.

| Azione del pannello | Servizio | Evidenza reale |
|---|---|---|
| Verifica della sessione | `check_alexa_session` | L'account configurato in AMP ha risposto. La lettura corrente è distinta dallo storico. |
| Leggi dispositivi e stanze | `refresh_inventory` | Inventario completo, con categorie e appartenenze. |
| Confronta con Home Assistant | `audit_alexa_to_ha` | Report distinto, con file e revisione verificati. |
| Aggiorna analisi · 35 passaggi | `run_voice_ready_check` | 22 riusciti, 13 facoltativi senza YAML, zero errori, blocchi o passaggi saltati. |

Ricerca, filtri, apertura scheda e ritorno alla lista non aggiungono
servizi. Il modulo di opzioni HA è stato provato con una cartella temporanea.
Le risposte reali sono state riprodotte in memoria per provare la scheda su
desktop e telefono. A fine prova sono stati verificati il ripristino delle
opzioni e le impronte dei report precedenti. Nessuna scrittura su Alexa.

## Fase 21A

Il candidato successivo alla beta.2 mantiene i 60 servizi e i 252 campi
con gli stessi vincoli di obbligatorietà. Il confronto degli schemi su
Home Assistant copre tutti i servizi. Le chiamate effettive di questa fase
coprono le letture del pannello indicate qui sotto.

| Analisi da `run_voice_ready_check` | Riusciti | Facoltativi senza YAML | Saltati | Bloccati | Errori |
|---|---:|---:|---:|---:|---:|
| Primo inventario | 21 | 13 | 1 | 0 | 0 |
| Secondo inventario | 22 | 13 | 0 | 0 | 0 |

Il primo `diff_inventory` richiedeva due inventari. Alla seconda lettura
il confronto è riuscito. In entrambe le analisi mancava il file facoltativo
`alexa.yaml`. La chiamata separata a `list_rooms` ha restituito un nuovo
report. Per ogni gruppo il riepilogo espone il nome e i conteggi dei membri
e dei sottogruppi. Le prove di scrittura della fase 21A usano dati simulati.

## Matrice della beta.2

**15 dicembre 2026 · Beta `0.1.0-beta.2` · Matrice cumulativa.**
HAOS 18.4, Core 2026.12.2 e Alexa Media Player (AMP) 5.24.1 con una sessione
autenticata. La prova in laboratorio ha confrontato i 53 file del pacchetto,
comprese le due icone. I cicli precedenti usavano 51 file.
La [fase 18B](#fase-18b) usa un’installazione separata con due luci fisiche.
La [fase 18A](#fase-18a) verifica il Marketplace e l’aggiornamento alla beta.
Le [fasi 14I–16](#beta-1) coprono luci composte, aree, voce e installazione.
La [fase 14H](#fase-14h) verifica gli inventari estesi, la ricerca e gli omonimi.
La [fase 14G](#fase-14g) verifica i comandi diretti dal modulo dispositivo.
La [fase 14F](#fase-14f) completa la verifica delle quattro azioni di coda su Alexa.
La [fase 14E](#fase-14e) verifica la proposta di rinomina dai pulsanti.
La [fase 14D](#fase-14d) documenta la scrittura su un gruppo Alexa vuoto.
La [fase 14C](#fase-14c) documenta il collaudo completo del 12 dicembre.
Il [confronto con la 14A](#rilievi)
riassume i sei casi riprodotti su `caf3278` e verificati dopo la correzione.

**Fase 14C · 60 servizi chiamati singolarmente.** 59 hanno prodotto un report JSON
distinto, verificato tramite evento, lettura del file e impronta SHA-256.
Il controller interno della luce composta ha segnalato il rifiuto tramite
evento. La sua anteprima positiva richiede una luce Matter registrata.
Per i 17 servizi con `execute` la prima prova ha usato `execute=false` e,
dove previsto, `confirm=false`. Sette sono poi stati eseguiti su dati locali
di prova. Nessuna attuazione fisica o prova a voce.
Le [prove sui pulsanti](MATRICE_COMANDI_IT.md) hanno un perimetro separato.

| Servizi con possibilità di esecuzione | Riscontro in anteprima nella 14C |
|---|---|
| 14 con una proposta concreta | 03, 07, 16, 20, 38, 40–43, 45–47, 50 e 58. Alcuni richiedevano dati sintetici. |
| 1 operazione saltata | 44 ha protetto il gruppo con membri. |
| 1 senza destinazioni valide | 48 non ha trovato corrispondenze nei registri locali. |
| 1 bloccato dai prerequisiti | 59 richiede una luce Matter registrata anche per l'anteprima. |

**Prima di applicare un piano** rigenera i report creati con la versione
precedente e verifica l'anteprima. In 13 e 57 è obbligatorio selezionare
almeno una proposta. In 20 `actions` è invece un filtro facoltativo.
Se manca o è vuoto, ASM usa le azioni sicure del piano. Il laboratorio
non replica i dispositivi della casa. Non usare un suo piano per ripulire
un account condiviso.

## Fase 18B

Su Core 2026.12.1 abbiamo usato due luci composte già configurate,
ciascuna con relè dedicato e lampadina Matter. I comandi sono passati
dalle luci template al servizio 59. Abbiamo confrontato eventi ASM,
stati HA, letture Matter e potenza sui due canali. Il controller iniziale
differiva dal sorgente della beta anche a parità di versione dichiarata.

| Prova iniziale | Riscontro |
|---|---|
| Avvio e ripristino | Entrambe hanno completato l’avvio da spente. Dopo lo spegnimento del relè e circa 11 s senza alimentazione, il comando con bianco a 4.000 K e livello 96 è riuscito in circa 9 e 11 s. |
| Luminosità e bianco | Entrambe hanno riportato i livelli 1 e 255. Per 2.700, 3.000, 4.000 e 5.500 K abbiamo letto rispettivamente 2.702, 3.003, 4.000 e 5.524 K. |
| Colore | Rosso RGB e verde HS confermati su entrambe. Al passaggio da bianco a blu RGB una sola luce ha restituito HTTP 500 con `color_verification_failed`. |
| Spegnimento | Entrambi i relè e le due luci composte risultavano spenti con 0 W sui canali al termine. |

Dei 26 comandi iniziali, 25 hanno restituito HTTP 200. Nel caso fallito
HA indicava già la tonalità corretta ma saturazione al 34,6%. Una lettura
indipendente dello stesso nodo, senza un nuovo comando, ha confermato il
100%. Riproducendo la sequenza registrata, il controller precedente ha
segnalato l’errore e il nuovo ha confermato il blu con due letture e una
sola scrittura. Il secondo controllo resta entro la finestra originale.

Abbiamo aggiornato il solo modulo di controllo e riavviato Core.
Abbiamo verificato le impronte del componente, il pacchetto YAML invariato
e la disponibilità degli stessi 60 servizi. Con `execute=false` e
`confirm=false` entrambe le anteprime del servizio 59 hanno restituito
HTTP 200 ed evento `preview`. Le anteprime sono escluse dal conteggio
dei comandi fisici.

Nella ripetizione sono riusciti 25 comandi su 26. Entrambi i passaggi
dal bianco al blu sono stati confermati da una lettura indipendente.
Su una luce, dopo il ritorno della corrente, HA riportava ancora il
livello 97 anziché 40. Il servizio ha segnalato `level_verification_failed`.
In quel momento mancava una seconda lettura indipendente, quindi non
sappiamo se il livello fosse rimasto invariato anche sulla lampadina.
Due ulteriori riaccensioni con la stessa richiesta hanno dato esito
positivo dopo 12,85 e 10,02 s, con verifica diretta del nodo in entrambi i casi.

Per questo il controllo di avvio, quando è richiesta la luminosità,
interroga insieme alimentazione e livello prima del comando. Se la prima
lettura di verifica riporta ancora un valore diverso, ASM può ripeterla
una volta entro la stessa finestra. Una discordanza persistente resta
un errore. Nessuna scrittura viene ripetuta automaticamente.

**Collaudo del controller `65289a0`.** Dopo l’aggiornamento del solo
controller e il riavvio di Core abbiamo ritrovato gli stessi 60 servizi,
con i due abbinamenti invariati. In entrambe le accensioni a freddo
la luce composta e la lampadina in HA hanno riportato il livello richiesto
di 40 su 255. La lettura diretta Matter ha restituito 41 in entrambi i
casi. I comandi si sono conclusi in 9,53 e 10,53 s. Questi tempi includono
le verifiche del controller, oltre alla riconnessione.

I 26 comandi finali, 13 per lampadina, hanno restituito HTTP 200 con
evento ASM coerente e senza avvisi. Le dieci letture dirette Matter
hanno confermato avvio a freddo, massimo, minimo, blu e ripristino
dopo il taglio dell’alimentazione. Per i livelli HA 255 e 1 abbiamo
letto rispettivamente 254 e 2 sul nodo. Al ripristino, entrambe le
luci hanno raggiunto il livello 96 con bianco a 4.000 K in circa 10 s.
Al termine entrambe le luci composte e i relè risultavano spenti con
0 W. Il dato della sola lampadina può persistere dopo il taglio della
corrente. Gli eventi di esito non indicano quante letture interne
siano state necessarie.

Queste prove misurano il riscontro dei dispositivi. Non comprendono
misure ottiche, comandi vocali o modifiche al catalogo Alexa.

## Fase 18A

Su Core 2026.12.2 abbiamo usato il [Marketplace integrato](https://www.hacs.xyz/docs/marketplace/).
Il catalogo ha riconosciuto il repository personalizzato come integrazione.
Disattivando le versioni preliminari, la proposta era il commit `2d13347`.
Includendole, il Marketplace ha proposto il tag `0.1.0-beta.1`.

| Prova | Riscontro |
|---|---|
| Installazione | Con la cartella del componente vuota e la configurazione HA conservata, il comando di installazione del Marketplace ha scaricato `0fdac9f`. Tutti i 147 file corrispondevano alla revisione, compresi 51 file del componente. |
| Primo riavvio | Caricati ASM e AMP. L’entità di aggiornamento segnalava la beta disponibile. Il pannello indicava revisione installata e tag proposto. |
| Aggiornamento | Dal pannello, **Aggiorna** e conferma della versione. Scaricati 151 file su 151 del tag. Dei 53 file necessari, 14 erano nuovi o cambiati. Tutti i 53 coincidevano con lo ZIP manuale. |
| Secondo riavvio | Il pannello indicava la beta installata e configurata. Dopo l’aggiornamento delle informazioni del repository, versione installata e disponibile coincidevano. Nessun aggiornamento pendente. |
| Persistenza | Stessa voce di configurazione, opzioni, inventario, impronta dei report e 19 identificativi diagnostici. Verificati 60 schemi, 252 campi e relativi obblighi dopo entrambi i riavvii. |
| Distribuzione | Il tag comprendeva 98 file di test nella cartella del componente. Spostati in `tests/integration/` nel sorgente. In una directory temporanea, l’estrattore del Marketplace e il validatore del manifest hanno accettato il nuovo archivio con i soli 53 file previsti. |
| Configurazione vuota | Archiviati fuori dal componente i soli 98 file di test verificati. Ripetuti in un Core isolato la prima configurazione, il rifiuto del duplicato, il ricaricamento e la rimozione. Disponibili 60 servizi e 19 entità diagnostiche. |

Era disponibile una sola release pubblica. Il primo passaggio usa il
comando WebSocket del Marketplace con la revisione completa. Per il secondo
abbiamo usato il pulsante nel browser. I due manifest riportano la stessa
versione, quindi abbiamo confrontato anche le impronte dei file. La
[fase 22B](#fase-22b) ha poi provato il passaggio tra i due tag pubblicati.
La correzione del pacchetto non cambia il tag già distribuito.
Questa fase non ha ripetuto
le scritture su Alexa delle prove precedenti.

## Beta 1

**14I · Luci composte.** Il servizio 27 ha prodotto tre frammenti YAML e
sei avvisi per le azioni degli script mancanti. La modalità Matter ha bloccato
il piano con una luce non registrata. Un processo separato dello stesso Core
ha caricato entrambi i template con gestori simulati. Per ciascun template
abbiamo verificato accensione, luminosità, rosso con luminosità, tonalità e
saturazione, bianco a 3500 K con luminosità, blu e spegnimento. Il template
Matter ha letto gli estremi della lampadina simulata con un arrotondamento
di 3 K sul limite inferiore.

Il test integrato del servizio 59 usa il controller reale con un client Matter
simulato. Parte da una lampadina irraggiungibile e senza alimentazione,
controlla RGB e luminosità, torna al bianco e verifica lo spegnimento.
Le regressioni coprono relè fermo, letture incoerenti e spegnimento parziale.
L’HTTP 400 riportato in tabella documenta il rifiuto osservato in laboratorio
senza un nodo Matter. Rimane da verificare un ciclo fisico di alimentazione.

**14L · Stanze e voce.** Le prove sintetiche coprono nomi ambigui, aree
ereditate, appartenenze duplicate, entità riapparse, dispositivi esterni,
membri non identificati e tapparelle prive di un controller compatibile.
In 38 l’anteprima salta le correzioni di direzione opposta per la stessa
entità. L’esecuzione le rifiuta prima della prima scrittura. In 39 restano
bloccate. Seleziona una direzione in 38 e rigenera il piano 37 dopo
l’aggiornamento. In caso di timeout o di destinazione non confermata la
stanza originale rimane assegnata. Il contesto dell’Echo e l’interpretazione
vocale effettiva restano da verificare sull’impianto.

**15–16 · Pannello e installazione.** In un Core temporaneo con configurazione
vuota abbiamo creato la voce ASM, verificato il rifiuto del duplicato,
scaricato, ricaricato e rimosso la voce. Il Core di laboratorio aggiornato
ha caricato ASM e AMP con 60 servizi, 252 campi e 19 entità diagnostiche.
Ripetute le [prove di lettura estesa](#fase-14h) con 604 dispositivi
sintetici. Sul catalogo autenticato, 22 passaggi riusciti e 13 facoltativi
indisponibili su 35. Nessun errore. Verificati anche i report 27, 37, 39,
49, 52 e 53. Ripristinate opzioni e cartella dei report. Nessuna nuova
scrittura sul catalogo Alexa in questa fase. La tabella conserva gli esiti
storici delle scritture e delle prove non ripetute.

## Fase 14H

Abbiamo confrontato 51 file installati, 19 entità diagnostiche, 60 schemi
e 252 campi. La prova funzionale riguarda le operazioni indicate in questa
sezione. Per gli altri servizi valgono i collaudi precedenti. La ricerca
usa letture del pannello e non richiede un nuovo servizio di Home Assistant.

| Prova | Risultato | Limite della prova |
|---|---|---|
| Inventario sintetico sull’istanza di prova | 604 dispositivi, 525 gruppi e 523 appartenenze in tre risposte del pannello. Verificate 13 pagine da massimo 50 dispositivi, ricerca oltre la riga 500 e quattro omonimi, due dei quali bloccati. | Chrome ha usato le risposte GET dell’installazione. Nessuna scrittura dal browser. |
| Richieste di pagina errate sulla stessa istanza | HTTP 400 per indice negativo o ripetuto e HTTP 409 per revisione diversa. | Opzioni e report originali verificati al termine. |
| Chrome a 1366 e 380 pixel con trasporto Amazon simulato | 608 dispositivi, 522 gruppi, 523 appartenenze. Sei voci con nome o alias condiviso, tre bloccate. Rinominato il solo omonimo scelto e verificato l’altro. | Verificati anche alias, ID esatto, filtro gruppi, conflitto dopo l’anteprima, destinazione assente e ultima pagina di revisione errata. |

**Catalogo Alexa reale.** Il catalogo autenticato rientrava nella prima
pagina API. Il pannello installato, pilotato da Chrome con trasporto
limitato alle richieste di prova, ha verificato la navigazione fra pagine,
il filtro duplicati e la ricerca del dispositivo e delle stanze. Come nella
14G abbiamo usato un dispositivo virtuale pubblicato da una skill esistente
e due gruppi temporanei creati con 37 e 38. Nessun dispositivo preesistente
è stato modificato. La prova non include comandi vocali o fisici.

Dopo un annullamento senza modifiche, cinque conferme hanno prodotto sei
scritture precedute dalle relative anteprime. Con 60 e 42 abbiamo cambiato
il nome e infine ripristinato quello originale. Con 22, 45 e 46 abbiamo
aggiunto il dispositivo ad A, spostato in B e rimosso da B. Il servizio
01 ha confermato entrambe le stanze prima della rimozione da A e la sola
B subito dopo. La coda è rimasta vuota al ricaricamento.

Le cinque proposte incoerenti descritte nella 14G hanno restituito di
nuovo HTTP 409, senza report né permessi di anteprima. I servizi 44 e 47
hanno eliminato i gruppi vuoti e il dispositivo virtuale. Tre letture hanno
confermato i nomi, le identità mascherate, le appartenenze e le gerarchie
iniziali. Ripristinate le opzioni e rimossi i soli report di prova.

Il [percorso nel pannello](VERIFICA_PANNELLO_IT.md#fase-14h) descrive i
filtri e le condizioni che richiedono un aggiornamento dell’elenco.

## Fase 14G

**Dal pannello al catalogo Alexa.** Dopo l'aggiornamento dell'istanza di
prova abbiamo confrontato i 60 servizi e i 252 campi con gli schemi
installati. Le prove funzionali di questa fase riguardano il nuovo modulo
e le operazioni indicate sotto. Le altre righe conservano le evidenze
delle fasi precedenti.

Come nella 14F, una skill già configurata ha pubblicato un dispositivo
virtuale temporaneo. I servizi 37 e 38 hanno creato due gruppi vuoti.
Chrome ha caricato il pannello installato tramite un collegamento di prova
che inoltrava le richieste alla sua API autenticata. Abbiamo usato i pulsanti
del [modulo](VERIFICA_PANNELLO_IT.md#fase-14g) per generare le proposte.

| Operazione dal modulo | Servizi | Riscontro |
|---|---|---|
| Annullamento | 60 e anteprima 42 | Il nome iniziale è rimasto invariato, il campo di conferma si è svuotato. |
| Rinomina | 60 → 42 → 01 | Nuovo nome verificato sullo stesso identificativo. |
| Aggiunta ad A | 22 → 45 → 01 | Il dispositivo appartiene solo ad A. |
| Spostamento da A a B | 22 → 45 → 01 → 46 → 01 | Il primo inventario conferma A e B. Quello finale conferma solo B. |
| Rimozione da B | 22 → 46 → 01 | Il dispositivo resta nel catalogo senza stanze. |
| Ripristino del nome | 60 → 42 → 01 | Nome originale sullo stesso dispositivo, coda vuota anche dopo il ricaricamento. |

Il ciclo completo comprende cinque conferme e sei scritture, ognuna con
anteprima. Una prima rinomina era già riuscita quando si è interrotto il
salvataggio locale delle prove. Prima di ripetere il ciclo abbiamo verificato
il risultato e ripristinato il nome dal modulo. Queste due rinomine sono
aggiuntive.

**Richieste respinte.** L'API ha restituito HTTP 409 per nome occupato,
identità della stanza incoerente, appartenenza assente, nome di partenza
obsoleto e campo inatteso. Nessuna di queste cinque richieste ha prodotto
un permesso di anteprima o un report. Le prove con dati sintetici includono
anche collisioni successive all'anteprima e destinazioni senza conferma.

**Pulizia.** I servizi 44 e 47 hanno eliminato i due gruppi vuoti e il
dispositivo di prova dopo anteprime e conferme separate. Abbiamo confrontato
nomi, identificativi mascherati, appartenenze e gerarchie con l'inventario
originale. Nessuna prova fisica o vocale.

## Fase 14F

**Dispositivo virtuale e due stanze temporanee.** Un adattatore HA ha
generato in memoria un `input_boolean`. Una skill Smart Home già configurata
ha inviato un solo `AddOrUpdateReport`. Dopo HTTP 202 il servizio 01 ha
confermato nel catalogo il nuovo dispositivo, il produttore, l'identità HA
e l'assenza di assegnazioni. L'invio mirato esterno non verifica il servizio
03 né l'adozione automatica mediante 38.

Abbiamo fornito al servizio 39 proposte manuali in una cartella separata.
La coda JavaScript del pannello, eseguita in Node con controlli di interfaccia
simulati, ha usato l'API autenticata dell'installazione di prova. Per ciascuna
delle sei scritture abbiamo verificato la revisione del piano, il permesso
di anteprima, la conferma `EXECUTE` e l'esito su un unico bersaglio.

| Passaggio | Operazione | Verifica con un nuovo inventario |
|---|---|---|
| Preparazione | 37 e 38, due piani da un'azione con impronta e anteprima | A e B hanno identificativi distinti, zero membri e nessun sottogruppo. |
| Rinomina | 42, nome corrente e nome di prova | Nuovo nome sullo stesso identificativo. |
| Assegnazione | 45, aggiunta ad A | Solo A contiene il dispositivo. |
| Spostamento | Selezionati 46 su A e poi 45 su B | La coda aggiunge prima B. Il servizio 01 conferma A e B. Dopo la rimozione da A un altro inventario mostra solo B. |
| Ripristino | 46 su B, poi 42 per il nome iniziale | Nessuna stanza assegnata e nome originale sullo stesso dispositivo. |
| Pulizia | 44 per ciascun gruppo vuoto e 47 per il dispositivo, con anteprime e conferme separate | Tre letture successive confermano l'assenza degli oggetti temporanei. |

Il confronto finale comprende identificativi mascherati, nomi, appartenenze
e gerarchia dei gruppi preesistenti. Abbiamo verificato anche le opzioni,
le impronte dei report originali e i file installati. Il ripristino in coda
ha richiesto operazioni inverse esplicite. Le eliminazioni sono state eseguite
separatamente. Nessun comando vocale o fisico.

La [guida allo spostamento](VERIFICA_PANNELLO_IT.md#fase-14f) distingue la
verifica automatica della destinazione dal controllo finale dell'operatore.
La mancata conferma dopo un'aggiunta è coperta da una prova simulata.

## Fase 14E

**ASM-026 corretto.** Il servizio 60 produce una proposta per la coda
partendo dal gruppo e dal nome scelti nel pannello. Il 43 richiede ancora
un'anteprima valida e la conferma. Nessun campo aggiunto ai moduli HA.

| Ambiente | Prova | Riscontro |
|---|---|---|
| Seconda istanza HA, AMP autenticato | Pulsanti del pannello installato, inventario 01, proposta 60 e anteprima 43 | Tre risposte HTTP 200. Un solo gruppo individuato, report `DRY_RUN` riletto e coda svuotata. Una proposta con nome occupato è stata respinta dall'API con HTTP 409. |
| Stessa istanza dopo la prova | Altra lettura 01 e confronto con la prima | Nessuna esecuzione su Alexa in 14E. Identificativi, nomi, appartenenze e gerarchia invariati. |
| Chrome con dati sintetici | Percorso completo a 1366 e 380 pixel, compreso annullamento | Zero scritture prima della conferma. Una sola rinomina simulata per prova, seguita dalla rilettura dello stesso gruppo con il nuovo nome. |
| Test locali | Piani 39 e 40, suggeritore 60 e coda 43 | Revisione manuale, nessuna applicazione automatica. Bloccati nomi occupati, piani superati, identità cambiate, proposte revocate o duplicate e inventari incompleti. |

Il nuovo percorso completo con scrittura è stato verificato con Alexa
simulata. La scrittura reale in 14D partiva da un input predisposto a mano.
Vedi la [procedura nel pannello](VERIFICA_PANNELLO_IT.md#fase-14e).

## Fase 14D

Il 14 dicembre sono stati richiamati 01, 02, 37, 38, 39, 43 e 44.
La sessione AMP era autenticata. Le scritture hanno riguardato un solo
gruppo temporaneo su Alexa. Nessun dispositivo ha ricevuto comandi.

| Passaggio | Operazione | Riscontro |
|---|---|---|
| Prima della prova | 02 e 01, sessione e inventario completo | Entrambi i nomi di prova erano liberi. |
| Creazione | 37 e 38, anteprima e conferma con impronta e limite di una modifica | Un nuovo identificativo, zero membri, nessun gruppo padre o figlio. |
| Proposta | 39, input manuale in una cartella separata, eliminazioni disabilitate | Una rinomina da riesaminare. Il suggeritore non l'ha generata autonomamente. |
| Rinomina | 43 via coda JavaScript, anteprima, conferma `EXECUTE` e verifica dei due report | Una sola azione. Esiti `preview` ed `executed`. La risposta di Alexa e una nuova lettura confermano il nuovo nome sullo stesso identificativo. |
| Eliminazione | 44 via servizio HA, dopo una nuova lettura e un'anteprima sul nome aggiornato | Gruppo ancora vuoto. Alexa ha restituito l'identificativo atteso. Due inventari successivi confermano l'assenza del gruppo e di entrambi i nomi. |

Il confronto ha verificato identificativi mascherati, nomi, appartenenze
e gerarchia di tutti i gruppi preesistenti. I dati iniziali e finali
coincidono. Ripristinate le opzioni del pannello e verificate le impronte
dei report originali. L'eliminazione è un'azione separata dal ripristino 41.

**ASM-026 · Rilevato in 14D e corretto in 14E.** Il servizio 39 classificava
la proposta come `unsupported_or_not_implemented`, benché la coda la eseguisse.
La [verifica del pannello](VERIFICA_PANNELLO_IT.md#fase-14d) descrive
il percorso provato e il limite nella generazione della proposta.

## Fase 14C

| Prova | Risultato verificato | Come si recupera |
|---|---|---|
| 16, 20, 58 · File | Su tre file sintetici con fine riga Windows, la conferma mancante blocca la modifica. Con conferma il contenuto corrisponde all'anteprima. Una seconda applicazione restituisce `NO_CHANGE` e non crea una nuova copia. | Ripristino manuale da `backup_path` eseguito per tutti e tre. SHA-256 identico tra originale, copia e file ripristinato. |
| 07 · Pulizia | Con un prefisso riservato al test, una cancellazione bloccata senza conferma, poi un file rimosso e il più recente conservato. Gli altri file sono rimasti intatti. | La pulizia non ha un comando inverso. Usare solo file sacrificabili per la prova. |
| 37–38 · Piano HA | Creazione di un piano e associazione dell'unica area temporanea indicata. Una nuova proposta per lo stesso stato restituisce `already_correct`. | Rimossi area e piano tramite i registri HA. Elenchi finali identici a quelli iniziali. Il servizio 41 non gestisce questa operazione. |
| 50 → 41 · Area HA | Assegnata una diagnostica ASM all'area temporanea. La stessa proposta è diventata obsoleta. Il ripristino ignora un report di sola anteprima. | Ripristino effettivo tramite 41 sul report di esecuzione. Secondo tentativo saltato con `stale_entity_area_rollback`. |
| 42, 43, 45, 46 · Coda | Servizi e gestore del pannello installati, richieste sintetiche e trasporto Amazon simulato in un processo isolato. Eseguite due rinomine, un'aggiunta e una rimozione. Sei riutilizzi del permesso respinti, come i cambi di piano o destinazione. | Le azioni dirette di coda non producono un piano inverso. In una prova separata 38 ha eseguito due rinomine e 41 ha ripristinato lo stato precedente del catalogo simulato. |

Con AMP autenticato, l'API del pannello ha rilasciato quattro permessi di
anteprima distinti per 42, 43, 45 e 46. Ogni report corrispondeva alla
revisione restituita e individuava un solo bersaglio. Una revisione errata
ha prodotto 409. Le proposte erano sintetiche, il catalogo reale è stato
consultato in sola lettura. I permessi non sono stati usati per scrivere.

**Correzioni verificate**

- **ASM-022**. In 14B tre impronte errate e il percorso di esclusione
  non supportato in 48 producevano HTTP 500. Ora i servizi e l'API del
  pannello rispondono 400 indicando il campo, senza esporre percorsi o
  impronte. Verificati sia il piano ordinario sia quello fisico in 38.
  Le dieci richieste non hanno creato report o modificato le sorgenti.
- **ASM-023**. I tre servizi di scrittura conservano i byte originali in
  copie univoche. Test locali coprono anche due copie ravvicinate, errori
  di sincronizzazione su disco e variazioni del file prima della copia.
- **ASM-024**. Per ripristinare l'area di un'entità da 50, ASM controlla
  assegnazione e dispositivo prima di scrivere e rilegge il registro dopo.
  In caso di dati incompleti o superati, verificare l'area manualmente.
- **ASM-025**. Durante la 14C, 37 ha restituito HTTP 500 sulla creazione
  di un piano HA. Ora ASM legge anche il registro dispositivi iterabile
  di Core 2026.12.2. La prova completa con 38 è riuscita dopo la correzione.

## Come leggere la matrice

- La numerazione segue [services.yaml](../custom_components/alexa_surface_manager/services.yaml).
  I numeri nella colonna dello scenario rimandano alle righe che forniscono gli input.
  La colonna dei campi elenca le 252 occorrenze nei moduli HA. I nomi e
  l'obbligatorietà coincidono con i moduli caricati. Il test copre gli
  scenari indicati, senza esaurire ogni valore o combinazione.
- HTTP indica la risposta alla prova principale da amministratore. Conta
  l'esito del report o dell'evento, anche quando HA risponde 200. Un piano
  con zero candidati lascia da verificare il ramo con dati utilizzabili.
- Tutti i servizi hanno rifiutato il campo imprevisto con `invalid_format`
  via WebSocket. Tutti hanno risposto 401 all'utente standard via REST.
  I tentativi con l'utente standard non hanno generato report.
- I parametri aggiuntivi degli [schemi](../custom_components/alexa_surface_manager/service_schemas.py)
  sono stati provati a parte. `plan_path` è un alias di `report_path` nelle
  righe 06, 09–13, 20, 50 e 57. In 48 lo schema accetta `ignore_path`, ma
  il gestore rifiuta esplicitamente un percorso non vuoto perché la
  sincronizzazione non applica esclusioni. Sono 262 occorrenze lato servizio.
- In 20, 38 e 58, `expected_source_hash` identifica il report esaminato.
  Il controllo e l'applicazione leggono gli stessi byte. Per eseguire le
  correzioni fisiche in 38 sono obbligatori l'impronta e la selezione
  esplicita di `physical_changes`. Controllare separatamente il bersaglio.

[Inventario](#inventario) · [Esposizione](#esposizione) · [Analisi](#analisi) ·
[Luci composte](#luci-composte) · [Compatibilità](#compatibilità) ·
[Stanze e piani](#stanze-e-piani) · [Modifiche](#modifiche) ·
[Voce e regole](#voce-e-regole) · [Controller e nomi](#controller-e-nomi) · [Rilievi](#rilievi)

## Inventario

| N. | Servizio | Campi del modulo HA | Prerequisito o prova | HTTP | Esito | Riscontro |
|---|---|---|---|---|---|---|
| 01 | `refresh_inventory` | `output_dir` | Inventario autenticato, ricerca e verifiche dopo le modifiche | 200 | Lettura | 14H, rilettura intermedia e finale dello spostamento. Tre pagine del pannello verificate separatamente su dati sintetici. |
| 02 | `check_alexa_session` | `output_dir` | Sessione AMP disponibile | 200 | Lettura | Amazon ha risposto 200, stato `ok` e zero errori. |
| 03 | `start_discovery` | `skill_id`, `skill_stage`, `request_id`, `pams_partner_id`, `execute`, `confirm`, `output_dir` | Skill fittizia, stage LIVE | 200 | Anteprima | `DRY_RUN` senza errori. Senza Skill ID, `BLOCKED` per `missing_skill_id`. Nessuna ricerca inviata. |
| 04 | `diff_inventory` | `before_path`, `after_path`, `output_dir` | Due percorsi da 01 | 200 | Confronto | Identità, nomi e appartenenze stabili. Variazioni di alimentazione separate in `group_state_changes`. Nessuna modifica strutturale. ASM-018. |
| 05 | `build_post_discovery_drift` | `output_dir` | Report 03 e 04 | 200 | Analisi | `not_applicable` dopo la sola anteprima. Con ricerca simulata, nessun avviso per il solo stato e un avviso per un sottogruppo sostituito. ASM-018. |
| 06 | `export_report` | `report_path`, `report_prefix`, `format`, `sections`, `output_dir` | JSON con una sezione e una riga di prova | 200 | Esportazione | Riaperti Markdown e CSV, entrambi contengono il valore atteso. |
| 07 | `prune_reports` | `execute`, `confirm`, `keep_latest`, `keep_days`, `prefixes`, `output_dir` | Due file di prova, prefisso dedicato e un file da tenere | 200 | Pulizia locale | Un file temporaneo eliminato dopo conferma. Ultimo file conservato, altri file invariati. |

## Esposizione

| N. | Servizio | Campi del modulo HA | Prerequisito o prova | HTTP | Esito | Riscontro |
|---|---|---|---|---|---|---|
| 08 | `audit_alexa_yaml` | `yaml_path`, `output_dir` | YAML con un master virtuale e un riferimento obsoleto | 200 | Analisi | Due righe, un'entità assente da HA e due assenti dal catalogo. |
| 09 | `build_alexa_yaml_plan` | `report_path`, `output_dir` | Audit 08 | 200 | Piano | Tre azioni da rivedere, nessuna promossa automaticamente. |
| 10 | `build_yaml_editor` | `report_path`, `plan_report_path`, `output_dir` | Audit 08 e piano 09 | 200 | Analisi | Distingue una voce da modificare e un'entità mancante. |
| 11 | `build_yaml_cleanup_plan` | `report_path`, `output_dir` | Piano 09, poi prova errata con 08 | 200 | Piano | Due azioni da rivedere. Con l'audit al posto del piano restituisce 400 senza creare un report. ASM-021. |
| 12 | `build_semantic_yaml_plan` | `report_path`, `output_dir` | Modello 25 | 200 | Piano | Due azioni classificate come sicure sul modello sintetico. |
| 13 | `build_approved_yaml_plan` | `report_path`, `actions`, `approval_note`, `output_dir` | Piano 12 e una selezione esplicita | 200 | Piano | Una proposta completa approvata. `actions` obbligatorio. Azioni assenti, estranee, alterate o duplicate fanno rifiutare l'intera richiesta. ASM-017 e ASM-020. |
| 14 | `render_alexa_yaml` | `report_path`, `output_dir` | Audit 08 | 200 | Anteprima file | Una voce generata e una bloccata. File di origine intatto. |
| 15 | `render_semantic_policy` | `report_path`, `output_dir` | Modello 25 | 200 | Anteprima file | Una voce generata, zero blocchi o avvisi. |
| 16 | `apply_semantic_policy` | `report_path`, `semantic_policy_path`, `execute`, `confirm`, `output_dir` | Risultato 15 e file semantico di prova | 200 | Scrittura e recupero | Una modifica alla policy semantica. Secondo passaggio senza modifiche e ripristino manuale verificato. |

## Analisi

| N. | Servizio | Campi del modulo HA | Prerequisito o prova | HTTP | Esito | Riscontro |
|---|---|---|---|---|---|---|
| 17 | `build_voice_ready_report` | `output_dir` | Report della cartella isolata | 200 | Analisi | `critical` per entità non presenti nella seconda istanza. Nessuna fonte mancante nella sintesi. |
| 18 | `build_attention_report` | `output_dir` | Sintesi 17 e fonti disponibili | 200 | Analisi | Stessi totali e gravità di 17, con azioni rapide. Nessuna correzione eseguita. |
| 19 | `run_voice_ready_check` | `output_dir` | Controllo completo senza YAML facoltativo | 200 | Parziale | Beta 1, 22 passaggi riusciti e 13 facoltativi indisponibili su 35. Nessun errore. Verificata la revisione del report del pannello. |
| 20 | `apply_alexa_yaml_plan` | `report_path`, `expected_source_hash`, `yaml_path`, `actions`, `max_actions`, `execute`, `confirm`, `output_dir` | Piano 13, impronta, file YAML e limite di un'azione | 200 | Scrittura e recupero | Aggiunta una sola esclusione, poi ripristino da copia. Impronta errata respinta con 400. Vedi ASM-017 e ASM-023. |
| 21 | `list_rooms` | `output_dir` | Inventario Alexa | 200 | Lettura | Elenco dei gruppi con verifica dei nomi duplicati e dei gruppi vuoti. |
| 22 | `build_room_membership_editor` | `output_dir` | Selezione del dispositivo e ricerca della stanza | 200 | Proposta | 14G e 14H, aggiunta, spostamento e rimozione. In 14H HTTP 409 per identità della stanza incoerente o appartenenza assente. |
| 23 | `audit_complex_devices` | `output_dir` | Inventario con luci a colori | 200 | Analisi | Classifica le capacità colore e controlla i duplicati logici. |

## Luci composte

| N. | Servizio | Campi del modulo HA | Prerequisito o prova | HTTP | Esito | Riscontro |
|---|---|---|---|---|---|---|
| 24 | `validate_semantic_policy` | `semantic_policy_path`, `output_dir` | File semantico sintetico | 200 | Validazione | Un dispositivo valido, zero errori e avvisi. |
| 25 | `build_semantic_device_model` | `yaml_path`, `scripts_path`, `semantic_policy_path`, `package_paths`, `output_dir` | YAML, script, pacchetto e modello semantico di prova | 200 | Analisi | Un dispositivo da rivedere, due proposte, nessun errore di lettura. |
| 26 | `build_master_feature_wizard` | `report_path`, `output_dir` | Modello 25 | 200 | Analisi | Una scheda da rivedere e due azioni successive. |
| 27 | `build_master_feature_create_plan` | `name`, `master_entity`, `power_entity`, `feature_entity`, `area`, `supported_features`, `ha_state`, `verified_matter`, `display_category`, `package_path`, `yaml_path`, `semantic_policy_path`, `output_dir` | Piano per relè e luce virtuali, poi modalità Matter | 200 | Anteprima file | Beta 1, tre frammenti e avvisi per sei script mancanti. Nessun frammento in modalità Matter senza registrazione. Provati i template sul motore HA con gestori simulati. |

## Compatibilità

| N. | Servizio | Campi del modulo HA | Prerequisito o prova | HTTP | Esito | Riscontro |
|---|---|---|---|---|---|---|
| 28 | `build_native_discovery_preview` | `yaml_path`, `output_dir` | YAML con una sola luce virtuale on/off | 200 | Simulazione | Un endpoint pronto con tre capacità. Nessun invio ad Alexa. |
| 29 | `build_native_readiness_report` | `report_path`, `output_dir` | Anteprima 28 | 200 | Simulazione | Tre interfacce, una con direttive. Segnala un gestore da implementare anche con stato `ready`. |
| 30 | `build_native_state_report_preview` | `report_path`, `output_dir` | Anteprima 28 e stato HA virtuale | 200 | Simulazione | Due proprietà pronte, nessuna bloccata. |
| 31 | `build_native_directive_plan` | `report_path`, `output_dir` | Anteprima 28 | 200 | Simulazione | Due direttive e due righe di stato, nessuna mappatura manuale richiesta. |
| 32 | `build_native_handler_fixtures` | `report_path`, `output_dir` | Piano 31 | 200 | Simulazione | Due casi di prova creati e nessuno saltato. |
| 33 | `build_native_dispatch_dry_run` | `report_path`, `state_report_path`, `output_dir` | Casi 32 e proprietà 30 | 200 | Simulazione | Due direttive elaborate, zero errori e nessuna proprietà mancante sostituita da un segnaposto. Nessuna attuazione. |

## Stanze e piani

| N. | Servizio | Campi del modulo HA | Prerequisito o prova | HTTP | Esito | Riscontro |
|---|---|---|---|---|---|---|
| 34 | `audit_alexa_to_ha` | `domains`, `manufacturer`, `include_external`, `ignore_path`, `output_dir` | AMP e registri della seconda istanza | 200 | Analisi | Distingue entità HA assenti e dispositivi esterni ammessi. L'assenza locale non prova che un dispositivo sia dismesso. |
| 35 | `build_room_sync_plan` | `domains`, `manufacturer`, `include_external`, `include_empty_groups`, `ignore_path`, `output_dir` | Stanze Alexa e aree HA | 200 | Piano | Restituisce proposte da rivedere. Nessuna modifica automatica. |
| 36 | `build_room_assignment_editor` | `domains`, `manufacturer`, `include_external`, `ignore_path`, `output_dir` | Stanze Alexa e registri HA | 200 | Analisi | Separa le entità mancanti dai dispositivi senza stanza. |
| 37 | `build_repair_plan` | `physical_changes`, `domains`, `manufacturer`, `include_snapshot`, `output_dir` | Piano senza snapshot e direzioni alternative per HA e Alexa | 200 | Piano | Beta 1, report riletto e validato. Le simulazioni escludono aree ambigue ed entità ancora attive dalle correzioni improprie. In 14D e 14F–14H una creazione per piano. |
| 38 | `apply_repair_plan` | `expected_source_hash`, `plan_path`, `report_path`, `sections`, `max_actions`, `allow_delete`, `execute`, `confirm`, `output_dir` | Piano 37, sezioni esplicite e impronta | 200 | Scrittura HA e Alexa | Area HA e gruppi di prova nelle fasi precedenti. In 14L verifiche simulate delle direzioni opposte, delle identità cambiate e della destinazione prima della rimozione. |
| 39 | `build_autofix_plan` | `plan_path`, `report_path`, `include_delete_groups`, `output_dir` | Piano 37 e proposte manuali | 200 | Piano | In 14F cinque piani per sei azioni di coda. Nella beta verificato il report e in simulazione il blocco delle correzioni opposte anche con revisione manuale. |
| 40 | `apply_autofix_plan` | `plan_path`, `report_path`, `include_manual_review`, `allow_delete_groups`, `max_actions`, `execute`, `confirm`, `output_dir` | Due piani 39, limite di un'azione | 200 | Anteprima | Zero azioni sul piano bloccato, una rinomina simulata sul sintetico. Zero applicazioni. |
| 41 | `rollback_apply_report` | `plan_path`, `report_path`, `sections`, `max_actions`, `execute`, `output_dir` | Anteprima di rinomina e report di esecuzione dell’assegnazione 50 | 200 | Ripristino HA | Ripristinata l’area precedente tramite il report di 50. Tentativo ripetuto e fonte di sola anteprima ignorati. |

## Modifiche

| N. | Servizio | Campi del modulo HA | Prerequisito o prova | HTTP | Esito | Riscontro |
|---|---|---|---|---|---|---|
| 42 | `rename_endpoint` | `entity_id`, `name`, `endpoint_id`, `manufacturer`, `new_name`, `expected_current_name`, `execute`, `allow_multiple`, `output_dir` | Dispositivo virtuale con nome attuale verificato | 200 | Rinomina Alexa | 14F–14H, nome modificato e ripristinato. In 14H annullamento e conferme verificati. La rinomina di un omonimo è stata provata sul catalogo sintetico. |
| 43 | `rename_group` | `group_name`, `group_id`, `new_name`, `expected_current_name`, `execute`, `output_dir` | Gruppo temporaneo in 14D e proposta dal pannello in 14E | 200 | Rinomina Alexa | In 14D rinomina reale con lo stesso identificativo dopo la rilettura. In 14E anteprima autenticata dai pulsanti ed esecuzione completa con Alexa simulata. |
| 44 | `delete_group` | `group_name`, `group_id`, `expected_current_name`, `execute`, `confirm`, `output_dir` | Gruppo con membri in 14C e gruppi vuoti in 14D e 14F–14H | 200 | Eliminazione Alexa | `SKIPPED` con `group_not_empty` sul primo. In 14H eliminati due gruppi vuoti con anteprime separate e verifica della loro assenza. |
| 45 | `add_endpoint_to_group` | `group_name`, `group_id`, `entity_id`, `name`, `endpoint_id`, `manufacturer`, `execute`, `allow_multiple`, `output_dir` | Dispositivo virtuale e due gruppi temporanei | 200 | Aggiunta Alexa | 14F–14H, aggiunta ad A e poi a B. In 14H il filtro trova la destinazione e ASM conferma entrambe le stanze prima della rimozione. |
| 46 | `remove_endpoint_from_group` | `group_name`, `group_id`, `entity_id`, `name`, `endpoint_id`, `manufacturer`, `execute`, `allow_multiple`, `output_dir` | Appartenenza verificata in ciascuna stanza | 200 | Rimozione Alexa | 14F–14H, rimozione da A durante lo spostamento e poi da B. Verificati prima solo B e infine nessuna assegnazione. |
| 47 | `delete_endpoint` | `entity_id`, `name`, `endpoint_id`, `manufacturer`, `expected_current_name`, `execute`, `confirm`, `allow_multiple`, `output_dir` | Dispositivo virtuale isolato, nome originale ripristinato | 200 | Eliminazione Alexa | Nome atteso facoltativo in anteprima e obbligatorio per eseguire (ASM-020). In 14F e 14H un solo bersaglio confermato, HTTP 200 e assenza verificata. |
| 48 | `sync_rooms_from_ha_areas` | `domains`, `manufacturer`, `remove_wrong_groups`, `execute`, `confirm`, `max_actions`, `output_dir` | Registri locali senza corrispondenze, rimozioni disabilitate | 200 | Nessun candidato | Righe con `entity_not_found`, zero operazioni. Con `ignore_path` non vuoto restituisce 400. |
| 49 | `suggest_ha_areas_from_alexa` | `domains`, `manufacturer`, `output_dir` | Inventario e registri locali | 200 | Nessun candidato | Valutazione eseguita, righe saltate. Nessuna assegnazione utilizzabile in questa installazione. |
| 50 | `apply_ha_area_suggestions` | `report_path`, `actions`, `max_actions`, `execute`, `confirm`, `output_dir` | Report 49 e proposta controllata su una diagnostica ASM e area temporanea | 200 | Scrittura HA | Una sola assegnazione su una diagnostica. Proposta obsoleta respinta, ripristino verificato in 41. |

## Voce e regole

| N. | Servizio | Campi del modulo HA | Prerequisito o prova | HTTP | Esito | Riscontro |
|---|---|---|---|---|---|---|
| 51 | `build_voice_surface_report` | `domains`, `include_external`, `output_dir` | Catalogo Alexa e stanze | 200 | Analisi | Report per stanza e sezione separata per i dispositivi senza stanza. In 14L verifiche sintetiche su identità esterne e gruppi omonimi. |
| 52 | `build_voice_command_report` | `commands`, `rooms`, `include_external`, `output_dir` | Comandi predefiniti e stanze | 200 | Simulazione | Beta 1, verificato il report. Compatibilità indicativa dei controller e segnalazione dei membri non identificati. Nessun comando vocale o fisico. |
| 53 | `build_homeless_triage` | `include_external`, `ignore_path`, `output_dir` | Dispositivi senza stanza, inclusi quelli esterni | 200 | Analisi | Propone regole di esclusione distinte dalle modifiche ai gruppi. |
| 54 | `validate_policy` | `ignore_path`, `output_dir` | File di esclusioni sintetico con lista vuota | 200 | Validazione | Nessun errore, valore sconosciuto o obsoleto. |
| 55 | `build_policy_editor` | `ignore_path`, `triage_report_path`, `include_suggestions`, `output_dir` | Report 53 e regole 54 | 200 | Analisi | Separa le proposte dalle regole già presenti. Nessun errore di lettura. |
| 56 | `render_policy` | `ignore_path`, `triage_report_path`, `include_suggestions`, `output_dir` | Report 53 e file di regole | 200 | Anteprima file | Genera il contenuto proposto senza duplicati o errori. File invariato. |
| 57 | `build_approved_policy_plan` | `ignore_path`, `report_path`, `entries`, `approval_note`, `output_dir` | Editor 55, poi due proposte sintetiche | 200 | Piano | Una scelta esplicita produce una voce. `entries` obbligatorio. Lista vuota, assente, duplicata o con voci estranee respinta con 400. ASM-016. |
| 58 | `apply_policy` | `report_path`, `expected_source_hash`, `ignore_path`, `execute`, `confirm`, `output_dir` | Piano 57 con una voce, impronta e file isolato | 200 | Scrittura e recupero | Una regola approvata, scritta e rimossa ripristinando il backup. Impronta errata respinta con 400. |

## Controller e nomi

| N. | Servizio | Campi del modulo HA | Prerequisito o prova | HTTP | Esito | Riscontro |
|---|---|---|---|---|---|---|
| 59 | `control_master_light` | `master_entity`, `power_entity`, `feature_entity`, `operation`, `brightness`, `color_temp_kelvin`, `hs_color`, `rgb_color`, `execute`, `confirm` | Tre stati virtuali, prima senza policy e poi con abbinamento valido | 400 | Blocco previsto | Evento `failed` con istruzioni per `semantic_policy_missing` e `feature_must_be_registered_matter_light`. Nessun nodo Matter nel laboratorio. ASM-019. Vedi [18B](#fase-18b) per le prove fisiche. |
| 60 | `build_rename_advisor` | `manufacturer`, `include_external`, `output_dir` | Letture generali e scelta di un gruppo o dispositivo dal pannello | 200 | Proposta | 14E, anteprima con 43. In 14G e 14H una sola rinomina per 42. Nome occupato respinto con 409. |

## Rilievi

Le sei correzioni sono state provate sulla seconda istanza. Per i casi di
approvazione, una singola voce non valida blocca l'intero insieme. I test
hanno controllato anche che i rifiuti lasciassero invariati i file.

| Caso | In 14A | Dopo l'aggiornamento alla 14B |
|---|---|---|
| **ASM-016 · Regole** (57–58) | Con due suggerimenti, la lista vuota o omessa li includeva entrambi. | Una voce esplicita produce una sola voce e una differenza in anteprima. Con lista vuota, assente, duplicata, estranea o mista il servizio restituisce 400. |
| **ASM-017 · Esposizione YAML** (13 e 20) | Una richiesta estranea alla fonte veniva approvata. Il successivo controllo dell'impronta consentiva di simularla. | Il servizio e tutti i parametri devono corrispondere a una sola proposta. Il servizio rifiuta con 400 azioni estranee, modificate, duplicate o miste. Anche 20 rifiuta la selezione estranea. Un'azione valida genera una sola modifica prevista e zero applicate. |
| **ASM-018 · Confronto** (04–05) | Un cambio di alimentazione poteva generare un avviso dopo la ricerca. | Le due letture del catalogo hanno mostrato solo variazioni di stato. Con dati sintetici, il solo stato e il riordino dei figli danno `drift_total=0`. La sostituzione di un figlio a numero invariato dà `warning` e `drift_total=1`. |
| **ASM-019 · Luce composta** (59) | HTTP 500 con `FileNotFoundError` se mancava la policy. | HTTP 400 con indicazione del file mancante. Dopo aver fornito la policy, 400 con istruzioni sulla luce Matter necessaria. Messaggi verificati sia nella risposta sia nell'evento. |
| **ASM-020 · Moduli** (13, 47, 57) | `actions` appariva facoltativo e il nome atteso era obbligatorio anche in anteprima. | I moduli richiedono `actions` e `entries` per le due approvazioni. Le due anteprime di cancellazione con e senza nome atteso sono riuscite. L'esecuzione richiede ancora nome attuale e conferma. |
| **ASM-021 · Pulizia** (11) | Passando l'audit 08 si otteneva 200 con zero proposte. | L'audit produce 400. Il piano 09 produce due proposte, anche nell'API del pannello. Un test locale conferma che un piano valido senza azioni continua a essere accettato. |

### Pannello e servizi diretti

Nell'API del pannello, tre richieste valide (11, 13 e 57) hanno restituito
200 con il nome del report e la sua revisione. Per ogni risposta sono stati
verificati file, impronta e numero di voci. Con una fonte errata o una
selezione estranea, le stesse operazioni hanno restituito 400. I due tentativi
di approvare selezioni vuote sono stati respinti dal pannello con 409 prima
di chiamare il servizio. I test sui pulsanti restano separati.

Per i report precedenti, 05 esclude un cambio di solo stato quando i dettagli
del vecchio confronto consentono di riconoscerlo. Lo stesso esempio che in
14A generava un avviso ora restituisce `ok`. Se mancano i dettagli, ripetere
04 e 05. Gli storici esistenti non vengono riscritti.

## Ripetizione e limiti

1. Su una seconda istanza confrontare i servizi e i campi registrati con il
   catalogo. Usare un amministratore e un utente standard di prova. Separare
   i report esistenti, le prove dirette e il flusso 19.
2. Leggere la sessione e l'inventario. Per le prove YAML creare uno stato
   virtuale per ciascun ruolo (master, relè, luce), un riferimento obsoleto
   e una policy di esempio. Per 28–33 usare solo il master on/off esistente.
   Controllare che le direttive elaborate siano due.
3. Per 19 partire da una cartella vuota e ripetere sullo stesso percorso.
   Il secondo inventario rende possibile il confronto. Le 13 verifiche
   opzionali dipendono da YAML, modello e compatibilità. Gli input di prova
   delle chiamate singole non sostituiscono i file predefiniti del flusso.
4. Confrontare i due inventari, le impronte delle sorgenti e la cartella
   originale. Rimuovere i dati temporanei e verificare pannello, sessione,
   60 servizi e 19 entità diagnostiche. Tutti questi riscontri sono riusciti.

Restano da provare la ricerca tramite 03, l'adozione tramite 38,
le funzioni che richiedono hardware e i casi senza candidati.
Il [riferimento dei servizi](RIFERIMENTO_SERVIZI_IT.md)
descrive gli input. Il [registro del pannello](VERIFICA_PANNELLO_IT.md)
riporta le prove precedenti.
