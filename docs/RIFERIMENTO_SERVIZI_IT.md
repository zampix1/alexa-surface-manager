# Riferimento dei servizi — Alexa Surface Manager

> **Versione 0.2.0-beta.1.** Il candidato conserva i 60 servizi e i 253 campi. Cambiano l’accesso ad Amazon, il controllo delle luci, i percorsi delle regole e le operazioni YAML. Per iniziare segui il [manuale utente](MANUALE_UTENTE_IT.md).

> Le [prove del pannello](VERIFICA_PANNELLO_IT.md) e la [matrice dei comandi](MATRICE_COMANDI_IT.md) distinguono i controlli simulati dalle operazioni verificate. Consulta anche il [contratto di installazione](INSTALLATION_CONTRACT.md) e la [guida alla migrazione](../MIGRATION.md).

---

## 1. Come leggere il riferimento

Per trovare una funzione apri **Strumenti → Indice completo** e cerca il titolo della scheda o il nome del servizio. Nella vista classica apri **Strumenti avanzati**. La ricerca accetta anche le diciture precedenti. **Azzera filtri** ripristina l'elenco completo. Se la scheda è informativa, segui il percorso indicato per procedere.

Ci sono 61 voci per 59 servizi. Il piano stanze ha due varianti e l'esportazione offre CSV e Markdown. Il sessantesimo servizio, `control_master_light`, è riservato ai modelli delle luci composte.

Per una chiamata diretta usa **Strumenti per sviluppatori → Azioni** in Home Assistant (HA). Sostituisci i segnaposto negli esempi e verifica la destinazione. Gli esempi di modifica lasciano disattivata l'esecuzione.

- **Campi.** I valori fra parentesi sono i valori iniziali delle chiamate dirette. Alcune schede impostano filtri aggiuntivi.
- **Domini delle stanze.** Il filtro iniziale di `domains` per stanze e correzioni comprende `light`, `switch`, `cover` e `climate`. Un elenco vuoto per il confronto generale con HA include tutti i domini.
- **Cartella dei report.** Ogni servizio tranne il controller accetta `output_dir`. Se omesso vale la cartella configurata, di norma `alexa_surface_manager` sotto la configurazione di HA.
- **Sorgenti.** Specifica il percorso del report relativo alla configurazione di HA, inclusa la cartella. Dove sono accettati sia `plan_path` sia `report_path`, usa un solo campo. Per una modifica scegli esplicitamente il file verificato.

## 2. Modello di rischio/effetto (totali verificati)

| Classe | N. | Effetto |
|---|---|---|
| **RO** | **0** | Lettura senza creazione di file |
| **LW** | **25** | Raccoglie dati o legge risultati e salva un report locale |
| **PX** | **19** | Prepara un piano o un'anteprima senza applicare le proposte |
| **MUT** | **16** | Può cambiare Alexa, HA o regole di ASM oppure eliminare report |
| **Totale** | **60** | |

Nel pannello «sola lettura» riguarda dispositivi e configurazione. ASM può salvare sul disco un report anche durante una verifica. I servizi locali possono richiedere risultati ottenuti prima da Alexa.

## 3. Regole di sicurezza delle chiamate di servizio

- **Esecuzione.** Tutti i servizi MUT partono con `execute: false`. Se lo schema accetta `confirm`, anche questo valore parte da `false`. La matrice finale riassume i requisiti.
- **Conferma.** Per rinominare, aggiungere o togliere un membro e per `rollback_apply_report` il servizio diretto accetta `execute` senza `confirm`. Verifica prima l'anteprima.
- **Impronta.** `expected_source_hash` è facoltativo per `apply_policy`, `apply_alexa_yaml_plan` e i piani ordinari di `apply_repair_plan`. È obbligatorio per eseguire `physical_changes`. Se lo SHA-256 fornito è errato, l'API REST di HA risponde con HTTP 400 prima della modifica.
- **File di configurazione.** ASM genera le modifiche a `alexa.yaml` e alle associazioni in `configuration.yaml` per il confronto manuale. I soli file di regole che può sostituire sono `alexa_surface_manager/ignore.yaml` e `alexa_surface_manager/semantic_devices.yaml`. La cartella dei report non modifica questi percorsi.

## 4. Autorizzazioni e conferma

Il pannello e le chiamate dei servizi con un utente HA richiedono un amministratore attivo. I contesti interni di Home Assistant senza utente restano utilizzabili dalle automazioni. Un contesto mancante viene rifiutato. Per le azioni su Alexa collega un account Amazon nelle impostazioni di ASM.

**Dal pannello.** Cerca un dispositivo in **Casa** o **Dispositivi**. **Nomi o alias in comune** aiuta a distinguere due omonimi. Apri **Modifica nome o stanza su Alexa**. Il pannello prepara una proposta con `build_rename_advisor` o `build_room_membership_editor`. Il parametro `device_change` appartiene al pannello. Omettilo quando prepari la chiamata HA. Per un gruppo usa **Stanze → Rinomina un gruppo Alexa**.

**Coda.** Puoi confermare solo `rename_endpoint`, `rename_group`, `add_endpoint_to_group` e `remove_endpoint_from_group`. Servono un piano corrente di massimo 24 ore, un'anteprima monouso di massimo cinque minuti, la parola `EXECUTE` e la conferma finale. L'anteprima è legata ad amministratore, account, proposta e destinatario. Annullando la conferma conservi la bozza.

**Modifiche simultanee.** Per ogni istanza HA, ASM accetta una sola chiamata amministrativa con `execute: true` alla volta. Se un'altra modifica è in corso, la seconda chiamata riceve `write_in_progress` (HTTP 409 nel pannello). Le letture restano disponibili. Il controller delle luci gestisce separatamente ogni coppia relè e lampadina.

**Risposta interrotta.** La protezione copre una singola chiamata. Uno spostamento richiede più passaggi. Se perdi la connessione, rileggi il catalogo prima di agire. Se la modifica è già avvenuta, fermati. Altrimenti verifica cosa manca e genera una nuova anteprima.

**Spostamento.** Prima di rimuovere il dispositivo dalla stanza iniziale, ASM verifica la sua presenza in entrambe le stanze. In caso di dubbio apri **Attività → Vedi ultimo esito** e usa **Rileggi le stanze** se disponibile. Se la rilettura lo trova soltanto nella destinazione fra le due stanze, evita di ripetere lo spostamento. L'esito iniziale rimane registrato.

**Cataloghi estesi.** Il pannello legge `panel-data` con `inventory_page` da zero, `file` e `revision`. Riceve al massimo 250 righe per elenco a ogni richiesta e verifica revisione, identità mascherate e appartenenze prima di abilitare le modifiche. I filtri agiscono nel browser su pagine di 50 risultati senza interrogare di nuovo Alexa. Un ID HA esatto ha precedenza su nomi e alias.

**Selezione.** In Dispositivi usa **Nomi o alias in comune**. Nell'editor il filtro si chiama **Solo nomi duplicati**. Se `inventory_current` è falso, aggiorna l'elenco prima di preparare una modifica o una rinomina di gruppo.

## 5. Report, anteprime, applicazione e ripristino

- **Report.** In **Attività** controlla risultato e data. Il prefisso può differire dal servizio, per esempio `inventory_*` per `refresh_inventory`. Un controllo mancante lascia l'esito sconosciuto. Uno zero nel report va interpretato solo se la verifica è stata eseguita.
- **Anteprima.** Esamina il piano, le voci escluse e la destinazione. L'anteprima dei file e il ripristino dal pannello sono simulazioni.
- **Report di esecuzione.** Conservalo per verificare le modifiche. Per ripristinare azioni supportate vedi `rollback_apply_report` nel gruppo 9. Per le singole operazioni della coda prepara una modifica inversa.
- **Riservatezza.** Report ed esportazioni possono contenere dati della casa e identificativi. Oscurali prima di condividere un estratto.

---

# Gruppo 1 — Diagnostica e collegamento

### `check_alexa_session` — Verifica il collegamento con Alexa

- **Classe:** LW · lettura Alexa · report.
- Controlla se ASM riesce a leggere l’account Amazon collegato. Se la sessione è scaduta, usa **Riconfigura** in ASM. Se Amazon limita le richieste, attendi prima di riprovare.

```yaml
service: alexa_surface_manager.check_alexa_session
```

### `audit_alexa_to_ha` — Confronta i dispositivi HA con Alexa

- **Classe:** LW · lettura Alexa · report.
- Confronta le stanze Alexa con le aree HA. Una differenza di nome può essere intenzionale. La scheda dedicata ai dispositivi HA filtra il produttore su `Home Assistant` ed esclude gli esterni. Il comando iniziale in **Casa** usa il confronto generale.
- **Campi.** `domains` (`[]`), `manufacturer` (`""`), `include_external` (`true`), `ignore_path`.

```yaml
service: alexa_surface_manager.audit_alexa_to_ha
data:
  include_external: true
```

### `build_attention_report` — Ordina le differenze da esaminare

- **Classe:** LW · dati locali · report.
- Ordina i problemi emersi dai report già salvati. Se il riepilogo è vuoto controlla la data e la disponibilità delle fonti. Per raccogliere nuovi dati usa `refresh_inventory` e `audit_alexa_to_ha`.

```yaml
service: alexa_surface_manager.build_attention_report
```

---

# Gruppo 2 — Inventario e ricerca dei dispositivi

### `refresh_inventory` — Leggi dispositivi e stanze

- **Classe:** LW · lettura Alexa · report.
- In **Casa → Leggi dispositivi e stanze**, ASM verifica il collegamento se necessario e salva dispositivi, gruppi e appartenenze. Il prefisso è `inventory`. Per verificare l'aggiunta di una luce cercala nella nuova lettura. Questa azione non chiede ad Amazon di cercare altri dispositivi.

```yaml
service: alexa_surface_manager.refresh_inventory
```

### `diff_inventory` — Confronta due inventari

- **Classe:** LW · dati locali · report.
- In **Attività → Scegli le versioni** seleziona due letture. Nella chiamata diretta indica entrambi i percorsi. In mancanza della coppia ASM cerca le due letture più recenti. Se ne trova una sola restituisce `skipped`. Il confronto non è avvenuto, anche se i conteggi sono zero.
- `groups_changed` conta le modifiche alla struttura. Le sole variazioni acceso/spento finiscono in `group_state_changes`. Cambiare l'ordine dei sottogruppi non conta come modifica.
- **Campi.** `before_path`, `after_path`.

```yaml
service: alexa_surface_manager.diff_inventory
data:
  before_path: inventory_prima.json
  after_path: inventory_dopo.json
```

### `build_post_discovery_drift` — Cosa è cambiato dopo la ricerca

- **Classe:** LW · dati locali · report.
- Rilegge gli ultimi report di `start_discovery` e `diff_inventory`. Dopo una ricerca reale aggiorna l'inventario e confronta le versioni prima di ricalcolare. Il servizio non avvia ricerche. Le sole variazioni di alimentazione dei gruppi non aumentano `drift_total`.

```yaml
service: alexa_surface_manager.build_post_discovery_drift
```

### `start_discovery` — Simula la ricerca con la skill AASKA

- **Classe:** **MUT** · anteprima predefinita · ricerca Amazon.
- Nel modulo di **Strumenti** inserisci l'ID della skill Smart Home. La simulazione non avvia la ricerca. Senza `skill_id` ASM restituisce `BLOCKED` con motivo `missing_skill_id`. Indica lo stadio `LIVE` o `DEVELOPMENT` della skill.
- Una richiesta inviata ad Amazon non si può annullare. Controlla se i dispositivi sono stati aggiunti con una nuova lettura e `diff_inventory`.
- **Campi.** `skill_id` (`""`), `skill_stage` (`LIVE`), `request_id`, `pams_partner_id`.
- **Esecuzione diretta.** `execute: true` e `confirm: true`.

```yaml
# Sostituisci il segnaposto con l'ID della skill.
service: alexa_surface_manager.start_discovery
data:
  skill_id: "<id_della_skill>"
  execute: false
```

### `build_rename_advisor` — Trova nomi simili e suggerisci alternative

- **Classe:** LW · lettura Alexa · report.
- Individua nomi simili, ripetitivi o tecnici. Verifica le proposte confrontando stanza e produttore. Per rinominare un dispositivo apri la scheda da **Casa** o **Dispositivi**. Per un gruppo usa **Stanze**.
- **Campi.** `manufacturer` (`""`), `include_external` (`false`).

```yaml
service: alexa_surface_manager.build_rename_advisor
```

---

# Gruppo 3 — Comandi vocali

### `run_voice_ready_check` — Analisi completa

- **Classe:** LW · lettura Alexa · report.
- Esegue 35 passaggi per controllare nomi, assegnazioni, esposizione e possibili destinatari dei comandi senza azionare dispositivi. Se mancano file facoltativi come `alexa.yaml` la copertura è parziale. Un file presente ma malformato produce un errore.
- `counts.completed` conta i passaggi terminati. Per distinguere successi, errori, passaggi saltati, blocchi e requisiti facoltativi mancanti leggi `ok`, `errors`, `skipped`, `blocked` e `optional_unavailable`. `legacy_counts` conserva il conteggio precedente per compatibilità.

```yaml
service: alexa_surface_manager.run_voice_ready_check
```

### `build_voice_ready_report` — Riepiloga i controlli sulla voce

- **Classe:** LW · dati locali · report.
- Riunisce le analisi già eseguite. Controlla l'età delle fonti e quali verifiche mancano. Un report generato correttamente può segnalare problemi critici. Per un'analisi aggiornata usa `run_voice_ready_check`.

```yaml
service: alexa_surface_manager.build_voice_ready_report
```

### `build_voice_command_report` — Simula una frase per stanza

- **Classe:** LW · lettura Alexa · report.
- Stima i destinatari per stanza e famiglia di comandi. I cinque valori iniziali di `commands` sono `lights_power`, `room_power`, `covers`, `color` e `color_temperature`. La lista vuota di `rooms` comprende tutte le stanze.
- La prova rapida in **Stanze → Simula** usa il catalogo salvato nel pannello. Questo servizio genera invece un report. Una previsione o uno stato sconosciuto non dimostrano un errore dell'Echo.
- **Campi.** `commands` (cinque comandi), `rooms` (`[]`), `include_external` (`true`).

```yaml
service: alexa_surface_manager.build_voice_command_report
```

### `build_voice_surface_report` — Controlla le funzioni esposte alla voce

- **Classe:** LW · lettura Alexa · report.
- Confronta le funzioni dichiarate dai dispositivi. Il filtro iniziale copre `light`, `switch`, `cover`, `climate`, `fan`, `lock`, `binary_sensor` e `sensor`. Per verificare l'interpretazione di una frase serve una prova con l'Echo.
- **Campi.** `domains` (domini vocali), `include_external` (`true`).

```yaml
service: alexa_surface_manager.build_voice_surface_report
```

---

# Gruppo 4 — Stanze e gruppi

### `list_rooms` — Leggi stanze e gruppi Alexa

- **Classe:** LW · lettura Alexa · report.
- Rilegge le stanze e i gruppi con i rispettivi membri. Dopo una modifica controlla le assegnazioni sia nella stanza iniziale sia nella destinazione.

```yaml
service: alexa_surface_manager.list_rooms
```

### `build_room_membership_editor` — Controlla i membri di questa stanza

- **Classe:** PX · lettura Alexa · piano o anteprima.
- Elenca membri e possibili modifiche di appartenenza. Dalla scheda di un dispositivo scegli **Modifica nome o stanza su Alexa** per preparare l'aggiunta, la rimozione o lo spostamento. Il report da solo non modifica la stanza.

```yaml
service: alexa_surface_manager.build_room_membership_editor
```

### `build_room_assignment_editor` — Proponi una stanza ai dispositivi

- **Classe:** PX · lettura Alexa · piano o anteprima.
- Propone una stanza ai dispositivi che ne sono privi in base alle aree HA. Controlla i nomi delle aree e la corrispondenza con i gruppi prima di intervenire.
- **Campi.** `domains` (domini delle stanze), `manufacturer` (`""`), `include_external` (`false`), `ignore_path`.

```yaml
service: alexa_surface_manager.build_room_assignment_editor
```

### `build_homeless_triage` — Distingui i dispositivi senza stanza

- **Classe:** LW · lettura Alexa · report.
- Distingue i dispositivi da assegnare da quelli che puoi lasciare senza stanza. Rivedi le esclusioni prima di correggere un oggetto esterno a Home Assistant.
- **Campi.** `include_external` (`true`), `ignore_path`.

```yaml
service: alexa_surface_manager.build_homeless_triage
```

### `build_room_sync_plan` — Proponi stanze Alexa dalle aree HA

- **Classe:** PX · lettura Alexa · piano o anteprima.
- Confronta le stanze Alexa con le aree HA e prepara le correzioni. La seconda voce dell'indice include anche i dispositivi esterni. Controlla che un'eventuale rimozione sia intenzionale. Il piano non cambia le assegnazioni.
- **Variante.** «Rivedi i dispositivi esterni nelle stanze» imposta `include_external: true`.
- **Campi.** `domains` (domini delle stanze), `manufacturer` (`""`), `include_external` (`false`), `include_empty_groups` (`false`), `ignore_path`.

```yaml
service: alexa_surface_manager.build_room_sync_plan
```

### `suggest_ha_areas_from_alexa` — Proponi aree HA dalle stanze Alexa

- **Classe:** PX · lettura Alexa · piano o anteprima.
- Propone aree HA partendo dalle stanze Alexa. Controlla che il nome corrisponda a una sola area. In caso di ambiguità verifica `room_name_map` e ricalcola. Se la proposta riguarda il dispositivo verifica anche le entità che ne ereditano l'area.
- **Campi.** `domains` (domini delle stanze), `manufacturer` (`Home Assistant`).

```yaml
service: alexa_surface_manager.suggest_ha_areas_from_alexa
```

### `sync_rooms_from_ha_areas` — Simula l’allineamento delle stanze Alexa

- **Classe:** **MUT** · anteprima predefinita · appartenenze Alexa.
- Ricalcola direttamente le appartenenze a partire dalle aree HA. Non esegue un piano salvato e non usa le esclusioni di `ignore.yaml`. Ometti `ignore_path`. Un valore non vuoto provoca HTTP 400 via REST anche in anteprima.
- Con `remove_wrong_groups` disattivato propone aggiunte. Controlla ogni riga prima di consentire anche le rimozioni. Stanze e nomi rimangono invariati. Verifica con `list_rooms` e prepara manualmente eventuali azioni inverse.
- **Campi.** `domains` (domini delle stanze), `manufacturer` (`Home Assistant`), `remove_wrong_groups` (`false`), `max_actions` (`50`), `ignore_path`.
- **Esecuzione diretta.** `execute: true` e `confirm: true`.

```yaml
# Dopo aver rivisto il report di build_room_sync_plan
service: alexa_surface_manager.sync_rooms_from_ha_areas
data:
  execute: false
```

### `apply_ha_area_suggestions` — Simula le nuove aree in HA

- **Classe:** **MUT** · anteprima predefinita · aree HA.
- Usa il report di `suggest_ha_areas_from_alexa`. Per impostazione iniziale seleziona solo `suggest_set_area`. Verifica se l'area verrà assegnata all'entità o al dispositivo. Su un dispositivo, le entità senza area propria ne ereditano l'area.
- Se i dati di partenza sono cambiati ricalcola la proposta. Dopo la modifica verifica l'area in HA e conserva il report di esecuzione per simulare `rollback_apply_report`.
- **Campi.** `plan_path`, `report_path`, `actions` (`["suggest_set_area"]`), `max_actions` (`50`).
- **Esecuzione diretta.** `execute: true` e `confirm: true`.

```yaml
# Dopo aver rivisto il report di suggest_ha_areas_from_alexa
service: alexa_surface_manager.apply_ha_area_suggestions
data:
  report_path: suggest_ha_areas_from_alexa_esempio.json
  execute: false
```

---

# Gruppo 5 — Esposizione ad Alexa

### `audit_alexa_yaml` — Verifica cosa HA espone ad Alexa

- **Classe:** LW · lettura Alexa · report.
- Confronta le voci del file di esposizione Alexa con HA e il catalogo. Cerca entità mancanti, impostazioni obsolete e differenze rispetto ai dispositivi aggiunti. Il risultato del controllo è in **Strumenti → Esposizione e YAML**.
- **Campi.** `yaml_path` (`alexa.yaml`).

```yaml
service: alexa_surface_manager.audit_alexa_yaml
data:
  yaml_path: alexa.yaml
```

### `build_yaml_editor` — Scegli cosa esporre o nascondere

- **Classe:** PX · dati locali · piano o anteprima.
- Legge `audit_alexa_yaml` e, se presente, il piano di `build_alexa_yaml_plan`. `report_path` o `plan_path` identificano il controllo. Usa `plan_report_path` per scegliere il piano separatamente.
- **Campi.** `plan_path`, `report_path`, `plan_report_path`.

```yaml
service: alexa_surface_manager.build_yaml_editor
```

### `build_alexa_yaml_plan` — Prepara le modifiche ad alexa.yaml

- **Classe:** PX · dati locali · piano o anteprima.
- Prepara le modifiche proposte a partire dal report di `audit_alexa_yaml`. Confronta le righe sicure con quelle da verificare prima di selezionare le modifiche.
- **Campi.** `plan_path`, `report_path`.

```yaml
service: alexa_surface_manager.build_alexa_yaml_plan
```

### `build_yaml_cleanup_plan` — Trova configurazioni obsolete

- **Classe:** PX · dati locali · piano o anteprima.
- Parte da `build_alexa_yaml_plan` e isola le voci obsolete. Un semplice report di `audit_alexa_yaml` viene rifiutato. Se ometti il percorso, ASM cerca il piano più recente.
- **Campi.** `plan_path`, `report_path`.

```yaml
service: alexa_surface_manager.build_yaml_cleanup_plan
```

### `build_semantic_yaml_plan` — Prepara l’esposizione delle luci composte

- **Classe:** PX · dati locali · piano o anteprima.
- Legge `build_semantic_device_model` e propone come esporre una luce composta evitando di presentare ad Alexa anche i singoli componenti. Controlla sempre che gli abbinamenti siano corretti.
- **Campi.** `plan_path`, `report_path`.

```yaml
service: alexa_surface_manager.build_semantic_yaml_plan
```

### `build_approved_yaml_plan` — Crea il piano con le sole voci scelte

- **Classe:** PX · dati locali · piano o anteprima.
- Seleziona almeno una proposta da `safe_actions` o `manual_review_actions`. Copia in `actions` il servizio e l'intero oggetto `data` originale con i parametri annidati. Senza percorso la fonte è l'ultimo `build_semantic_yaml_plan`.
- ASM rifiuta l'intera selezione se una voce è estranea, alterata, duplicata, ambigua o bloccata. **Prepara il piano di esposizione** salva una proposta. Sostituisci i dati d'esempio con quelli del tuo piano.
- **Campi.** `plan_path`, `report_path`, `approval_note` (`panel_selected_yaml_actions`), `actions`.

```yaml
service: alexa_surface_manager.build_approved_yaml_plan
data:
  actions:
    - service: yaml_add_include_entity
      data:
        entity_id: light.example
```

### `render_alexa_yaml` — Mostra il file di esposizione risultante

- **Classe:** PX · dati locali · piano o anteprima.
- Produce una rappresentazione del file a partire da `audit_alexa_yaml`. Per controllare le differenze di un piano selezionato simula `apply_alexa_yaml_plan` sul piano stesso.
- **Campi.** `report_path`.

```yaml
service: alexa_surface_manager.render_alexa_yaml
```

### `apply_alexa_yaml_plan` — Mostra le modifiche ad alexa.yaml

- **Classe:** **PX** · anteprima predefinita e unica modalità disponibile. Il nome storico resta per compatibilità.
- Se non scegli il percorso, usa il piano più recente tra `build_approved_yaml_plan` e `build_alexa_yaml_plan`. Se ometti `yaml_path` controlla la destinazione del piano. In assenza di destinazione ASM usa `alexa.yaml`.
- Con `actions` vuoto ASM usa `safe_actions`. Esamina le differenze in `unified_diff`, modifica manualmente solo le righe necessarie, controlla la configurazione in HA e ripeti `audit_alexa_yaml`. I numeri di riga si riferiscono al file letto al momento del confronto.
- **Campi.** `plan_path`, `report_path`, `expected_source_hash`, `yaml_path` (`""`), `actions` (`[]`), `max_actions` (`10`).
- **Compatibilità.** `execute: true` restituisce `BLOCKED`, anche con `confirm: true`. Non vengono scritti né il file né un backup.

```yaml
# Anteprima del piano selezionato
service: alexa_surface_manager.apply_alexa_yaml_plan
data:
  execute: false
  # expected_source_hash: "<sha256_del_piano_approvato>"
```

---

# Gruppo 6 — Esclusioni e regole dei dispositivi composti

### `validate_policy` — Verifica le regole

- **Classe:** LW · lettura Alexa · report.
- Confronta le esclusioni di `ignore.yaml` con il catalogo Alexa. Controlla se i nomi o gli identificativi delle regole corrispondono ancora ai dispositivi presenti.
- **Campi.** `ignore_path`.

```yaml
service: alexa_surface_manager.validate_policy
```

### `build_policy_editor` — Rivedi le esclusioni

- **Classe:** PX · lettura Alexa · piano o anteprima.
- Raccoglie le esclusioni con i suggerimenti per i dispositivi senza stanza. Usa `triage_report_path` per scegliere il report di `build_homeless_triage` oppure disattiva `include_suggestions` per escludere le proposte.
- **Campi.** `ignore_path`, `triage_report_path`, `include_suggestions` (`true`).

```yaml
service: alexa_surface_manager.build_policy_editor
```

### `render_policy` — Mostra il file delle regole risultante

- **Classe:** PX · dati locali · piano o anteprima.
- Mostra come risulterebbe il file delle esclusioni. Se includi suggerimenti controlla il report dei dispositivi senza stanza e verifica ogni voce prima di procedere.
- **Campi.** `ignore_path`, `triage_report_path`, `include_suggestions` (`true`).

```yaml
service: alexa_surface_manager.render_policy
```

### `build_approved_policy_plan` — Scegli le regole per il piano

- **Classe:** PX · dati locali · piano o anteprima.
- `entries` deve contenere almeno una coppia `key` e `value` corrispondente a una sola riga `suggested` del report di `build_policy_editor`. Senza percorso vale il report più recente. Percorsi discordanti in `plan_path` e `report_path` vengono rifiutati.
- Sostituisci i dati d'esempio con le tue proposte. ASM rifiuta selezioni vuote, duplicate, ambigue o estranee al report. **Prepara il piano delle regole** salva la selezione senza modificare il file.
- **Campi.** `ignore_path`, `plan_path`, `report_path`, `approval_note` (`panel_selected_policy_entries`), `entries`.

```yaml
service: alexa_surface_manager.build_approved_policy_plan
data:
  entries:
    - key: homeless_names
      value: Esempio Lampada
```

### `apply_policy` — Simula la scrittura delle regole

- **Classe:** **MUT** · anteprima predefinita · file delle esclusioni.
- Scegli una proposta di `render_policy` o `build_approved_policy_plan`. Se ometti il percorso, ASM prende il file più recente fra i due tipi. Controlla `recommended_expected_source_hash` e la destinazione prima di modificare `ignore.yaml`. Verifica con `validate_policy`. Per il recupero usa `backup_path`.
- **Campi.** `report_path`, `expected_source_hash`, `ignore_path`.
- **Esecuzione diretta.** `execute: true` e `confirm: true`.

```yaml
# Anteprima del piano selezionato
service: alexa_surface_manager.apply_policy
data:
  execute: false
  # expected_source_hash: "<sha256_del_piano_approvato>"
```

### `validate_semantic_policy` — Verifica le regole dei dispositivi composti

- **Classe:** LW · dati locali · report.
- Verifica `semantic_devices.yaml` nella cartella dati di ASM, compresi il formato delle voci e il campo facoltativo `ha_state_platform`. Correggi gli errori dell'intero file prima di usare il controller. La corrispondenza con la lampadina registrata viene controllata dal servizio di comando.
- **Campi.** `semantic_policy_path`.

```yaml
service: alexa_surface_manager.validate_semantic_policy
```

### `render_semantic_policy` — Mostra le regole dei dispositivi composti

- **Classe:** PX · dati locali · piano o anteprima.
- Usa il report di `build_semantic_device_model` per mostrare le regole dei dispositivi composti. Verifica le associazioni e il percorso prima di applicare il risultato.
- **Campi.** `report_path`.

```yaml
service: alexa_surface_manager.render_semantic_policy
```

### `apply_semantic_policy` — Simula le regole dei dispositivi composti

- **Classe:** **MUT** · anteprima predefinita · file delle regole dei dispositivi composti.
- Legge `render_semantic_policy` e può scrivere `semantic_devices.yaml`. Questo servizio non accetta `expected_source_hash`. Dopo l'esecuzione verifica con `validate_semantic_policy`. Se il file esisteva, recupera il contenuto precedente da `backup_path`.
- **Campi.** `report_path`, `semantic_policy_path`.
- **Esecuzione diretta.** `execute: true` e `confirm: true`.

```yaml
# Dopo aver rivisto il report di render_semantic_policy
service: alexa_surface_manager.apply_semantic_policy
data:
  report_path: render_semantic_policy_esempio.json
  execute: false
```

---

# Gruppo 7 — Compatibilità Alexa e luci composte

### `audit_complex_devices` — Trova dispositivi con più funzioni

- **Classe:** LW · lettura Alexa · report.
- Individua i dispositivi che presentano più funzioni ad Alexa. Controlla se più voci descrivono componenti dello stesso oggetto prima di proporre esclusioni.

```yaml
service: alexa_surface_manager.audit_complex_devices
```

### `build_semantic_device_model` — Mostra i componenti collegati

- **Classe:** LW · lettura Alexa · report.
- Collega inventario, configurazione, script, regole e pacchetti HA. Se ometti `package_paths` ASM cerca il pacchetto `packages/matter_shelly_master_lights.yaml`. Controlla le fonti mancanti prima di usare le associazioni proposte.
- **Campi.** `yaml_path` (`alexa.yaml`), `scripts_path` (`scripts.yaml`), `semantic_policy_path`, `package_paths` (`[]`).

```yaml
service: alexa_surface_manager.build_semantic_device_model
```

### `build_master_feature_wizard` — Controlla gli abbinamenti esistenti

- **Classe:** PX · dati locali · piano o anteprima.
- Rilegge `build_semantic_device_model` e controlla le luci composte esistenti. Per preparare un nuovo abbinamento apri **Dispositivi → Abbina relè e lampadina**.
- **Campi.** `report_path`.

```yaml
service: alexa_surface_manager.build_master_feature_wizard
```

### `build_master_feature_create_plan` — Prepara il codice per relè e lampadina

- **Classe:** PX · dati locali · piano o anteprima.
- Indica tre ID distinti per la luce virtuale, il relè di alimentazione e la lampadina. **Genera anteprima YAML** prepara il codice della luce, il collegamento dei componenti e l'esposizione ad Alexa. L'installazione dei tre frammenti resta manuale.
- **Scelta del controllo.** Usa `ha_state: true` per una lampadina fisica registrata in HA, inclusa Matter. Il piano registra la piattaforma in `ha_state_platform`. Se usi la precedente opzione `verified_matter`, lascia `ha_state` disabilitato. Entrambe leggono gli stati di Home Assistant.
- **Bianco regolabile.** L'esempio abilita luminosità e temperatura del bianco senza i comandi RGB. Una lista `supported_features` vuota attiva il rilevamento automatico. Controlla che le singole componenti non siano già esposte ad Alexa.
- **Limiti del bianco.** I nuovi modelli con verifica HA o Matter rileggono i limiti della lampadina a ogni regolazione. Se la luce supporta da 2700 a 5000 K, una richiesta di 6500 K diventa 5000 K. In assenza di due limiti validi, il modello lascia la richiesta al controllo del servizio. I valori predefiniti del cursore valgono solo per la visualizzazione.
- **Luce esistente.** L'aggiornamento di ASM conserva il vecchio YAML. Per adottare le nuove azioni, salva una copia e confronta l'anteprima con il modello installato. Mantieni gli identificativi della luce e aggiorna la regola esistente senza duplicarla.
- **Campi.** `name` (`""`), `master_entity` (`""`), `power_entity` (`""`), `feature_entity` (`""`), `area` (`""`), `supported_features` (`[]`), `verified_matter` (`false`), `ha_state` (`false`), `display_category` (`LIGHT`), `package_path` (`packages/matter_shelly_master_lights.yaml`), `yaml_path` (`alexa.yaml`), `semantic_policy_path`.

```yaml
service: alexa_surface_manager.build_master_feature_create_plan
data:
  name: "Luce di esempio"
  master_entity: "<id_luce_virtuale>"
  power_entity: "<id_rele>"
  feature_entity: "<id_luce_intelligente>"
  ha_state: true
  supported_features: [brightness, color_temperature]
```

### `build_native_discovery_preview` — Simula i dispositivi presentati ad Alexa

- **Classe:** LW · dati locali · report.
- Simula localmente come i dispositivi di `alexa.yaml` verrebbero presentati ad Alexa. **Strumenti → Compatibilità Alexa** mostra i controlli disponibili. Questa prova non pubblica dispositivi e non avvia la ricerca Amazon.
- **Campi.** `yaml_path` (`alexa.yaml`).

```yaml
service: alexa_surface_manager.build_native_discovery_preview
```

### `build_native_state_report_preview` — Simula gli stati riportati ad Alexa

- **Classe:** LW · dati locali · report.
- Legge `build_native_discovery_preview` e prepara una rappresentazione degli stati HA. Controlla quali proprietà sono disponibili prima di simulare un comando.
- **Campi.** `report_path`.

```yaml
service: alexa_surface_manager.build_native_state_report_preview
```

### `build_native_readiness_report` — Controlla quali funzioni sono implementate

- **Classe:** LW · dati locali · report.
- Usa `build_native_discovery_preview` per distinguere le funzioni implementate da quelle da completare. Il risultato riguarda la compatibilità simulata. Non certifica la risposta di un Echo.
- **Campi.** `report_path`.

```yaml
service: alexa_surface_manager.build_native_readiness_report
```

### `build_native_directive_plan` — Simula i comandi ricevuti da Alexa

- **Classe:** LW · dati locali · report.
- Usa `build_native_discovery_preview` per descrivere come verrebbero interpretati i comandi previsti. Nessuna azione viene inoltrata ai dispositivi.
- **Campi.** `report_path`.

```yaml
service: alexa_surface_manager.build_native_directive_plan
```

### `build_native_handler_fixtures` — Genera dati sintetici per i test

- **Classe:** LW · dati locali · report.
- Trasforma il report di `build_native_directive_plan` in casi di prova per i gestori dei comandi. I risultati possono includere riferimenti locali. Oscurali prima di condividere un esempio.
- **Campi.** `report_path`.

```yaml
service: alexa_surface_manager.build_native_handler_fixtures
```

### `build_native_dispatch_dry_run` — Simula il percorso di un comando

- **Classe:** LW · dati locali · report.
- Legge i casi di `build_native_handler_fixtures`. In `state_report_path` puoi indicare un report di `build_native_state_report_preview`. Un percorso errato interrompe la prova. Se lo ometti ASM usa l'ultimo report disponibile o valori segnaposto. Verifica quali comandi verrebbero gestiti.
- **Campi.** `report_path`, `state_report_path`.

```yaml
service: alexa_surface_manager.build_native_dispatch_dry_run
```

---

# Gruppo 8 — Report e storico

### `export_report` — Esporta l’ultimo confronto Alexa e HA in CSV

- **Classe:** LW · dati locali · report.
- Il pannello esporta il confronto Alexa e HA in CSV o Markdown. Nella chiamata diretta scegli il report per percorso o per prefisso e limita le sezioni da esportare. `format` accetta `csv`, `md` e `markdown`. Verifica il file prima di condividerlo.
- **Variante.** «Esporta l’ultimo confronto Alexa e HA in Markdown» genera la versione leggibile come testo formattato.
- **Campi.** `report_path`, `plan_path`, `report_prefix` (`audit_alexa_to_ha`), `format` (`csv`), `sections` (`[]`).

```yaml
service: alexa_surface_manager.export_report
data:
  report_path: report_example.json
  format: csv
```

### `prune_reports` — Mostra quali report verrebbero rimossi

- **Classe:** **MUT** · anteprima predefinita · eliminazione dei report.
- La cancellazione è limitata a `alexa_surface_manager/` e alle sue sottocartelle. Le altre cartelle dei report consentono solo l’anteprima.
- Per ogni prefisso conserva almeno `keep_latest` file e quelli entro gli ultimi `keep_days` giorni. Un file può essere rimosso solo oltre entrambi i limiti. Un elenco vuoto di `prefixes` comprende tutti i prefissi gestiti.
- Indica almeno un file da conservare e un numero di giorni non negativo. Controlla le righe dell'anteprima e salva a parte i report che servono per il recupero. L'eliminazione non è reversibile.
- **Campi.** `keep_latest` (`5`), `keep_days` (`14`), `prefixes` (`[]`).
- **Esecuzione diretta.** `execute: true` e `confirm: true`.

```yaml
# Mostra cosa verrebbe eliminato
service: alexa_surface_manager.prune_reports
data:
  keep_latest: 5
  execute: false
```

---

# Gruppo 9 — Correzioni, ripristino e modifiche dirette

### `build_repair_plan` — Prepara le correzioni

- **Classe:** PX · lettura Alexa · piano o anteprima.
- Prepara un piano ordinario a partire dalle differenze rilevate. Un cambio della stanza Alexa e un cambio dell'area HA per la stessa entità possono essere alternativi. Scegli quale sistema aggiornare.
- Per un piano dedicato usa `physical_changes` con una lista da una a dieci richieste esplicite. Il piano risultante scade dopo 15 minuti. Controlla tutte le operazioni prima di approvarlo.
- **Campi.** `physical_changes`, `domains` (domini delle stanze), `manufacturer` (`Home Assistant`), `include_snapshot` (`true`).

```yaml
service: alexa_surface_manager.build_repair_plan
```

### `apply_repair_plan` — Simula il piano di correzione

- **Classe:** **MUT** · anteprima predefinita · Alexa o HA.
- Per un piano ordinario seleziona `sections: [room_membership]` per Alexa o `sections: [ha_area_suggestions]` per HA. In caso di conflitto fra le due direzioni l'anteprima salta le proposte e l'esecuzione via REST restituisce HTTP 400 prima di scrivere, anche con `max_actions: 1`.
- Per le correzioni fisiche usa solo `sections: [physical_changes]` anche in anteprima. `max_actions` deve coprire tutto il piano. L'esecuzione richiede anche lo SHA-256 del piano approvato in `expected_source_hash`. Per i piani ordinari l'impronta è facoltativa.
- Verifica con `audit_alexa_to_ha` e `list_rooms`. Per le azioni reversibili simula `rollback_apply_report`. Le eliminazioni richiedono anche `allow_delete: true` e non sono reversibili.
- **Campi.** `expected_source_hash`, `plan_path`, `report_path`, `sections` (`[]`), `max_actions` (`50`), `allow_delete` (`false`).
- **Esecuzione diretta.** `execute: true` e `confirm: true`.

```yaml
# Anteprima di un piano dedicato già generato
service: alexa_surface_manager.apply_repair_plan
data:
  plan_path: piano_esempio.json
  sections: [physical_changes]
  execute: false
```

### `build_autofix_plan` — Trova correzioni raggruppabili

- **Classe:** PX · lettura Alexa · piano o anteprima.
- Legge un piano di `build_repair_plan` e l'inventario Alexa. Separa le azioni sicure, quelle da rivedere e quelle bloccate. L'opzione `include_delete_groups` consente di valutare anche eliminazioni di gruppi.
- **Campi.** `plan_path`, `report_path`, `include_delete_groups` (`false`).

```yaml
service: alexa_surface_manager.build_autofix_plan
```

### `apply_autofix_plan` — Simula le correzioni selezionate

- **Classe:** **MUT** · anteprima predefinita · Alexa.
- Usa il piano di `build_autofix_plan`. Per includere azioni che richiedono revisione imposta `include_manual_review` solo dopo averle controllate. L'eliminazione dei gruppi richiede anche `allow_delete_groups` ed è irreversibile. Verifica ogni esito con una nuova lettura.
- **Campi.** `plan_path`, `report_path`, `include_manual_review` (`false`), `allow_delete_groups` (`false`), `max_actions` (`50`).
- **Esecuzione diretta.** `execute: true` e `confirm: true`.

```yaml
# Dopo aver rivisto il report di build_autofix_plan
service: alexa_surface_manager.apply_autofix_plan
data:
  plan_path: build_autofix_plan_esempio.json
  execute: false
```

### `rollback_apply_report` — Simula il ripristino da un report

- **Classe:** **MUT** · anteprima predefinita · Alexa o HA.
- In **Attività → Vai allo storico** scegli un report eseguito di `apply_repair_plan` o `apply_ha_area_suggestions` con operazioni recuperabili. **Simula il ripristino** mostra le azioni inverse per il file scelto. Cambiando report ripeti la simulazione.
- Nella chiamata diretta indica il report di esecuzione. Senza percorso ASM cerca l'ultimo `apply_repair_plan`. Sono ammesse solo operazioni riuscite con `EXECUTED`, `ok: true` e un'azione inversa supportata. Il ripristino non ricrea voci eliminate.
- Per un'area verifica entità o dispositivo, area precedente ed eventuale ereditarietà. Se le assegnazioni sono cambiate, ASM salta la riga. Dopo l'esecuzione controlla il risultato. Per le modifiche dirette della coda prepara un'operazione inversa.
- **Campi.** `plan_path`, `report_path`, `sections` (`[]`), `max_actions` (`50`).
- **Esecuzione diretta.** `execute: true` senza il campo `confirm`.

```yaml
# Anteprima del ripristino di un'area
service: alexa_surface_manager.rollback_apply_report
data:
  report_path: apply_ha_area_suggestions_esempio.json
  sections: [ha_area_suggestions]
  execute: false
```

### `rename_endpoint` — Rinomina su Alexa

- **Classe:** **MUT** · anteprima predefinita · Alexa.
- Dalla scheda scegli **Modifica nome o stanza su Alexa**. Nella chiamata diretta indica `new_name` e almeno un selettore fra `endpoint_id`, `entity_id` e `name`. Usa `expected_current_name` per verificare il nome atteso. Dopo l'invio rileggi il catalogo. Per tornare indietro ripeti la rinomina con il nome precedente.
- **Campi.** `endpoint_id`, `entity_id`, `name`, `manufacturer`, `allow_multiple` (`false`), `new_name`, `expected_current_name`.
- **Esecuzione diretta.** `execute: true` senza il campo `confirm`.

```yaml
# Solo anteprima
service: alexa_surface_manager.rename_endpoint
data:
  entity_id: light.example
  new_name: Nome Esempio
  execute: false
```

### `rename_group` — Rinomina il gruppo su Alexa

- **Classe:** **MUT** · anteprima predefinita · Alexa.
- Apri **Stanze → Rinomina un gruppo Alexa**. Indica `group_id` o `group_name` e il nuovo nome in `new_name`. Puoi controllare quello corrente con `expected_current_name`. Rileggi le stanze e verifica il gruppo. Per annullare, prepara la rinomina inversa.
- **Campi.** `group_id`, `group_name`, `new_name`, `expected_current_name`.
- **Esecuzione diretta.** `execute: true` senza il campo `confirm`.

```yaml
# Solo anteprima
service: alexa_surface_manager.rename_group
data:
  group_name: group_example
  new_name: Stanza Esempio
  execute: false
```

### `delete_endpoint` — Eliminazione dal catalogo Alexa

- **Classe:** **MUT** · anteprima predefinita · Alexa.
- Solo servizio HA. Scegli il dispositivo con `endpoint_id`, `entity_id` o `name`. Verifica produttore e corrispondenze. In anteprima `expected_current_name` è facoltativo. Per eseguire deve coincidere con il nome attuale esatto di ciascun dispositivo selezionato. L'eliminazione dal catalogo è irreversibile in ASM.
- **Campi.** `endpoint_id`, `entity_id`, `name`, `manufacturer`, `allow_multiple` (`false`), `expected_current_name`.
- **Esecuzione diretta.** `execute: true` e `confirm: true`.

```yaml
# ELIMINAZIONE IRREVERSIBILE. Esempio commentato per la sola anteprima.
# service: alexa_surface_manager.delete_endpoint
# data:
#   entity_id: light.example
#   expected_current_name: Esempio Lampada
#   execute: false
#   confirm: false
```

### `delete_group` — Eliminazione di una stanza Alexa

- **Classe:** **MUT** · anteprima predefinita · Alexa.
- Il pannello consente la sola anteprima se un piano propone l'eliminazione. Seleziona un solo gruppo con `group_id` o `group_name`. Il gruppo deve essere vuoto, senza membri né sottogruppi. Per eseguire serve anche `expected_current_name` con il nome esatto. Non esiste un ripristino automatico.
- **Campi.** `group_id`, `group_name`, `expected_current_name`.
- **Esecuzione diretta.** `execute: true` e `confirm: true`.

```yaml
# ELIMINAZIONE IRREVERSIBILE. Esempio commentato per la sola anteprima.
# service: alexa_surface_manager.delete_group
# data:
#   group_name: group_example
#   expected_current_name: group_example
#   execute: false
#   confirm: false
```

### `add_endpoint_to_group` — Aggiungi alla stanza mantenendo le altre

- **Classe:** **MUT** · anteprima predefinita · Alexa.
- Dalla scheda scegli **Modifica nome o stanza su Alexa**. Indica la stanza con `group_id` o `group_name` e il dispositivo con `endpoint_id`, `entity_id` o `name`. L'aggiunta conserva le altre appartenenze. Verifica con `list_rooms`. Per annullare togli il membro dalla stessa stanza.
- **Campi.** `endpoint_id`, `entity_id`, `name`, `manufacturer`, `allow_multiple` (`false`), `group_id`, `group_name`.
- **Esecuzione diretta.** `execute: true` senza il campo `confirm`.

```yaml
# Solo anteprima
service: alexa_surface_manager.add_endpoint_to_group
data:
  group_name: group_example
  entity_id: light.example
  execute: false
```

### `remove_endpoint_from_group` — Togli solo da questa stanza

- **Classe:** **MUT** · anteprima predefinita · Alexa.
- Seleziona gruppo e dispositivo come per l'aggiunta. Rimuovi solo l'appartenenza scelta. Il dispositivo resta nel catalogo Alexa. Per uno spostamento verifica prima l'aggiunta nella nuova stanza. Controlla con `list_rooms`. Per annullare aggiungi di nuovo il membro.
- **Campi.** `endpoint_id`, `entity_id`, `name`, `manufacturer`, `allow_multiple` (`false`), `group_id`, `group_name`.
- **Esecuzione diretta.** `execute: true` senza il campo `confirm`.

```yaml
# Solo anteprima
service: alexa_surface_manager.remove_endpoint_from_group
data:
  group_name: group_example
  entity_id: light.example
  execute: false
```

### `control_master_light` — Controllo verificato della luce composta

- **Funzione.** Gestisce una luce con alimentazione separata tramite le azioni e gli stati di Home Assistant. Il servizio è riservato ai modelli delle luci composte.
- **Classe:** **MUT** · comandi HA · nessun file · evento `alexa_surface_manager_master_control` con esito.
- **Campi obbligatori.** `master_entity`, `power_entity`, `feature_entity`, `operation` (`turn_on` oppure `turn_off`).
- **Prerequisiti anche in anteprima.** Dichiara un solo abbinamento tra luce master, relè e lampadina in `alexa_surface_manager/semantic_devices.yaml`. Senza `ha_state_platform` serve una lampadina Matter. Se presente, l’integrazione indicata deve coincidere con quella della lampadina registrata. Gruppi e template sono esclusi.
- **Parametri per `turn_on`.** Puoi indicare `brightness` (1-255) e al massimo uno tra `color_temp_kelvin`, `hs_color` e `rgb_color`. Per `turn_off` ometti tutti e quattro i parametri.
- **Capacità della lampadina.** Le funzioni richieste devono figurare nella regola. Quando HA indica le modalità supportate, il controller rifiuta quelle incompatibili anche in anteprima. Una chiamata diretta deve rispettare i limiti in kelvin dichiarati dalla lampadina. Oltre il margine di arrotondamento, ASM restituisce `temperature_out_of_range`. Solo l'azione `set_temperature` dei nuovi modelli HA e Matter adatta la richiesta prima dell'invio.
- **Esecuzione diretta.** Anteprima per impostazione predefinita. Esecuzione solo con `execute: true` e `confirm: true`. Non accetta `output_dir`, percorsi, nodo o endpoint.
- **Alimentazione.** In entrambe le modalità uno stato del relè assente, stimato o ripristinato blocca l'accensione con `power_unavailable`. Con un abbinamento valido resta possibile chiedere lo spegnimento. Se il relè non lo conferma, verifica la lampada sul posto.
- **Accensione tramite HA.** Dopo l’accensione del relè ASM attende un nuovo stato della lampadina fino a 120 secondi per Matter, inclusa una breve stabilizzazione, o 25 secondi negli altri casi (`readiness_timeout`). Accetta una nuova stima e scarta gli stati ripristinati.
- **Conferma del comando.** ASM attende fino a 6 secondi la conferma di tutte le regolazioni. Solo se una lampadina Matter appena rialimentata non invia alcun aggiornamento, ASM attende per il tempo residuo dei 120 secondi iniziali senza ripetere il comando. Dal primo aggiornamento tardivo attende fino a 6 secondi perché i valori si stabilizzino. Se manca la conferma, segnala `ha_feedback_timeout`. Il relè può restare acceso.
- **Verifica dal pannello.** In **Dispositivi → Stato delle luci composte**, premi **Aggiorna stato**. La lettura non esegue il servizio. A relè spento, un valore «accesa» rimane solo come ultimo stato noto. Al ritorno della corrente serve un nuovo riscontro. Il pannello distingue le stime dagli stati comunicati e conserva in memoria l'ultimo riscontro osservato fino alla riconfigurazione o al riavvio.
- **Colore Matter.** ASM usa solo le azioni e gli stati di HA. Se la lampadina supporta HS e XY, per passare dal bianco a un colore saturo ASM può inviare un unico comando XY equivalente.
- **Verifica.** La conferma di HA non garantisce il colore visibile. Un nuovo comando valido di spegnimento annulla l’accensione in attesa. ASM non riprova automaticamente.
- **Esiti.** L’evento distingue `preview`, `on`, `off`, `superseded` (richiesta superata da una più recente), `power_only_off` e `failed`. Se la lampadina è irraggiungibile ma il relè risulta spento dopo il comando, `power_only_off` segnala con un avviso che è stato verificato solo il taglio dell’alimentazione. La verifica si basa sugli stati riferiti dai dispositivi.
- **Compatibilità Matter.** Per le vecchie regole il registro HA deve identificare una lampadina Matter. Confronta la regola e le entità se il controller rifiuta l’abbinamento.

---

# Matrice di sicurezza (16 servizi MUT e un’anteprima storica)

| Servizio | Bersaglio | Anteprima | execute | confirm | EXECUTE pannello | hash | backup auto | rollback | Irreversibile |
|---|---|---|---|---|---|---|---|---|---|
| `control_master_light` | **HA** (coppia relè/lampadina dichiarata) | sì | sì | **sì** | assente | no | non applicabile | comando inverso esplicito | no |
| `start_discovery` | Alexa (Amazon) | sì | sì | **sì** | — | no | no | **no** | **sì** (Amazon) |
| `sync_rooms_from_ha_areas` | Alexa (appartenenza ADD/REMOVE) | sì | sì | **sì** | — | no | no | ripristino manuale | no |
| `apply_ha_area_suggestions` | **HA** (area entità o dispositivo) | sì | sì | **sì** | — | no | no | `rollback_apply_report` | no |
| `apply_alexa_yaml_plan` | confronto manuale | sì | bloccato | nessun effetto | — | **opzionale** | no | modifica manuale | no |
| `apply_policy` | file `ignore.yaml` | sì | sì | **sì** | — | **opzionale** | se esiste | manuale dal backup | no |
| `apply_semantic_policy` | file `semantic_devices.yaml` | sì | sì | **sì** | — | **no** | se esiste | manuale dal backup | no |
| `apply_repair_plan` | Alexa o HA | sì | sì | **sì** | — | vedi nota | secondo l'azione | solo azioni reversibili | eliminazioni |
| `apply_autofix_plan` | Alexa (gruppi eliminabili se `allow_delete_groups`) | sì | sì | **sì** | — | no | no | `rollback_apply_report` (reversibili) | solo eliminazioni |
| `rollback_apply_report` | Alexa/HA (azioni inverse) | sì | sì | **no** | forzato dry-run | no | no | n/a (è il ripristino) | non ricrea voci eliminate |
| `rename_endpoint` | Alexa (nome) | sì | sì | **no** | `EXECUTE` | no | no | azione inversa | no |
| `rename_group` | Alexa (nome) | sì | sì | **no** | `EXECUTE` | no | no | azione inversa | no |
| `add_endpoint_to_group` | Alexa (appartenenza) | sì | sì | **no** | `EXECUTE` | no | no | azione inversa (remove) | no |
| `remove_endpoint_from_group` | Alexa (appartenenza) | sì | sì | **no** | `EXECUTE` | no | no | azione inversa (add) | no |
| `delete_group` | Alexa (gruppo vuoto, nome attuale esatto richiesto) | sì | sì | **sì** | — | no | no | **no** | **sì (da ASM)** |
| `delete_endpoint` | Alexa (richiede il nome attuale esatto per eliminare il dispositivo) | sì | sì | **sì** | — | no | no | **no** | **sì (da ASM)** |
| `prune_reports` | file di report | sì | sì | **sì** | — | no | no | **no** | **sì** |

**Nota sull'impronta.** `expected_source_hash` è facoltativo per `apply_policy`, `apply_alexa_yaml_plan` e i piani ordinari di `apply_repair_plan`. Per le correzioni fisiche specifica `sections: [physical_changes]` anche in anteprima. L'esecuzione richiede l'impronta. Un'impronta errata produce HTTP 400 via REST.

**File protetti.** `apply_semantic_policy` non accetta l’impronta. I due servizi che salvano le regole di ASM conservano una copia univoca dei byte originali prima di sostituire un file esistente. Per il ripristino manuale usa `backup_path`.

**Aree e stanze.** `rollback_apply_report` può ripristinare l'area di un'entità o di un dispositivo dal report eseguito di `apply_ha_area_suggestions`. Verifica e approva prima l'anteprima. Per eseguire usa una chiamata diretta con `execute: true`, senza `confirm`. La sincronizzazione delle stanze modifica le appartenenze Alexa e richiede un recupero manuale.

---

*Per procedure operative, casi pratici e flussi di lavoro vedi [docs/MANUALE_UTENTE_IT.md](MANUALE_UTENTE_IT.md). Contratto e ciclo di vita in [docs/INSTALLATION_CONTRACT.md](INSTALLATION_CONTRACT.md). Migrazione storica in [MIGRATION.md](../MIGRATION.md).*
