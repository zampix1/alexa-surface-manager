# Matrice dei comandi del pannello

La prima sezione riguarda la [versione stabile 0.2.0](RELEASE_NOTES_0.2.0.md).
Per passare dalla **0.1.0** leggi prima la [guida alla migrazione](../MIGRATION.md#upgrading-from-010).
Per i parametri delle chiamate dirette consulta il [riferimento dei 60 servizi](RIFERIMENTO_SERVIZI_IT.md).
Per i collaudi precedenti vai alla [fase 24C](#fase-24c) e alle tabelle successive.

## Fase 26 · Versione 0.2.0

### Controlli del pannello nella fase 26S

| Comando | Comportamento atteso |
|---|---|
| Casa → Avvia analisi completa | Il pulsante indica che l’analisi è in corso. Un secondo tocco non invia una nuova richiesta. L’esito appare accanto al comando. |
| Casa → Ripeti confronto | Se la lettura è scaduta mentre la pagina era aperta, ASM chiede di rileggere il catalogo. |
| Casa → Apri i report e le proposte | La vista si apre dall’inizio e il focus torna alla navigazione. |
| Dispositivi → Azzera filtri | I filtri vengono rimossi. Sul telefono puoi scorrere i risultati senza aprire la tastiera. |

### Primo accesso e aggiornamento dalla 0.1.0

Prima di aggiornare, salva una copia della configurazione, dei report e delle
regole. Sospendi le automazioni che inviano modifiche finché non hai verificato
il nuovo funzionamento. Entra in Home Assistant (HA) come amministratore e apri
**Impostazioni → Dispositivi e servizi**. Se Alexa Surface Manager (ASM) è già
presente, conserva la voce esistente.

| Situazione | Cosa fare | Risultato da controllare |
|---|---|---|
| Prima configurazione | Scegli **Aggiungi integrazione → Alexa Surface Manager**. Con **Solo locale** puoi iniziare senza account Amazon. | Il pannello si apre dalla barra laterale. Lo storico può essere vuoto. |
| Configurazione solo YAML | Se vuoi collegare Amazon, aggiungi ASM da HA e riporta cartella dei report e corrispondenze tra stanze in **Avanzate**. Se la voce è disabilitata, riattivala. | La voce attiva ha precedenza sulla configurazione YAML. |
| Amazon da collegare dopo l’aggiornamento | Scegli **Riconfigura**. ASM usa la propria registrazione, anche se hai già Alexa Media Player. Per un account italiano scegli **amazon.it**. | L’accesso si apre su **www.amazon.com** in italiano. Il catalogo resta su **amazon.it**. |
| Pagina finale vuota o «Page Not Found» | Verifica che l’indirizzo inizi esattamente con il prefisso mostrato nel modulo. Entro dieci minuti incollalo per intero solo nel campo **Indirizzo finale di Amazon**. | Se il collegamento scade o viene rifiutato, usa il nuovo link. Inserisci password e codici solo su Amazon. Tieni privato l’indirizzo finale. |
| Vecchia cartella dei report personalizzata | Confronta `ignore.yaml` e `semantic_devices.yaml` con i file sotto `alexa_surface_manager/`. Copia o unisci a mano le regole necessarie. In **Configura**, seleziona **Ho verificato i file delle regole di ASM** se richiesto. | Fino alla conferma restano bloccati il salvataggio delle regole e i comandi alle luci composte. Cambiare `output_dir` lascia le regole nei percorsi fissi. |
| Report salvati sotto `www/` | Sposta i report in una cartella privata sotto la configurazione di HA. In **Configura → Avanzate** aggiorna **Cartella dei report**. Se usi solo YAML, correggi `output_dir` nel file. | ASM rifiuta `www/` e le sue sottocartelle. L’aggiornamento lascia al loro posto i vecchi file. Verifica anche le copie accessibili pubblicamente. |

### Percorsi nella vista guidata

Apri **Alexa Surface Manager** dalla barra laterale. Sostituisci eventuali
segnalibri alla pagina HTML interna. In **Strumenti → Indice completo** cerca
il titolo o il nome del servizio. Le 61 voci coprono 59 servizi, comprese
le due varianti del piano stanze e i due formati di esportazione. La voce
informativa indica come proseguire. Il servizio `control_master_light` è
riservato ai modelli delle luci composte.

| Voglio… | Percorso | Come leggere il risultato |
|---|---|---|
| Controllare il catalogo dopo l’accesso | **Casa → Leggi dispositivi e stanze**, poi **Confronta con Home Assistant** | Verifica data, dispositivi e stanze prima di proseguire. Dopo una ricarica di ASM i vecchi report restano nello storico. La lettura non avvia la ricerca di nuovi dispositivi. |
| Distinguere due nomi simili | **Dispositivi → Nomi o alias in comune** | Apri la scheda e confronta produttore, stanza ed entità collegata. **Torna ai risultati** conserva la ricerca. **Azzera filtri** ripristina l’elenco. |
| Capire chi potrebbe rispondere | **Stanze → Simula** | La simulazione usa l’elenco caricato. Controlla inclusi, esclusi e dati mancanti. Per verificare la risposta reale serve una prova vocale separata. |
| Cambiare nome o stanza | **Scheda del dispositivo → Modifica nome o stanza su Alexa** | L’aggiunta conserva le altre appartenenze. La rimozione interessa una sola stanza. Lo spostamento richiede due operazioni. |
| Rinominare un gruppo | **Stanze → Rinomina un gruppo Alexa** | Verifica il gruppo e il nome di partenza. La rinomina conserva i membri. |
| Preparare una luce composta | **Dispositivi → Abbina relè e lampadina → Genera anteprima YAML** | Controlla i tre frammenti prima dell’installazione manuale. Un aggiornamento di ASM conserva il vecchio modello. |
| Controllare una luce composta | **Dispositivi → Stato delle luci composte → Aggiorna stato** | La lettura usa gli stati di HA senza accendere la luce. A relè spento, «accesa» può essere l’ultima informazione ricevuta dalla lampadina. |
| Rivedere l’esposizione | **Strumenti → Esposizione e YAML** | `apply_alexa_yaml_plan` mostra le differenze. L’esecuzione è bloccata anche da HA. Salva una copia, modifica a mano il file di esposizione, controlla la configurazione e ripeti la verifica. |
| Confrontare due letture | **Attività → Scegli le versioni** | Scegli una lettura precedente e una successiva. Se il confronto viene saltato, i conteggi a zero non consentono conclusioni. |
| Recuperare una modifica | **Attività → Vai allo storico → Simula il ripristino** | Seleziona un report eseguito di `apply_repair_plan` o `apply_ha_area_suggestions`. Controlla le operazioni recuperabili. Nel pannello il ripristino è solo simulato. |

### Come interpretare il collegamento a Home Assistant

In **Dispositivi → Collegamento a Home Assistant** usa il filtro e confronta la
scheda dello stesso dispositivo. Un catalogo Alexa può contenere riferimenti
ad altre installazioni HA. Prima di rimuovere una voce, identifica quella
che l’ha esposta.

| Filtro | Cosa verificare |
|---|---|
| **Entità trovata** | HA restituisce uno stato. La risposta ai comandi va verificata separatamente. |
| **Entità non disponibile** | Lo stato è `unavailable` oppure l’entità è nel registro e manca lo stato corrente. Controlla l’integrazione che la gestisce. |
| **Entità non trovata** | Il riferimento di Alexa manca sia negli stati sia nel registro di questa installazione. Controlla l’origine prima di intervenire. |
| **Collegamento da verificare** | ASM ha un riferimento ma mancano informazioni affidabili per verificarlo. Controlla l’identificativo e aggiorna l’elenco. |
| **Nessun riferimento HA** | ASM non riconosce un collegamento a HA per questa voce. Controlla il produttore nella scheda Alexa. |

### Conferma, interruzioni e ripristino

La coda può inviare ad Alexa quattro tipi di modifica. Puoi rinominare
un dispositivo o un gruppo, aggiungere un membro a una stanza o rimuoverlo.
Per uno spostamento, ASM verifica l’aggiunta alla destinazione e la presenza
nella stanza iniziale prima di richiedere la rimozione.

1. Controlla i destinatari e le proposte escluse. Il piano corrente dura al massimo 24 ore.
2. Verifica l’anteprima monouso. Vale cinque minuti. Dopo una ricarica ripeti l’anteprima.
3. Digita `EXECUTE`, leggi il riepilogo e conferma solo le operazioni previste. **Annulla** cancella il testo e conserva la bozza. **Scarta proposta** o **Svuota coda** rimuove la selezione locale.
4. Apri **Attività → Vedi ultimo esito**. Se l’invio si interrompe, usa **Ricontrolla il dispositivo** o **Rileggi le stanze** quando disponibili. Altrimenti aggiorna l’elenco in **Casa**. Controlla nome e appartenenze prima di riprovare.

Se il dispositivo compare in entrambe le stanze e vuoi completare lo
spostamento, prepara solo la rimozione dalla stanza di partenza. Se compare
già solo nella destinazione, fermati. Per annullare una modifica già eseguita
dalla coda, prepara l’azione inversa e confermala separatamente.

| Altre operazioni | Limite del pannello | Chiamata diretta in HA |
|---|---|---|
| Sincronizzazione delle stanze e assegnazione delle aree | Simulazione | Ricontrolla le rispettive anteprime. La sincronizzazione ricalcola le appartenenze senza applicare le esclusioni. Modificando l’area di un dispositivo puoi cambiare anche quella delle entità che la ereditano. |
| Esclusioni e regole delle luci composte | Preparazione e simulazione | `apply_policy` e `apply_semantic_policy` richiedono `execute: true` e `confirm: true`. Un’anteprima incompleta blocca la scrittura. Conserva `backup_path` se ASM sostituisce un file. |
| Piani di correzione | Simulazione delle proposte aggiornate | Rigenera i vecchi piani. `remove_room_mapping` richiede una modifica manuale. `adopt_ha_entity` è stato rimosso. Usa la procedura di ricerca già configurata. |
| Eliminazione di un gruppo o dispositivo | Solo anteprima di un gruppo proposto da un piano. Per il dispositivo la scheda è informativa. | Servono nome corrente esatto ed entrambe le conferme. Il gruppo deve essere vuoto. Le eliminazioni sono irreversibili in ASM. |
| Pulizia dei report | Anteprima dei file eliminabili | Scegli `alexa_surface_manager/` o una sua sottocartella. Vengono considerati solo i report JSON riconosciuti nella cartella scelta. Conserva a parte i report necessari per il ripristino. |

Le chiamate dirette in HA seguono i requisiti del [singolo servizio](RIFERIMENTO_SERVIZI_IT.md)
e saltano la coda. Per esempio, `rollback_apply_report` esegue le azioni inverse
con `execute: true` senza accettare `confirm`. Controlla il report sorgente
e la simulazione prima di procedere.

### Verifiche disponibili

Il [collaudo della barra laterale](VERIFICA_PANNELLO_IT.md#fase-26n--pannello-su-home-assistant-os)
ha verificato una lettura reale, il confronto e l’anteprima di una rinomina
annullata prima dell’invio. Il [registro dei servizi](MATRICE_SERVIZI_14A_IT.md)
distingue le prove con dati simulati da quelle sulle luci e sul catalogo Alexa.
Le sezioni successive conservano i risultati delle versioni precedenti.

## Fase 24C

| Cosa vedi | Cosa fare | Effetto |
|---|---|---|
| «Il pannello non si è aperto» | Segui l'indicazione su accesso, integrazione o connessione. Premi **Riprova ad aprire il pannello**. | Rilegge i dati salvati in Home Assistant. |
| Lettura dell'elenco fallita | In **Casa** premi **Leggi dispositivi e stanze**. Se serve, rinnova l’accesso Amazon dalla voce ASM in Home Assistant. | Ricontrolla l'accesso e, se riesce, legge l'elenco. Il confronto richiede dati completi. |
| «Invio interrotto» dopo aver ricaricato la pagina | Aggiorna l'elenco in **Casa**, cerca il dispositivo e controlla nome e stanze. | Una lettura completa e attuale toglie l'avviso. Verifica tu il risultato della modifica. |
| Una rinomina, un'aggiunta o una rimozione è rimasta incerta | Se disponibile, premi **Ricontrolla il dispositivo** nell'esito della modifica. | Legge di nuovo l'elenco. Se il risultato coincide, **Attività** mostra «Stato ricontrollato» e conserva l'incertezza della risposta originale. |
| Spostamento incerto | Usa **Rileggi le stanze** se proposto. | Verifica partenza e destinazione. Se il dispositivo compare in entrambe, controlla quale appartenenza conservare. |

Nessuno di questi pulsanti ripete una modifica. Se trovi già il nome o la
stanza richiesti, fermati. Se la verifica resta incompleta, controlla
anche nell'app Alexa prima di preparare una nuova proposta.

## Fase 24B

Se aggiorni dalla beta.2, mantieni la voce esistente. In **Configura**
apri le opzioni avanzate per controllare i nomi delle stanze e la
cartella dei report. Modifica le righe oppure il testo JSON. Se li
modifichi entrambi e le due mappe non coincidono, il modulo segnala il
conflitto. Al primo accesso dopo il riavvio aggiorna l'inventario in
**Casa**. I report precedenti sono disponibili come storico.
Vedi la [prova di aggiornamento](MATRICE_SERVIZI_14A_IT.md#fase-24b).

## Fase 24A

Nella prova della `0.1.0-beta.3`, **Dispositivi → Stato delle luci composte
→ Aggiorna stato** legge soltanto gli stati locali. La scheda della luce
principale offre lo stesso comando. Il riepilogo richiede un abbinamento
esplicito. Se il file delle regole è illeggibile, correggilo e riprova.
Vedi [come interpretare i riscontri](USO_QUOTIDIANO_IT.md#come-leggere-lo-stato-di-una-luce-composta).

**Abbina relè e lampadina** prepara l'anteprima. Per una lampadina
già inclusa in una luce composta verifica i componenti fisici prima di
procedere. Il pannello segnala se scegli una luce composta come componente.
Il servizio che aziona la luce resta separato da questi due comandi.

## Fase 23D

Nel percorso **Luce composta** il selettore del controllo offre script,
Matter e [verifica tramite Home Assistant](USO_QUOTIDIANO_IT.md#verifica-tramite-home-assistant).
Cambiare modalità invalida la vecchia anteprima. Le scelte manuali di
luminosità e temperatura consentono di omettere il colore.

## Fase 22A

La fase 22A ha riunito 61 voci in **Strumenti → Indice completo**.
Il [riferimento dei servizi](RIFERIMENTO_SERVIZI_IT.md) riporta i titoli
attuali e i nomi tecnici. La versione `0.1.0-beta.2` precedeva la vista guidata.

| Voglio… | Percorso guidato | Cosa verificare |
|---|---|---|
| Controllare se Alexa ha aggiunto un dispositivo | **Casa → Leggi dispositivi e stanze** | La lettura non avvia una ricerca Amazon. Cerca l'oggetto nella nuova lettura. |
| Capire quale luce risponde | **Stanze → Simula** | Usa i dati salvati senza inviare comandi. Per salvare un nuovo report cerca «Simula una frase per stanza» in **Strumenti**. |
| Confrontare due lampade omonime | **Dispositivi → Nomi o alias in comune** | Confronta la stanza e il produttore prima di scegliere. |
| Cambiare nome o stanza | **Scheda del dispositivo → Modifica nome o stanza su Alexa** | Controlla la proposta. Solo la conferma finale della coda invia la modifica. |
| Cambiare il nome di un gruppo | **Stanze → Rinomina un gruppo Alexa** | Verifica il gruppo e il nome di partenza prima dell'anteprima. |
| Controllare o recuperare una modifica | **Attività → Vedi ultimo esito** oppure **Vai allo storico** | La coda conserva l'esito della sessione. Il ripristino da report nel pannello è una simulazione. |
| Preparare una luce composta | **Dispositivi → Abbina relè e lampadina** | Il modulo prepara tre frammenti YAML da installare separatamente. |
| Controllare la configurazione | **Strumenti → Esposizione e YAML** oppure **Compatibilità Alexa** | Se il controllo manca, il collegamento apre lo strumento senza eseguirlo. |

### Campi e conferme

Dalla fase 23D i moduli HA presentano 253 campi per 60 servizi, incluso
quello riservato ai modelli di luce. Gli schemi ne accettano
[dieci in più per compatibilità](#campi-dei-moduli-ha). Nove sono alternative a `report_path`. Il decimo,
`ignore_path` su `sync_rooms_from_ha_areas`, va omesso. Un percorso
esplicito non vuoto blocca la chiamata anche in anteprima.

**Controlla la sorgente.** `validate_policy` legge il catalogo Alexa.
I piani YAML derivano invece da report salvati. Verifica la data del report
prima di selezionare le righe. Le simulazioni dei file e del ripristino
restano separate dall'esecuzione diretta in HA.

**Controlla la destinazione.** `apply_ha_area_suggestions` può modificare
l'area di un'entità o del dispositivo che la ospita. Nel secondo caso
controlla anche le entità che ereditano l'area. Per gli spostamenti
tra stanze Alexa, verifica invece entrambe le stanze dopo l'invio.

## Fase 21H

| Domanda | Percorso | Cosa succede |
|---|---|---|
| «Perché questa luce non appare nella prova?» | **Stanze → Simula** | Il pannello spiega quali dispositivi potrebbero rispondere, quali sono esclusi e per quali mancano dati. Se cambia l'elenco, ripeti la simulazione. |
| «La lampada è già presente due volte?» | **Dispositivi → Abbina relè e lampadina** | Controlla se relè e lampadina risultano già esposti, anche nelle pagine successive caricate. Avvisa quando la lettura è incompleta. |
| «Lo spostamento è riuscito?» | **Attività → Vedi ultimo esito** | Riapre il risultato. **Rileggi le stanze** controlla dove si trova ora il dispositivo senza ripetere lo spostamento. |
| «Cosa potrei annullare?» | **Attività → Vai allo storico → Simula il ripristino** | Mostra le operazioni recuperabili per il report selezionato. Cambiando file si scarta l'anteprima precedente. |
| «Cosa ho configurato?» | **Strumenti → Esposizione e YAML** | Mostra i controlli del file o propone di aprire lo strumento. |
| «Come verrebbe presentato ad Alexa?» | **Strumenti → Compatibilità Alexa** | Apre le simulazioni di compatibilità. Nessun dispositivo viene azionato. |

L'indice comprende 61 voci per 59 servizi, inclusi quelli solo informativi.
Le varianti di uno stesso servizio hanno scopi distinti. La ricerca
accetta anche «rele lampadina», «doppioni» e «spegni le luci».

## Fase 21G

| Obiettivo | Dove | Effetto |
|---|---|---|
| Cambiare navigazione | **Vista classica** o **Vista guidata** | Preferenza di questo browser. Al primo accesso si apre Casa. |
| Capire cosa vede Alexa | **Casa → Leggi dispositivi e stanze** | Verifica l'accesso se necessario e salva il catalogo. |
| Controllare le assegnazioni | **Casa → Confronta con Home Assistant** | Salva il confronto. L'analisi completa rimane facoltativa. |
| Cercare un doppione o una stanza errata | **Casa → Solo da esaminare** | Filtra localmente gli avvisi per dispositivo. |
| Verificare un invio senza bozze in sospeso | **Attività → Vedi ultimo esito** | Riapre il risultato della sessione senza ripetere l'operazione. |
| Chiarire uno spostamento incerto | **Rileggi le stanze** nell'esito, quando disponibile | Controlla entrambe le stanze e conserva l'esito iniziale. Nessun nuovo invio di modifiche. |

## Fase 21F

Le quattro operazioni eseguibili dalla coda sono state provate nella
[vista guidata con oggetti temporanei su Alexa](VERIFICA_PANNELLO_IT.md#fase-21f).

| Percorso | Verifica dopo l'invio | Ritorno allo stato iniziale |
|---|---|---|
| Stanze → Rinomina un gruppo | Identità del gruppo e nuovo nome | Rinomina inversa sullo stesso gruppo |
| Casa → Scheda → Rinomina | Stesso dispositivo, nome aggiornato | Nuova rinomina col nome precedente |
| Scheda → Aggiungi alla stanza | Presenza nella destinazione | Rimozione da quella stanza |
| Scheda → Sposta | Aggiunta verificata prima della rimozione, poi controllo di entrambe le stanze | Spostamento inverso |
| Scheda → Rimuovi dalla stanza | Assente nella stanza e ancora nel catalogo | Nuova aggiunta alla stanza, se necessaria |

Ogni operazione inversa passa dalla propria anteprima e conferma.
L'annullamento nel riepilogo è possibile prima dell'invio.

## Fase 21E

La revisione è comune alle due viste. Le [prove della coda](VERIFICA_PANNELLO_IT.md#fase-21e)
coprono la preparazione, l'annullamento e le condizioni che bloccano l'invio.

| Obiettivo | Comando | Risultato |
|---|---|---|
| Preparare una modifica diretta | Prepara spostamento, rinomina, aggiunta o rimozione | Mostra il destinatario e l'effetto. Nessun invio ad Alexa. |
| Cambiare dispositivo nell'editor | Cerca un altro dispositivo | Mostra ricerca e filtri. |
| Riprendere una proposta | Rivedi la coda | Mostra la selezione corrente con il campo di conferma vuoto. |
| Confrontare le proposte | Vedi tutti i piani | Ripristina la lista completa senza cambiare la selezione. |
| Verificare | Verifica anteprima oppure Anteprima coda | Controlla la proposta. Per ripetere usa Ripeti anteprima. |
| Rivedere i destinatari | Apri riepilogo finale | Richiede anteprima valida e `EXECUTE`. Separa le azioni escluse. |
| Tornare indietro | Annulla oppure Esc | Chiude il riepilogo e cancella il testo digitato. |
| Procedere | Conferma spostamento, rinomina, aggiunta o rimozione. Per più operazioni, Applica le modifiche | Ricontrolla la selezione e la validità prima di inviare le azioni consentite. |
| Abbandonare | Scarta proposta oppure Svuota coda | Rimuove la selezione locale. Le modifiche già eseguite restano valide. |

## Fase 21D

I [percorsi a confronto](VERIFICA_PANNELLO_IT.md#fase-21d) mantengono le
61 voci della fase 21C. Cambiano ricerca, orientamento e lettura degli esiti.

| Azione | Classica | Guidata | Effetto |
|---|---|---|---|
| Cercare dopo la lettura | Panoramica | Casa o Dispositivi | Filtra localmente e apre la scheda scelta. |
| Tornare prima di preparare una modifica | Torna alla scheda | Torna alla scheda | Riapre la stessa scheda se l'inventario è ancora valido. |
| Annullare la conferma finale | Coda | Attività | Conserva la proposta e cancella la conferma. Nessuna esecuzione. |
| Tornare dopo la revisione | Torna all’editor | Torna ai dispositivi | Riporta rispettivamente al modulo o alla ricerca. |
| Confrontare due letture | Storico | Attività | Richiede due versioni distinte. Vedi le differenze apre i dettagli disponibili. |
| Cambiare lampadina nel modulo | Strumenti avanzati | Dispositivi | Ripristina le opzioni della lampadina scelta nello stesso modulo. Nessuna installazione automatica. |

## Fase 21C

La vista guidata offre cinque destinazioni. Le voci dell'indice
sono raggruppate per attività. I conteggi della tabella si riferiscono a
quelle voci. I collegamenti e i filtri locali non aggiungono servizi.

| Percorso | Voci | Prova e risultato atteso |
|---|---:|---|
| Casa | 7 | Verificare il collegamento, leggere il catalogo e confrontarlo con HA. I report precedenti restano distinguibili dalla sessione corrente. |
| Dispositivi | 8 | Incrociare tipo, riferimento HA e alias. Aprire un omonimo, tornare alla lista, azzerare anche i soli filtri. Preparare la luce composta dalla lista o dalla scheda. |
| Stanze e gruppi | 12 | Scegliere stanza e comando, verificare gli inclusi, gli esclusi e gli eventuali dati insufficienti. Aprire una scheda e tornare alla stanza. I due versi del confronto HA e Alexa hanno collegamenti distinti. |
| Attività | 9 | Filtrare gli esiti, distinguere coda e report, scegliere il formato di esportazione e un report compatibile con il recupero. |
| Strumenti | 25 | Cercare per nome attuale, dicitura precedente o servizio. L'indice porta alla scheda, anche per le funzioni che richiedono dati aggiuntivi o restano informative. |

Le **61 voci** corrispondono a 59 servizi. `build_room_sync_plan` ha
una variante per i dispositivi esterni e `export_report` distingue CSV e
Markdown. Il controller dei template resta fuori dal catalogo.
Verificati 54 pulsanti e 7 voci informative. Dei 54 pulsanti, 50 preparano
una richiesta e 4 portano prima a una scelta o a un modulo. La prova
intercetta le richieste nel browser. Nessun clic nell'indice autorizza
una scrittura.

Per ripetere il collaudo vedi [verifica del pannello](VERIFICA_PANNELLO_IT.md#fase-21c).

## Fase 21B

| Percorso | Lettura o modifica | Controllo |
|---|---|---|
| Configura → Avanzate | Salva le opzioni locali e ricarica ASM | Un indirizzo sconosciuto o due mappe in conflitto bloccano il salvataggio. |
| Panoramica | Carica i report locali | Un inventario precedente al riavvio è segnalato come storico. |
| Leggi dispositivi e stanze | Se serve verifica la sessione, poi richiede l'inventario | Un controllo dell'accesso fallito o privo di riscontro ferma la lettura guidata. |
| Confronta con Home Assistant | Rilegge Alexa e produce il report delle assegnazioni | Il risultato deve corrispondere al file e alla revisione della richiesta. |
| Dispositivi → Collegamento a Home Assistant | Filtra nel browser | Distingue entità trovate, non disponibili, mancanti, riferimenti da verificare e voci senza riferimento HA. [Significato dei filtri](VERIFICA_PANNELLO_IT.md#fase-26n--pannello-su-home-assistant-os). |
| Tutti i dispositivi → Solo da esaminare | Filtra nel browser | Mostra il numero di risultati e permette di azzerare i filtri. |
| Apri dispositivo | Mostra i dati Alexa e HA dello stesso dispositivo | Un nome ambiguo lascia la scheda consultabile. La modifica resta bloccata. |
| Modifica nome o stanza su Alexa | Apre l'editor con il dispositivo già selezionato | La selezione richiede un inventario corrente. Per applicare serve la conferma in coda. |
| Torna ai risultati | Ripristina la lista | Conserva testo, filtro, pagina, posizione e focus della tastiera. |

L'analisi completa resta disponibile separatamente. La procedura guidata
non avvia la pubblicazione delle entità o la ricerca di nuovi dispositivi su Alexa.

## Fase 21A

Queste voci aggiornano le tabelle storiche per il codice successivo alla beta.2.

| Comando o percorso | Effetto verificabile |
|---|---|
| Panoramica → Aggiorna analisi · 35 passaggi | Legge le fonti e salva i report. Distingue i passaggi facoltativi da quelli falliti. |
| Cerca → Apri dispositivo | Apre il dispositivo selezionato anche se non ha avvisi. Nessuna azione entra in coda. |
| Aggiorna stanze e gruppi | Mostra nomi, membri e sottogruppi dopo la lettura. Indica se l'elenco è parziale. |
| Seleziona le proposte mostrate / tutte le filtrate | Due comandi distinti, con il numero di proposte selezionabili. La conferma elenca tutti i destinatari. |
| Rivedi solo la proposta / Rivedi insieme | Conserva la bozza esclusa o include le altre proposte compatibili su richiesta esplicita. |
| Rileggi le stanze | Verifica le assegnazioni di uno spostamento incerto senza ripetere la scrittura. |
| Simula i comandi vocali per stanza | Analizza frasi e possibili destinatari. Nessun comando vocale viene inviato. |
| Simula | Otto strumenti con prova predefinita hanno ora un'etichetta di simulazione. Verificare l'esito del report. |
| Prepara il piano di esposizione / delle regole | Genera il piano locale con le voci selezionate. La coda non applica questi file. |
| Prepara il codice per una luce composta | Guida alla generazione del codice da verificare prima dell'installazione. |
| Esporta il confronto Alexa e HA | Produce il file CSV o Markdown richiesto. |

## Verifiche precedenti

Per le chiamate dirette di Home Assistant consulta il
[registro delle prove dei 60 servizi](MATRICE_SERVIZI_14A_IT.md).
La [verifica della fase 15](VERIFICA_PANNELLO_IT.md#fase-15) copre entrambe le
larghezze dello schermo, la procedura guidata e i comandi che richiedono altri dati.
La [prova 14H](VERIFICA_PANNELLO_IT.md#fase-14h) copre **Precedenti**,
**Successivi**, ricerca per ID, nome, alias, produttore e stanza, filtro
**Solo nomi duplicati** e ricerca gruppi. I filtri agiscono nel browser.
La lettura a pagine richiede l’accesso amministrativo al pannello.

In **Risolvi → Gestisci un dispositivo Alexa** puoi cambiare un nome o
una stanza. La [prova 14G](VERIFICA_PANNELLO_IT.md#fase-14g) parte dal
modulo e termina con la rilettura automatica del catalogo reale.
In **Risolvi → Rinomina un gruppo Alexa** puoi scegliere il gruppo e
preparare una rinomina da verificare in coda. La
[procedura 14E](VERIFICA_PANNELLO_IT.md#fase-14e) descrive i controlli
e la rilettura dopo la conferma.
La [prova della coda su Alexa](VERIFICA_PANNELLO_IT.md#fase-14d) ha
verificato la rinomina di un gruppo vuoto da una proposta manuale.
La creazione e la rimozione sono passate dai servizi HA di ASM.
La [prova con un dispositivo virtuale](VERIFICA_PANNELLO_IT.md#fase-14f)
ha verificato le altre tre operazioni della coda sul catalogo reale.
Le tabelle qui sotto descrivono il pannello e le prove sintetiche precedenti.

## Verifica dopo le fasi 4–10

| Controllo sul pannello assemblato | Risultato con dati sintetici |
|---|---|
| Catalogo | 61 schede per 59 servizi distinti. Il sessantesimo servizio è il controller interno per i template. |
| Schede informative | 7 schede prive di pulsante di invio. |
| Schede con azione | Su 54 pulsanti, 50 generano una richiesta intercettata senza esecuzione reale e 4 richiedono prima un dato o una selezione. |
| Percorsi con dati mancanti | `start_discovery`, `build_approved_policy_plan`, `build_master_feature_create_plan` e `rollback_apply_report` guidano alla compilazione o selezione senza invio immediato. |
| Coda | I test dei quattro percorsi verificano l'anteprima vincolata al piano, il destinatario e il rifiuto del riuso. |
| Moduli HA | I campi aggiunti, gli alias mantenuti e il limite di `ignore_path` sono descritti in fondo alla pagina. |

Le righe del rilievo iniziale documentano i casi da riprodurre. Per le
verifiche successive consulta la [revisione aggiornata](VERIFICA_PANNELLO_IT.md).

## Rilievo iniziale prima delle correzioni

Le tabelle da **Diagnostica** a **Controller interno** riportano i risultati
iniziali in un ambiente simulato. Mantengono anche i problemi risolti nelle
fasi successive. Per lo stato attuale dei parametri consulta i
[campi dei moduli HA](#campi-dei-moduli-ha).

- **Invii** conta le richieste generate dalle schede, dai pulsanti dichiarativi
  e dal modulo Discovery. Le prove aggiuntive sono indicate come «indiretto»
  oppure «rifiutato». Nessuna prova del backend ha eseguito modifiche.
- **Pannello** indica la facoltà massima prevista dal server. «Coda» indica
  le quattro sole modifiche eseguibili dopo conferma. «Prova» indica che un
  servizio in grado di scrivere è limitato all'anteprima nel pannello.
  «Report» può creare file locali. Le chiamate dirette HA seguono altri vincoli.
- **Senza YAML** descrive il percorso simulato in assenza dei file facoltativi.
  «Risposta» significa solo che il gestore ha risposto. «Prerequisito» indica
  un'eccezione dovuta a un file o a un report mancante. «Rifiuto» indica HTTP
  400 previsto dall'API. Non si deduce il funzionamento di Alexa dalla risposta.
- Con i file minimi e i report prodotti dalle prove precedenti l'API simulata
  risponde per 58 servizi distinti. Restano possibili risultati bloccati,
  vuoti o parziali. Nei quattro casi di coda si è provata la sola anteprima
  con destinatari sintetici. Il controller interno e la cancellazione di un
  dispositivo sono stati correttamente esclusi dall'API del pannello.

## Diagnostica

| Servizio e dicitura | Invii | Pannello | Senza YAML | Evidenza o limite |
|---|---:|---|---|---|
| `check_alexa_session` · Verifica la sessione Alexa | 4 | Report | Risposta | — |
| `build_attention_report` · Prossime azioni consigliate | 2 | Report | Risposta | Senza sorgenti il riepilogo del flusso può essere saltato. |
| `audit_alexa_to_ha` · Verifica i dispositivi Home Assistant | 3 | Report | Risposta | — |

## Inventario

| Servizio e dicitura | Invii | Pannello | Senza YAML | Evidenza o limite |
|---|---:|---|---|---|
| `refresh_inventory` · Aggiorna l'elenco dispositivi | 2 | Report | Risposta | 14H, elenco aggiornato e riletto dopo ogni modifica. Filtri locali e pagine verificate separatamente. |
| `start_discovery` · Aggiorna i dispositivi rilevati da Alexa | 3 | Prova | Risposta | Due ingressi senza Skill ID bloccati. Solo il modulo compilato genera una simulazione. |
| `diff_inventory` · Confronta due elenchi dispositivi | 2 | Report | Risposta | Con una sola versione il confronto è saltato. Con due è possibile. |
| `build_post_discovery_drift` · Differenze dopo l'aggiornamento dispositivi | 2 | Report | Risposta | Ricalcolo dello storico. Non avvia una ricerca. |
| `build_rename_advisor` · Suggerisci nomi più chiari | 2 | Report | Risposta | Rinomina da modulo per gruppi (14E) e dispositivi (14G e 14H). Omonimi verificati in simulazione. |

## Comandi vocali

| Servizio e dicitura | Invii | Pannello | Senza YAML | Evidenza o limite |
|---|---:|---|---|---|
| `build_voice_ready_report` · Prepara lo stato dei comandi vocali | 2 | Report | Risposta | Un report critico può essere prodotto da un passaggio completato. |
| `run_voice_ready_check` · Verifica i comandi vocali | 3 | Report | Risposta | Senza YAML, 3 errori diretti e 12 passi saltati su 35. Con YAML, 35 terminati. |
| `build_voice_surface_report` · Analizza cosa è esposto alla voce | 2 | Report | Risposta | — |
| `build_voice_command_report` · Analizza i comandi vocali | 2 | Report | Risposta | — |

## Stanze

| Servizio e dicitura | Invii | Pannello | Senza YAML | Evidenza o limite |
|---|---:|---|---|---|
| `list_rooms` · Elenca le stanze Alexa | 2 | Report | Risposta | — |
| `build_room_membership_editor` · Rivedi i dispositivi nella stanza | 2 | Report | Risposta | 14G e 14H, aggiunta, rimozione o spostamento. In 14H ricerca della stanza nel modulo. |
| `build_room_assignment_editor` · Assegna i dispositivi alle stanze | 2 | Report | Risposta | — |
| `build_room_sync_plan` · Prepara l'allineamento delle stanze / Prepara la pulizia dei dispositivi esterni | 4 | Report | Risposta | Verificate entrambe le configurazioni, inclusa quella per gli esterni. |
| `sync_rooms_from_ha_areas` · Allinea le stanze con Home Assistant | 2 | Prova | Risposta | Campo accettato ma assente dal modulo HA — `ignore_path`. |
| `suggest_ha_areas_from_alexa` · Suggerisci le aree per Home Assistant | 2 | Report | Risposta | — |
| `apply_ha_area_suggestions` · Aggiorna le stanze in Home Assistant | 2 | Prova | Risposta | Campo accettato ma assente dal modulo HA — `plan_path`. |
| `build_homeless_triage` · Analizza i dispositivi senza stanza | 2 | Report | Risposta | — |

## Dispositivi esposti

| Servizio e dicitura | Invii | Pannello | Senza YAML | Evidenza o limite |
|---|---:|---|---|---|
| `audit_alexa_yaml` · Verifica la configurazione di esposizione | 2 | Report | Prerequisito | — |
| `build_alexa_yaml_plan` · Prepara il piano di esposizione | 2 | Report | Prerequisito | Campo accettato ma assente dal modulo HA — `plan_path`. |
| `build_yaml_editor` · Prepara le modifiche all'esposizione | 2 | Report | Prerequisito | Campo accettato ma assente dal modulo HA — `plan_path`. |
| `build_yaml_cleanup_plan` · Prepara la pulizia dell'esposizione | 2 | Report | Prerequisito | Campo accettato ma assente dal modulo HA — `plan_path`. |
| `build_semantic_yaml_plan` · Prepara l'esposizione dei dispositivi composti | 2 | Report | Prerequisito | Campo accettato ma assente dal modulo HA — `plan_path`. |
| `build_approved_yaml_plan` · Approva il piano di esposizione | indiretto | Report | Prerequisito | Richiede righe selezionate e un piano sorgente. Campo accettato ma assente dal modulo HA — `plan_path`. |
| `render_alexa_yaml` · Mostra l'anteprima della configurazione | 2 | Report | Prerequisito | — |
| `apply_alexa_yaml_plan` · Mostra le modifiche ad alexa.yaml | 2 | Prova | Prerequisito | Campo accettato ma assente dal modulo HA — `plan_path`. |

## Regole

| Servizio e dicitura | Invii | Pannello | Senza YAML | Evidenza o limite |
|---|---:|---|---|---|
| `validate_policy` · Verifica le regole | 2 | Report | Risposta | — |
| `build_policy_editor` · Rivedi le regole di esclusione | 2 | Report | Risposta | La navigazione alla fonte può nascondere le righe. |
| `render_policy` · Mostra l'anteprima delle regole | 2 | Report | Risposta | — |
| `build_approved_policy_plan` · Prepara le regole approvate | 2 | Report | Risposta | In 14A una lista vuota poteva includere ogni suggerimento. Dalla 14B il servizio richiede una selezione esplicita e verifica le proposte nell'editor. `plan_path` è un alias tecnico. |
| `apply_policy` · Applica le regole | 4 | Prova | Risposta | Anche i due pulsanti generici della guida chiamano questo servizio. |
| `render_semantic_policy` · Mostra l'anteprima delle regole composte | 2 | Report | Prerequisito | — |
| `apply_semantic_policy` · Applica le regole dei dispositivi composti | 2 | Prova | Prerequisito | — |
| `validate_semantic_policy` · Verifica le regole dei dispositivi composti | 2 | Report | Risposta | — |

## Compatibilità Alexa

| Servizio e dicitura | Invii | Pannello | Senza YAML | Evidenza o limite |
|---|---:|---|---|---|
| `audit_complex_devices` · Analizza i dispositivi con più funzioni | 2 | Report | Risposta | — |
| `build_semantic_device_model` · Analizza la struttura dei dispositivi composti | 2 | Report | Prerequisito | — |
| `build_master_feature_wizard` · Prepara la funzione principale | 2 | Report | Prerequisito | — |
| `build_master_feature_create_plan` · Crea la funzione principale | 2 | Report | Risposta | La scheda invia dati vuoti. Una proposta bloccata e nessun frammento. |
| `build_native_discovery_preview` · Anteprima dei dispositivi per Alexa | 2 | Report | Prerequisito | — |
| `build_native_readiness_report` · Verifica la prontezza dell'integrazione | 2 | Report | Prerequisito | Bloccato con inventario di prova vuoto. |
| `build_native_directive_plan` · Prova i comandi dell'integrazione | 2 | Report | Prerequisito | Bloccato con inventario di prova vuoto. |
| `build_native_handler_fixtures` · Dati di test compatibilità | 2 | Report | Prerequisito | — |
| `build_native_dispatch_dry_run` · Prova l'instradamento dei comandi | 2 | Report | Prerequisito | Lo schema iniziale rifiutava `state_report_path`. Il campo è ora supportato. |
| `build_native_state_report_preview` · Stato dei dispositivi visti da Alexa | 2 | Report | Prerequisito | Bloccato con inventario di prova vuoto. |

## Report

| Servizio e dicitura | Invii | Pannello | Senza YAML | Evidenza o limite |
|---|---:|---|---|---|
| `export_report` · Esporta l'ultimo report in CSV / Esporta l'ultimo report in Markdown | 4 | Report | Risposta | CSV e Markdown distinti. Report assente dai dati del pannello. Campo accettato ma assente dal modulo HA — `plan_path`. |
| `prune_reports` · Ripulisci i report più vecchi | 2 | Prova | Risposta | Simulazione. La rimozione effettiva non è annullabile dal pannello. |

## Modifiche

| Servizio e dicitura | Invii | Pannello | Senza YAML | Evidenza o limite |
|---|---:|---|---|---|
| `build_repair_plan` · Prepara un piano di correzione | 2 | Report | Risposta | — |
| `apply_repair_plan` · Applica il piano di correzione | 2 | Prova | Risposta | — |
| `build_autofix_plan` · Prepara le correzioni automatiche | 2 | Report | Risposta | — |
| `apply_autofix_plan` · Applica le correzioni selezionate | 2 | Prova | Risposta | — |
| `rollback_apply_report` · Ripristina le modifiche applicate | 2 | Prova | Risposta | In assenza di selezione simula il ripristino dell’ultimo report di riparazione. |
| `rename_endpoint` · Rinomina il dispositivo Alexa | indiretto | Coda | Risposta | 14G e 14H, modifica e ripristino del nome verificati sullo stesso dispositivo. |
| `rename_group` · Rinomina il gruppo Alexa | indiretto | Coda | Risposta | In 14E anteprima autenticata, conferma e rilettura con Alexa simulata. |
| `delete_group` · Rimuovi la stanza Alexa | indiretto | Prova | Risposta | Si può simulare. L’esecuzione da pannello è vietata. |
| `add_endpoint_to_group` · Aggiungi il dispositivo alla stanza | indiretto | Coda | Risposta | 14G e 14H, aggiunta diretta e prima parte dello spostamento verificate su Alexa. |
| `remove_endpoint_from_group` · Togli il dispositivo dalla stanza | indiretto | Coda | Risposta | 14G e 14H, rimozione singola e seconda parte dello spostamento verificate su Alexa. |
| `delete_endpoint` · Rimuovi il dispositivo da Alexa | rifiutato | Escluso | Rifiuto | La richiesta dal pannello era vietata e lo è ancora. Il campo `output_dir` mancava nel modulo HA ed è stato aggiunto. |

## Controller interno

| Servizio e dicitura | Invii | Pannello | Senza YAML | Evidenza o limite |
|---|---:|---|---|---|
| `control_master_light` · Interno | rifiutato | Escluso | Rifiuto | Riservato ai template. Accesso dal pannello respinto come previsto. |

### Campi dei moduli HA

Il controllo confronta i 60 schemi registrati con i campi di `services.yaml`. Riproduce inoltre il passaggio dal filtro del pannello allo schema e al gestore di `build_native_dispatch_dry_run`. Le prove usano report sintetici, senza invocare dispositivi o servizi cloud.

| Servizio | Campo | Comportamento |
|---|---|---|
| `build_native_dispatch_dry_run` | `state_report_path` | Il modulo lo mostrava, il filtro del pannello lo scartava e lo schema lo rifiutava. Ora il percorso esplicito seleziona un report JSON di `build_native_state_report_preview` sotto la cartella di configurazione. Il file deve avere la struttura attesa. Se manca o è errato, l'operazione fallisce. Omettendo il campo si usa l'ultimo report disponibile nella cartella di output. In sua assenza la simulazione mantiene i segnaposto. |
| `export_report` | `plan_path` | Alias di `report_path` per il report da esportare. |
| `build_approved_policy_plan` | `plan_path` | Alias di `report_path` per il report dell'editor delle regole. |
| `build_alexa_yaml_plan` | `plan_path` | Alias di `report_path` per l'analisi YAML. |
| `build_yaml_editor` | `plan_path` | Alias di `report_path` per l'analisi YAML. L'eventuale piano di modifica si indica separatamente con `plan_report_path`. |
| `build_yaml_cleanup_plan` | `plan_path` | Alias di `report_path` per il piano YAML. |
| `build_semantic_yaml_plan` | `plan_path` | Alias di `report_path` per il modello dei dispositivi. |
| `build_approved_yaml_plan` | `plan_path` | Alias di `report_path` per il piano YAML semantico. |
| `apply_alexa_yaml_plan` | `plan_path` | Alias di `report_path` per il piano YAML selezionato. |
| `apply_ha_area_suggestions` | `plan_path` | Alias di `report_path` per le assegnazioni di area proposte. |
| `rename_endpoint`, `add_endpoint_to_group`, `remove_endpoint_from_group`, `delete_endpoint` | `output_dir` | Aggiunto ai quattro moduli come campo avanzato facoltativo. Cambia la cartella di destinazione del report per quella chiamata. Se omesso vale la cartella configurata. |
| `sync_rooms_from_ha_areas` | `ignore_path` | Il servizio confronta direttamente aree e stanze senza applicare le esclusioni, nemmeno quelle predefinite. Il modulo ne avvisa l'utente e non propone questo campo. Lo schema resta compatibile ma un percorso esplicito non vuoto interrompe la chiamata prima della lettura dell'inventario o della modifica dei gruppi. Verificare sempre l'anteprima. |

Delle 14 omissioni iniziali, quattro sono corrette nel modulo. Sui nove servizi con alias il modulo offre solo `report_path` per evitare due selettori equivalenti. Nelle chiamate dirette usa un solo percorso. Un `plan_path` non vuoto ha in genere precedenza su `report_path`. Per `build_approved_policy_plan` percorsi discordanti vengono rifiutati. Resta una sola eccezione tecnica, `ignore_path` sulla sincronizzazione delle stanze. La regressione `test_service_fields.py` verifica l'insieme dei campi, i due percorsi d'ingresso, le proprietà dello stato effettivamente usate e il blocco delle richieste non supportate.
