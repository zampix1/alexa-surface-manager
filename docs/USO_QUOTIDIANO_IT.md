# Usare Alexa Surface Manager

Prima installazione? Segui il [manuale](MANUALE_UTENTE_IT.md#installazione-con-marketplace)
per scegliere tra Marketplace e ZIP e verificare la versione installata.
La [0.1.0](https://github.com/zampix1/alexa-surface-manager/releases/tag/0.1.0)
è la prima versione ordinaria. Per l'installazione manuale scarica
[lo ZIP dell'integrazione](https://github.com/zampix1/alexa-surface-manager/releases/download/0.1.0/alexa_surface_manager-0.1.0.zip)
e controlla la sua impronta in [SHA256SUMS.txt](https://github.com/zampix1/alexa-surface-manager/releases/download/0.1.0/SHA256SUMS.txt).

ASM aiuta a confrontare ciò che esiste in Home Assistant con ciò che Alexa
conosce, individuare una differenza e preparare una correzione. Parti
da **Casa** nella versione `0.1.0` o nella beta.3. Se usi ancora la beta.2,
parti da **Panoramica**.
Per controllare una luce bastano i primi tre passi qui sotto.

## Vista guidata

Al primo accesso si parte da **Casa**. Puoi passare
alle tre modalità con **Vista classica** e tornare con **Vista guidata**.
Il browser ricorda la tua scelta se consente il salvataggio locale.
Se hai ancora la beta.2, aggiorna ASM per usare la vista guidata.
Per passare dalla beta.3 alla `0.1.0` conserva la configurazione e gli
abbinamenti. Disattiva le versioni preliminari nella scheda di ASM
del Marketplace e apri **Impostazioni → Aggiornamenti**. Se l'offerta
manca, aggiorna le informazioni del repository.

**Come capisco se l'aggiornamento è terminato?** La beta.3 e la 0.1.0
mostrano lo stesso pannello. Dopo il download riavvia Home Assistant
anche se la notifica è già sparita. Controlla che il Marketplace mostri
la 0.1.0 installata e che non richieda più il riavvio. Riapri ASM.
Se compare **Vista guidata**, selezionala per tornare a **Casa**.
Aggiorna l'inventario prima di preparare modifiche. I report salvati
prima del riavvio restano consultabili come storico.
Vedi la [prova di aggiornamento dalla beta.3](MATRICE_SERVIZI_14A_IT.md#fase-25d).

[Primo accesso](screenshots/first-use.png) · [Scheda dispositivo](screenshots/device-card.png) · [Ultime attività](screenshots/activity.png)

### Perché Alexa accende anche un’altra luce?

1. In **Casa** premi **Leggi dispositivi e stanze**. Se manca il collegamento
   ad Alexa, segui il collegamento alle integrazioni indicato nel pannello.
2. Scegli **Confronta con Home Assistant**. Cerca il nome della luce e
   controlla la stanza Alexa accanto all'area di Home Assistant. Due nomi
   diversi possono indicare lo stesso ambiente. **Solo da esaminare** mostra
   anche altri avvisi, per esempio due lampade con lo stesso nome.
3. Apri **Stanze**, scegli l'ambiente in cui parli all'Echo, controlla
   che l'Echo compaia lì e simula il comando sulle luci. Guarda quali
   dispositivi potrebbero rispondere insieme. La simulazione usa i dati
   salvati e lascia le luci come sono. Solo una prova con l'Echo permette
   di sapere come Alexa interpreterà la frase.

Per questi controlli puoi fermarti qui. L'analisi completa è facoltativa.
Se decidi di intervenire, prima della conferma puoi scartare la bozza.
Dopo l'invio apri **Attività** e controlla l'esito. Se lo spostamento è
incerto usa **Rileggi le stanze**. Se il dispositivo si trova già nella
destinazione ed è uscito dalla stanza di partenza, evita di spostarlo di
nuovo. Per ripristinare la situazione iniziale prepara una nuova proposta
con le stanze invertite e confermala dopo l'anteprima.

### Trovare un dispositivo e controllare la stanza

1. Dopo **Leggi dispositivi e stanze**, scrivi un nome o un ID in **Casa**
   e apri il risultato. **Azzera filtri** cancella la ricerca. Per
   sfogliare tutti i dispositivi apri **Dispositivi**.
2. Verifica la stanza e il riferimento HA. **Modifica nome o stanza su
   Alexa** apre l'editor sul dispositivo scelto. **Torna alla scheda**
   consente di ricontrollarlo prima di preparare la proposta.
3. La coda mostra l'anteprima e richiede una conferma separata. Se la
   annulli, la bozza resta in coda e il campo di conferma si svuota.
   **Rivedi la coda** riapre la proposta. Dopo uno spostamento controlla
   il riscontro sulla destinazione prima di riprovare.
4. **Torna ai dispositivi** riapre la ricerca guidata. Nella vista classica
   **Torna all’editor** riprende la gestione del dispositivo.

### Capire cosa potrebbe accendersi

1. In **Casa** scegli **Leggi dispositivi e stanze**, poi **Confronta con
   Home Assistant**. Dopo un riavvio o un cambio di account aggiorna
   l'elenco prima di simulare.
2. In **Stanze** scegli la stanza dell'Echo. Controlla gli assistenti
   associati, i gruppi inclusi e gli eventuali piani indicati da HA.
3. Seleziona **Alexa, spegni le luci** e premi **Simula**. Se una tapparella
   compare tra i possibili destinatari, apri **Scheda** e controlla la
   categoria e le capacità che dichiara ad Alexa. Poi usa **Torna alla
   stanza** e confronta il risultato con **Alexa, alza le tapparelle**.
4. Verifica gli avvisi sui percorsi multipli. Un gruppo HA e una stanza
   possono raggiungere la stessa luce. Da questo dato non si può dedurre
   che il dispositivo riceverà due comandi. La sezione **Dati insufficienti**
   segnala i membri per cui manca una classificazione.

La simulazione è locale. Stima i destinatari in base al catalogo salvato.
Solo una prova con l'Echo verifica la frase pronunciata e la risposta
fisica. [Vedi la simulazione sul telefono](screenshots/room-simulation.png).

### Distinguere due luci con lo stesso nome

In **Dispositivi** seleziona **Nomi o alias in comune**. Restringi la lista
per tipo Alexa e presenza di un riferimento HA. La scheda affianca le voci
con nome o alias condiviso, stanza, produttore e ID mascherato. Un nome
uguale può indicare due apparecchi distinti. Se la selezione è ambigua,
verifica l'origine prima di preparare una modifica. **Azzera filtri**
ripristina l'elenco anche quando la casella di ricerca è vuota.

### Abbinare un relè e una lampadina smart

Apri **Dispositivi → Abbina relè e lampadina**, disponibile anche prima di
leggere il catalogo Alexa. Dalla scheda di una luce puoi anche scegliere
**Prepara una luce composta**. Se ASM trova la relativa entità locale, la
propone nel modulo.

1. Scegli il relè che alimenta la lampadina e la lampadina che gestisce le
   funzioni. Puoi digitare gli ID se mancano nell'elenco. Controlla sempre
   l'abbinamento fisico.
2. Controlla luminosità, temperatura del bianco e colore. **Da verificare**
   indica dati mancanti o una luce indisponibile. Usa il template Matter
   con una lampadina registrata da Matter. Per il template standard verifica
   gli script elencati nel modulo. Per una lampadina singola di un’altra
   integrazione puoi usare [la verifica tramite HA](#verifica-tramite-home-assistant).
   Se cambi lampadina e poi torni alla precedente, ritrovi le scelte
   fatte per ciascuna finché il modulo resta aperto.
3. Assegna alla luce composta un nuovo ID che inizi con `light.` e sia
   diverso dai due precedenti. Se uno dei componenti è già in Alexa, verifica
   come viene esposto per evitare due voci per la stessa lampada. Se
   l'elenco è incompleto, aggiorna i dispositivi prima di decidere.
4. Scegli **Genera anteprima
   YAML** e leggi gli avvisi. Quando il piano è pronto trovi i tre frammenti
   per la luce, la relazione tra componenti e l'esposizione ad Alexa.
   L'installazione dei frammenti e la verifica della configurazione restano
   manuali. Esponi ad Alexa soltanto la luce composta.

[Vedi il modulo di abbinamento](screenshots/composite-wizard.png).

### Ritrovare un esito o un vecchio comando

In **Attività** filtra per **Da verificare**, **Modifiche**, **Simulazioni**
o **Report**. Vedi l'ultimo esito per funzione e la coda della sessione.
**Vedi ultimo esito** riapre il risultato della coda. Se compare **Stanze
ricontrollate**, una lettura successiva ha confermato la destinazione.
Evita di ripetere lo spostamento. L'esito iniziale rimane visibile.

**Vai allo storico** porta alle versioni precedenti. Scegli un report di
correzione o assegnazione aree con operazioni recuperabili e premi
**Simula il ripristino**. Leggi il nome del file accanto al risultato.
Se cambi report, ripeti la simulazione. Questa prova lascia tutto invariato.
Per una modifica diretta prepara [l'operazione inversa](#riportare-la-lampada-nello-studio).

Per verificare le differenze servono due letture distinte. Se ne hai
soltanto una, aggiorna il catalogo da **Casa** o **Panoramica**, poi
usa **Scegli le versioni**. Un confronto saltato non dimostra che i
dispositivi siano rimasti uguali. Se ASM trova cambiamenti, apri
**Vedi le differenze** per esaminarli.

In **Strumenti** cerca il nome precedente, la nuova dicitura o il codice
del servizio. **Indice completo** rispetta i filtri. Se mancano voci premi
**Azzera filtri**. Aprire una voce porta alla scheda del comando. Leggi
l'effetto e i requisiti prima di procedere. Le voci informative indicano
dove preparare l'azione o quando occorre il servizio HA.

Per capire cosa Home Assistant propone ad Alexa apri **Strumenti →
Esposizione e YAML**. Per controllare come verrebbero presentati i
dispositivi apri **Compatibilità Alexa**. Se manca il risultato, il
pulsante apre lo strumento adatto. Lo zero negli avvisi del file indica
che il controllo ha restituito zero avvisi. Per sapere cosa Alexa ha
effettivamente aggiunto, torna in **Casa** e rileggi i dispositivi.

[Vedi l'indice degli strumenti](screenshots/tool-index.png).

## Al primo avvio

Usa un account amministratore di Home Assistant. Anche un'installazione di
prova può modificare i gruppi di casa se usa lo stesso account Amazon.

1. **Scegli l'account.** Installa Alexa Media Player (AMP) e accedi ad Amazon.
   Quando aggiungi ASM, il modulo propone l'unico account idoneo. Se AMP è
   installato senza account, puoi completare la configurazione locale di ASM.
   Puoi lasciare **Avanzate** chiuso.
2. **Leggi dispositivi e stanze** in **Casa** o nella **Panoramica** classica. ASM verifica l'accesso se
   necessario e salva in locale i nomi e le assegnazioni. Una sessione scaduta
   richiede un nuovo accesso in AMP. Se Amazon limita le richieste, attendi
   prima di riprovare. Dopo un riavvio ripeti la lettura per avere dati attuali.
3. **Confronta con Home Assistant** rilegge Alexa e controlla le assegnazioni.
   Puoi già esplorare il catalogo prima di eseguire il confronto. Per pubblicare
   nuove entità su Alexa serve un collegamento Smart Home separato.
4. **Cerca il dispositivo.** L'elenco iniziale include anche i dispositivi
   senza segnalazioni. Cerca per nome HA o Alexa, alias, produttore, tipo,
   area, stanza o ID entità. Con **Solo da esaminare** restringi i risultati.
   **Azzera filtri** torna all'elenco completo.
5. **Apri dispositivo** per confrontare i due nomi, la tipologia, le stanze
   Alexa e l'area HA. Le funzioni elencate sono quelle dichiarate da Alexa.
   I dispositivi vocali nello stesso gruppo indicano un'appartenenza.
   Per identificare chi ha ricevuto una frase serve una verifica del comando.
   **Torna ai risultati** mantiene ricerca, filtro, pagina e posizione.

Se una luce è in Studio su Alexa e in Biblioteca su HA, verifica prima se
i nomi identificano la stessa stanza. In tal caso abbina l'area Biblioteca
alla stanza Studio in **Configura → Avanzate**. Se invece è proprio la stanza
Alexa da correggere, apri **Modifica nome o stanza su Alexa** e prepara lo
spostamento. L'editor conserva il passaggio dalla coda e dalla conferma.

Il sensore della sessione può già mostrare
`ok` oppure `error` prima del primo piano di riparazione. Se manca un dato,
il relativo sensore resta indisponibile. Un conteggio pari a zero è valido.
Gli utenti che possono leggere le entità vedono stati e conteggi. Percorsi
e dettagli dei report restano consultabili nel pannello amministrativo.

Salvando le opzioni, ASM si ricarica. Dopo un cambio di cartella o di mappa
delle stanze ricontrolla le proposte e genera una nuova anteprima. I report
esistenti restano nella cartella originale.

Se disabiliti o rimuovi l'ultima configurazione, i servizi e il pannello
scompaiono subito. Se restano attivi, verifica se hai dichiarato ASM anche in
`configuration.yaml`. Puoi aggiungere di nuovo l'integrazione senza riavviare HA.

## Rinominare o spostare un dispositivo

Apri **Dispositivi**, scegli la scheda e premi **Modifica nome o stanza su Alexa**.
Nella vista classica puoi usare **Risolvi → Gestisci un dispositivo Alexa**.
Dopo un riavvio o un cambio di account premi **Aggiorna elenco**.
Se cambi dispositivo nell'editor, **Torna alla scheda iniziale** riapre quello
da cui eri partito.

La ricerca copre tutte le pagine. Puoi incollare l’ID completo dell’entità
HA o cercare per alias e produttore. Se vedi due nomi uguali, seleziona
**Solo nomi duplicati** e confronta le entità e le stanze. Rinomina solo
la voce che riconosci. Se è disabilitata, distingui i nomi nell’app Alexa
e aggiorna l’elenco. Vedi la [guida ai duplicati](VERIFICA_PANNELLO_IT.md#fase-14h).

| Obiettivo | Operazione |
|---|---|
| Cambiare il nome che usa Alexa | **Rinomina su Alexa**. Scrivi un nome libero. |
| Aggiungere una stanza mantenendo le altre | **Aggiungi a una stanza**. Scegli la destinazione. |
| Trasferire il dispositivo | **Sposta in un’altra stanza**. Scegli la partenza e la destinazione. |
| Togliere una sola assegnazione | **Rimuovi da una stanza**. Il dispositivo resta nel catalogo Alexa. |

Per esempio, per spostare una lampada dallo Studio alla Biblioteca segui
questi passaggi in entrambe le viste. Puoi confrontare il
[modulo di spostamento](screenshots/room-move.png) e
[l'anteprima verificata](screenshots/room-review.png).

1. Premi **Prepara spostamento**. Controlla la lampada, lo Studio come
   partenza e la Biblioteca come destinazione. Per cambiare dispositivo
   nell'editor usa **Cerca un altro dispositivo**.
2. Premi **Verifica anteprima**. Alexa resta invariata. Quando l'anteprima
   è valida, il campo si apre e mostra l'orario di scadenza.
3. Digita `EXECUTE` in maiuscolo e senza spazi. **Apri riepilogo finale**
   mostra l'ordine dei due passaggi. Puoi ancora premere **Annulla**.
4. Premi **Conferma spostamento** per procedere. ASM controlla che la
   lampada risulti in Biblioteca prima di toglierla dallo Studio.

**Rivedi la coda** riapre la proposta se hai cambiato sezione.
**Scarta proposta** la elimina. Per una rinomina, un'aggiunta o una
rimozione, i pulsanti indicano l'operazione scelta.

Attendi **Verificato su Alexa**. In caso di dubbio premi **Torna ai dispositivi**
e **Aggiorna elenco**. Se il dispositivo compare in entrambe le stanze,
verifica la destinazione prima di togliere la vecchia assegnazione.
Le aree HA e gli ID delle entità restano invariati.

### Riportare la lampada nello Studio

Dopo uno spostamento riuscito, riapri la scheda della lampada. Se risulta
in Biblioteca e non più nello Studio, prepara lo spostamento **Biblioteca
→ Studio**. Rivedi l'anteprima e conferma. Controlla che la scheda riporti
di nuovo lo Studio e che la Biblioteca non compaia più tra le stanze.

Se la lampada risulta già in entrambe le stanze, verifica che sia proprio
lei nello Studio. Per ripristinare l'assegnazione originale rimuovila
soltanto dalla Biblioteca. **Annulla** chiude una conferma ancora aperta.
Le modifiche dirette già inviate richiedono una [nuova operazione](MANUALE_UTENTE_IT.md#tornare-alla-situazione-precedente).

## Un percorso per un problema

Se manca `alexa.yaml` puoi comunque controllare inventario e stanze.
L'analisi segnala le fonti facoltative assenti. Per vedere cosa è cambiato
nel tempo servono due inventari. Per confrontare Alexa con HA basta una
prima lettura. Un file presente e illeggibile richiede invece una correzione.

1. **Aggiorna analisi · 35 passaggi** legge lo stato e scrive report locali.
   Lascia invariati i dispositivi, le stanze, le regole e l'esposizione.
2. **Cerca un dispositivo o scegli un problema.** In Casa o Panoramica cerca per nome,
   alias, ID entità HA, produttore o stanza. Anche una luce senza segnalazioni
   compare fra i dispositivi. Scegli **Apri dispositivo** per leggerne le
   assegnazioni. Se l'inventario è incompleto, ripeti la lettura prima di
   intervenire. Per i gruppi usa **Aggiorna stanze e gruppi** e confronta i
   conteggi di membri e sottogruppi.
3. **Leggi causa, effetto e fonte.** Controlla il dispositivo interessato,
   la data del report, la stanza o il file che verrebbero modificati e i
   prerequisiti. Una proposta vecchia richiede una nuova analisi.
4. **Genera un'anteprima e rivedila.** Solo in seguito passa al percorso di
   conferma. Aprire una proposta o generare un'anteprima non applica la
   modifica. Dopo un'applicazione aggiorna l'inventario e controlla il risultato.

Se non c'è un'azione disponibile, leggi il motivo: il report potrebbe essere
vecchio, mancare un dato necessario, contenere un errore o descrivere un
intervento che il pannello non sa applicare. Non basta ripetere la discovery.

## Capire quale problema si sta guardando

| Osservazione | Significato e verifica utile |
|---|---|
| Entità non trovata in Home Assistant | Il riferimento non esiste nell'analisi HA corrente. Verifica eventuale rinomina o rimozione prima di eliminare una voce di configurazione. |
| Dispositivo assente dall'inventario Alexa | HA può conoscere l'entità, ma il relativo endpoint non è stato osservato in Alexa. Esposizione, supporto della skill e adozione sono verifiche distinte. |
| Dispositivo senza stanza Alexa | Puoi scegliere la stanza direttamente. Per un suggerimento automatico servono un'area HA e una corrispondenza non ambigua. |
| Stanza diversa dall'area HA | I due sistemi hanno assegnazioni differenti. Decidi quale sia quella desiderata; la differenza può essere intenzionale. |
| Ultimo tentativo fallito | Quell'operazione è fallita. Il dispositivo può essere stato sistemato successivamente con un altro percorso: controlla l'inventario corrente. |

Un nome simile non prova che due endpoint rappresentino lo stesso oggetto.
Prima di rinominare o rimuovere, considera gruppi, routine e vecchi riferimenti.

Con l'aggiornamento ASM-011, i conteggi descrivono problemi attuali distinti
per oggetto e causa. Le fonti ripetute restano nei dettagli della stessa
segnalazione. **Informazioni** raccoglie, per esempio, dispositivi esterni
senza stanza e percorsi sovrapposti di gruppi che contengono altre stanze;
**Storico** conserva gli esiti delle operazioni precedenti con la loro data.
Una sovrapposizione strutturale, da sola, non dimostra un comando fallito.
Fonti mancanti, vecchie o incomplete rimangono visibili: un totale pari a zero
con analisi incompleta non certifica l'assenza di problemi. Una lista tagliata
nel pannello conserva il totale e segnala che sono visibili soltanto parte
delle evidenze.

## Scegliere che cosa esporre

Quando Home Assistant gestisce automazioni e logica, Alexa può limitarsi ai
comandi vocali utili e alle risposte o agli annunci richiesti da HA. Non serve
esporre ogni entità. Contatti, presenza e fumo possono restare in HA; un annuncio
su Echo non richiede che il sensore sia adottato nel catalogo Alexa.

Le entità del dominio `person` non hanno un adattatore nell'integrazione
Alexa Smart Home di HA verificata in questo progetto. Assegnare loro una
categoria di visualizzazione non aggiunge quel supporto. Se vengono escluse
dall'esposizione, devono continuare a esistere e funzionare in HA. Una rimozione
da YAML, il caricamento del filtro nel runtime e l'eventuale eliminazione dal
catalogo Amazon sono tre verifiche separate.

## Risolvi nella vista classica

Per una singola frase nella vista guidata scegli **Stanze → Simula**.
Per più ambienti apri **Analisi vocale di tutte le stanze**.

In **Comandi vocali**, le frasi con avvisi sono analisi teoriche dei dispositivi
e delle appartenenze alle stanze. Il badge **SIMULAZIONE** significa che ASM
non ha pronunciato la frase né azionato i dispositivi. Una stessa assegnazione
mancante può interessare più frasi: controlla gli oggetti indicati prima di
modificare una stanza.

Un gruppo HA già presente nella stanza può rappresentare i suoi componenti:
non occorre aggiungerli automaticamente uno per uno. Il report verifica le
relazioni dichiarate in HA e distingue questa copertura dallo stato dei
destinatari. **Indisponibile** segnala lo stato `unavailable` osservato in HA;
**stato non noto** richiede una verifica ulteriore. Un gruppo correttamente
assegnato può comunque non funzionare se i dispositivi sottostanti sono offline.

L'**esito della ricerca dispositivi** descrive un'operazione separata. Il vecchio
termine tecnico “post-discovery drift” indicava il confronto dell'inventario
dopo una ricerca, non un dispositivo. Un tentativo fallito rimane tale anche
se l'inventario è stato corretto successivamente con un altro metodo.

**Apri esito della ricerca** mostra il report pertinente.
**Ricalcola esito dai report** rilegge i file già presenti: non avvia una nuova
ricerca Amazon, non aggiorna l'inventario e non applica correzioni. Un nuovo
report che conferma il vecchio fallimento è un ricalcolo riuscito, non una
ricerca riuscita.

Le simulazioni del bridge nativo, le attività di sviluppo e i riepiloghi già
rappresentati da altre schede restano consultabili negli strumenti avanzati;
non devono essere contati come guasti ai comandi vocali.

## Che cosa dimostra una verifica

La sezione sulle funzionalità mostra gli esiti disponibili con data e limite
della verifica. I report oltre 24 ore vengono indicati come da aggiornare;
anche un report recente resta una fotografia.

| Esito nel pannello | Che cosa puoi concludere |
|---|---|
| Sessione valida al controllo | Il controllo della sessione è riuscito in quel momento. Non prova il funzionamento di un comando vocale. |
| Fotografia o analisi disponibile | Sono stati acquisiti o analizzati dati. I risultati possono contenere problemi. |
| Anteprima disponibile | È stata prodotta una proposta senza applicarla. |
| Applicazione registrata | Esiste un report di esecuzione. Rileggi inventario e stato per verificare l'effetto attuale. |
| Solo simulazione | Il progetto ha elaborato un esempio di comando o compatibilità. Non è stato comandato un dispositivo reale. |
| Adozione non verificata | La richiesta di discovery, anche se accettata, non dimostra la comparsa dell'endpoint in Alexa. |
| Non verificata / da verificare di nuovo | Mancano evidenze sufficienti o abbastanza recenti. |

Le verifiche automatiche locali proteggono il codice da regressioni; i report
di un'installazione descrivono quello specifico ambiente. Nessuna delle due
fonti, da sola, certifica tutte le 60 funzioni o tutti i comandi vocali.

## Limiti ancora aperti

- La ricerca dei dispositivi usa un’interfaccia privata di Amazon. Verifica
  l’adozione con un nuovo inventario dopo ogni tentativo.
- Con una skill configurata è disponibile anche l’invio mirato di un evento
  `AddOrUpdateReport`. La ricezione dell’evento non dimostra l’adozione.
- Consulta la [revisione del pannello](VERIFICA_PANNELLO_IT.md#fase-22a).
  La coda conserva la selezione. Dopo un ricaricamento ripeti l'anteprima.
- Proposte di area diventate obsolete, nomi di area ambigui e alcuni passaggi
  della pianificazione dei dispositivi senza stanza richiedono ancora correzioni.
- Le funzioni del bridge nativo producono anteprime e simulazioni; non sono
  una prova di controllo vocale effettivo.

Lo stato preciso dei difetti e delle verifiche è in
[AI_HANDOFF.md](AI_HANDOFF.md). Per gli interventi avanzati consulta
[il manuale](MANUALE_UTENTE_IT.md) e
[il riferimento dei servizi](RIFERIMENTO_SERVIZI_IT.md), disponibili anche in
[PDF utente](pdf/Manuale_Utente_Alexa_Surface_Manager_IT.pdf) e
[PDF servizi](pdf/Riferimento_Servizi_Alexa_Surface_Manager_IT.pdf).

## Come confermare una proposta

1. Per una singola modifica segui il [percorso guidato](#rinominare-o-spostare-un-dispositivo).
   Per più proposte apri **Vista classica → Risolvi → Piani operativi**.
   La coda permette di rinominare dispositivi o gruppi e di aggiungere o
   rimuovere un dispositivo da un gruppo.
2. Se vedi cinque proposte su quindici, **Seleziona le 5 mostrate** prende
   solo quelle cinque. **Seleziona tutte le 15 filtrate** include le altre
   dieci. Se hai già una bozza, scegli se conservarla a parte o rivedere
   insieme le proposte compatibili. Con **Vai alla coda** controlla ogni
   destinatario e premi **Anteprima coda**.
3. Per applicare le azioni consentite digita `EXECUTE` e premi **Apri
   riepilogo finale**. Controlla a parte le proposte **Escluse dall’invio**.
   Conferma prima della scadenza. Hai al massimo cinque minuti. Se il piano raggiunge le
   24 ore prima del termine, aggiorna l'analisi.
   L'anteprima vale una volta sola. Dopo un ricaricamento o una modifica
   dell'account, del piano o del destinatario, ripeti l'anteprima.
4. Aggiorna l'inventario. Se l'esito è incerto verifica il destinatario prima
   di riprovare. Per un eventuale ripristino seleziona il report corretto e
   controlla quali azioni inverse sono disponibili.

Uno spostamento ha un solo esito. Se la destinazione non è confermata, ASM
mantiene la stanza di partenza. In caso di dubbio usa **Rileggi le stanze**
quando disponibile e controlla entrambe le assegnazioni prima di riprovare.

Per esposizione e regole, preparare il piano lascia invariati i file.
Per i file YAML usa il servizio HA dedicato. L'eventuale impronta del file
va nei dati del servizio. Il campo di conferma della coda accetta solo `EXECUTE`.

## Come preparare una luce composta

1. In **Dispositivi** premi **Abbina relè e lampadina**. Nella vista classica
   cerca **Prepara il codice per una luce composta** e premi
   **Scegli le entità**. Indica il relè, la lampadina e un nuovo identificativo
   per la luce unica. Se parti da una luce composta esistente, seleziona
   la lampadina fisica che riceve corrente dal relè.
2. Scegli **Con gli script di Home Assistant** se li hai predisposti. Per una
   lampadina Matter registrata puoi usare **Matter con verifica dei comandi**
   (`verified_matter`). Per una lampadina registrata da un'altra integrazione
   scegli **ASM con verifica tramite Home Assistant** (`ha_state`).
3. Lascia vuote le funzioni per il rilevamento automatico. Per il bianco
   regolabile seleziona luminosità e temperatura. Aggiungi il colore solo
   se la lampadina lo supporta.
4. Premi **Genera anteprima YAML** e controlla i tre frammenti per la luce,
   la relazione fra le entità e l'esposizione ad Alexa. Il wizard genera un
   piano locale. L'installazione richiede un intervento manuale.

### Come leggere lo stato di una luce composta

Apri **Dispositivi → Stato delle luci composte**. Premi **Aggiorna stato**
per rileggere i dati di Home Assistant senza accendere la luce. La stessa
lettura compare nella scheda della luce principale collegata al catalogo.
Il pannello mostra l'ora della lettura e quella dell'ultimo riscontro.

| Cosa vedi | Come interpretarlo |
|---|---|
| Spenta, con alimentazione interrotta | Il relè è spento. Se sotto leggi «ultimo stato noto della lampadina · accesa», si tratta del dato precedente. |
| In attesa di conferma | Il relè è acceso. Attendi che la lampadina si ricolleghi e premi di nuovo **Aggiorna stato**. |
| Accesa o spenta, con ultimo riscontro HA | Home Assistant ha ricevuto un aggiornamento della lampadina dopo l'accensione del relè. Anche a relè acceso la lampadina può essere spenta. |
| Stato stimato | L'integrazione stima lo stato. L'eventuale ultimo riscontro resta separato. |
| Stato da verificare | Il relè è acceso ma manca lo stato della lampadina. Verifica la connessione. |
| Alimentazione incerta | Manca una lettura affidabile del relè. Controlla prima il relè in Home Assistant. |

La lettura usa gli abbinamenti espliciti in `semantic_devices.yaml` con
una luce principale, un relè e una lampadina. ASM conserva in memoria
solo l'ultimo riscontro osservato a ogni lettura per quell'abbinamento.
Al riavvio o alla riconfigurazione la memoria si azzera. Se la lampadina
è già irraggiungibile alla prima lettura, lo storico può essere vuoto.
Se la lettura segnala un errore nelle regole, controlla il file nella
cartella dei report e premi di nuovo **Aggiorna stato**. Se una luce
è scomparsa dopo la modifica del file, verifica che sia ancora abbinata.
Il pannello non interroga periodicamente i dispositivi. Una segnalazione
HA, anche recente, da sola non misura la luce emessa.

### Quando il bianco richiesto supera i limiti della lampadina

Se Alexa chiede 7000 K per il bianco freddo e la lampadina arriva a
6500 K, la luce composta usa 6500 K. Vale anche per il bianco caldo.
Una richiesta di 2200 K su una lampadina che parte da 2700 K diventa
2700 K. I valori già compresi nell'intervallo restano invariati.

I nuovi template con verifica tramite Home Assistant o Matter leggono
il minimo e il massimo dichiarati dalla lampadina a ogni comando.
Se manca un limite o la coppia è incoerente, il template passa il
valore originale al controller per i controlli previsti. Le chiamate
dirette al servizio e gli script esistenti conservano le proprie regole.

Per una luce già gestita dal controller ASM, salva il package, genera
un'anteprima con gli stessi componenti e la stessa modalità e confronta
il blocco `set_temperature`. Sostituisci solo l'espressione
`data.color_temp_kelvin` di quell'azione, conservando nome, ID e
`unique_id`. Convalida la configurazione e ricarica i template.
L'aggiornamento di ASM da solo lascia invariati i file già creati.

### Verifica tramite Home Assistant

Seleziona **ASM con verifica tramite Home Assistant** per una lampadina
registrata, per esempio da Tuya, ZHA o MQTT. Per il solo bianco regolabile
seleziona **Luminosità** e **Temperatura del bianco** e lascia **Colore**
deselezionato. Lasciare tutte le caselle vuote riattiva il rilevamento
automatico delle funzioni.

Il piano usa `ha_state: true` e inserisce `ha_state_platform` nella regola.
Non attivare contemporaneamente la verifica Matter. Per aggiornare una luce
esistente conserva il suo ID e il suo `unique_id`, sostituisci le azioni
nel template e aggiorna la regola senza aggiungerne una seconda. Salva
una copia, convalida i file prima del caricamento e conserva gli script
precedenti per il ripristino.

Se il cursore si ferma a 6493 K e la lampadina arriva a 6500 K, controlla
il template. Dalla fase 23E i nuovi modelli con verifica tramite HA usano
`temperature_kelvin`, `min_kelvin` e `max_kelvin`. Per aggiornare un modello
`ha_state` precedente, rigenera l'anteprima e sostituisci insieme le tre
voci `temperature`, `min_mireds` e `max_mireds` con quelle in Kelvin.
Conserva gli identificativi e convalida la configurazione prima di
ricaricarla. L'aggiornamento di ASM lascia intatti i file YAML esistenti.

ASM attende un aggiornamento della lampadina dopo il ritorno della corrente
e una conferma dopo la regolazione. Il controller HA scarta gli stati
ripristinati all'avvio e le stime del relè. Può accettare una stima della
lampadina come risposta di HA. Il pannello la indica come tale.
Se manca la conferma, il relè può restare acceso. Controlla prima di
ripetere. Se la lampadina non risponde allo spegnimento, ASM prova comunque
a togliere l’alimentazione e segnala se ha potuto verificare solo il relè.

### Migrare una luce già presente senza accenderla

1. **Controlla la versione installata.** In Strumenti per sviluppatori
   cerca l'azione `build_master_feature_create_plan` e verifica che abbia
   il campo `ha_state`. La beta.2 non lo include. Il solo
   servizio `control_master_light` può essere presente anche su versioni
   che gestiscono esclusivamente Matter.
2. **Annota le dipendenze.** Controlla l'ID e il `unique_id` della luce
   composta, il canale del relè, la piattaforma della lampadina e la
   cartella dei dati di ASM. Una lampadina senza corrente può risultare
   indisponibile. Leggi il registro e lo storico senza azionare la luce.
3. **Prepara due copie locali.** Salva il package e la regola originali.
   Adatta il template generato conservando gli identificativi esistenti.
   Nel file delle regole mantieni gli altri abbinamenti e una sola voce
   per questa luce. Se la lampadina offre solo bianco regolabile, escludi
   il colore anche se il driver lo dichiara.
4. **Rivedi le differenze.** Se Alexa vede già la luce composta e i due
   componenti sono esclusi, lascia invariato il filtro. Verifica anche le
   schede secondarie e i pulsanti di gruppo. Conserva gli script per il
   ripristino. Fermati qui per una preparazione a luce spenta.

Per il collaudo scegli un momento in cui sia possibile accendere la luce.
Il relè può dare corrente prima che la lampadina riceva la luminosità
richiesta. Confronta la luce effettiva con i riscontri di HA e verifica
lo spegnimento finale. Vedi la [matrice delle prove](MATRICE_SERVIZI_14A_IT.md#fase-23f).

### Cosa verifica la modalità Matter

Una sola entità gestisce accensione, luminosità, bianco e colore.
La relazione fra master, relè e lampadina deve essere registrata nella policy
semantica e il template generato deve essere applicato prima dell'uso.

Dopo aver ridato alimentazione, il sistema verifica che la lampadina risponda
realmente. Se il colore riportato resta vecchio, rilegge i valori interessati.
Per entrambi i controller, se il relè è irraggiungibile o il suo stato
è stimato o ripristinato, ASM interrompe la richiesta di accensione.
Controlla il relè in HA prima di riprovare. Con un abbinamento valido
puoi ancora chiedere lo spegnimento. Se ASM conferma soltanto il taglio
dell'alimentazione, segnala un avviso. Se manca anche la conferma del
relè, verifica la luce sul posto.
