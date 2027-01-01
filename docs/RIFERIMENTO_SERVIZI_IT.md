# Riferimento dei servizi — Alexa Surface Manager

> **Versione 0.2.0.** Le prove Marketplace su Core 2026.12.2 riguardano la **0.2.0-beta.1**. Al rilascio della stabile restano da verificare installazione e aggiornamento. Dalla 0.1.0 o dalla beta segui la [guida alla migrazione](../MIGRATION.md) con le pre-release disattivate. Per l’installazione manuale scarica `alexa_surface_manager-0.2.0.zip` e `SHA256SUMS.txt` dalla [pagina della versione stabile 0.2.0](https://github.com/zampix1/alexa-surface-manager/releases/tag/0.2.0).

> Per iniziare consulta il [manuale utente](MANUALE_UTENTE_IT.md) e i [requisiti di installazione](INSTALLATION_CONTRACT.md). La [matrice dei comandi](MATRICE_COMANDI_IT.md) indica dove trovare ogni funzione. Le [prove del pannello](VERIFICA_PANNELLO_IT.md) descrivono le verifiche effettuate.

---

## 1. Come leggere il riferimento

**Primo utilizzo.** Apri Alexa Surface Manager (ASM) dalla barra laterale di Home Assistant (HA) come amministratore. Con **Solo locale** puoi consultare i report salvati. Per leggere Alexa, collega Amazon in ASM e scegli **Casa → Leggi dispositivi e stanze**. Verifica che il catalogo sia quello atteso, poi scegli **Confronta con Home Assistant**.

**Dal pannello.** Cerca il titolo o il servizio in **Strumenti → Indice completo**. Le 61 voci coprono 59 servizi. Il piano stanze e l’esportazione hanno due varianti ciascuno. `control_master_light` è riservato ai modelli delle luci composte.

**Da HA.** In **Strumenti per sviluppatori → Azioni**, passa alla modalità YAML. Sostituisci i nomi, i percorsi e gli identificativi di esempio. Le 59 chiamate lasciano disattivata l’esecuzione delle modifiche.

- **Campi.** I moduli HA mostrano 253 campi. Le schede indicano tra parentesi i valori predefiniti e riportano anche i campi di compatibilità delle chiamate dirette.
- **Domini delle stanze.** Il filtro iniziale di `domains` per stanze e correzioni comprende `light`, `switch`, `cover` e `climate`. Un elenco vuoto per il confronto generale con HA include tutti i domini.
- **Cartella dei report.** Tutti i servizi tranne `control_master_light` accettano `output_dir`. Vale per la singola chiamata, anche per cercare i report recenti. La cartella predefinita è `alexa_surface_manager/` sotto la configurazione di HA. Sono escluse `www/` e le sue sottocartelle.
- **Sorgenti.** Indica il percorso del file JSON a partire dalla cartella di configurazione di HA, includendo quella dei report. Se sono ammessi sia `report_path` sia `plan_path`, usane uno solo. Per le modifiche indica il file verificato.

## 2. Quale effetto ha una chiamata

| Classe | N. | Effetto |
|---|---|---|
| **RO** | **0** | Lettura senza creazione di file |
| **LW** | **25** | Raccoglie dati o legge risultati e salva un report locale |
| **PX** | **19** | Prepara un piano o un'anteprima senza applicare le proposte |
| **MUT** | **16** | Può cambiare Alexa, HA o regole di ASM oppure eliminare report |
| **Totale** | **60** | |

Una verifica in «sola lettura» può salvare un report. Le schede «lettura Alexa» richiedono un account collegato. Quelle con «dati locali» possono richiedere report prodotti in precedenza.

## 3. Prima di eseguire una modifica

- **Chiamata diretta.** Tutti i servizi MUT partono con `execute: false`. Controlla prima l’anteprima. La chiamata diretta salta la coda del pannello. Per rinominare, aggiungere o togliere un membro e per `rollback_apply_report` basta `execute: true`. Gli altri servizi MUT richiedono anche `confirm: true`.
- **Impronta.** Dove previsto, indica in `expected_source_hash` lo SHA-256 del report sorgente verificato. È obbligatorio per eseguire `physical_changes`. In caso di discordanza l’API REST di HA risponde con HTTP 400 prima della modifica.
- **Dalla 0.1.0.** Conserva la voce ASM e usa **Riconfigura** per collegare Amazon separatamente da Alexa Media Player. Sospendi le automazioni di modifica finché non hai verificato le regole e rigenerato i piani. Le modifiche ad `alexa.yaml` e `configuration.yaml` ora sono manuali.
- **Regole.** ASM usa `alexa_surface_manager/ignore.yaml` e `alexa_surface_manager/semantic_devices.yaml` anche se cambi `output_dir`. Ometti `ignore_path` e `semantic_policy_path`. Se prima usavi un’altra cartella, confronta e copia a mano le regole necessarie. Conferma la verifica in **Configura** per salvare le regole e comandare le luci composte.

## 4. Autorizzazioni e conferma

Il pannello e le chiamate associate a un utente HA richiedono un amministratore attivo. ASM accetta le automazioni con contesto interno di HA senza utente e rifiuta le richieste prive di contesto. Limita l’accesso alla modifica di script e automazioni.

**Dal pannello.** In **Casa** o **Dispositivi**, apri la scheda e scegli **Modifica nome o stanza su Alexa**. Per un gruppo usa **Stanze → Rinomina un gruppo Alexa**. Ometti `device_change` nelle chiamate dirette. È un parametro del pannello.

**Coda.** Puoi confermare solo `rename_endpoint`, `rename_group`, `add_endpoint_to_group` e `remove_endpoint_from_group`. Il piano corrente vale al massimo 24 ore. Verifica l’anteprima monouso, valida cinque minuti per lo stesso utente, browser, account, piano e destinatario. Digita `EXECUTE` e controlla il riepilogo prima di confermare. Se annulli, conservi la bozza.

**Modifiche simultanee.** Per ogni istanza HA, ASM accetta una sola chiamata amministrativa con `execute: true` alla volta. Se un'altra modifica è in corso, la seconda chiamata riceve `write_in_progress` (HTTP 409 nel pannello). Le letture restano disponibili. Il controller delle luci gestisce separatamente ogni coppia relè e lampadina.

**Risposta interrotta.** In **Attività → Vedi ultimo esito** scegli **Ricontrolla il dispositivo** se disponibile. Altrimenti aggiorna il catalogo in **Casa**. Se il risultato è già quello atteso, fermati.

**Spostamento.** Il pannello aggiunge il dispositivo alla destinazione, verifica entrambe le stanze e solo dopo lo rimuove dalla stanza iniziale. Se l’invio si interrompe, usa **Rileggi le stanze**. Se compare in entrambe, prepara solo la rimozione necessaria.

**Selezione.** In **Dispositivi** usa **Nomi o alias in comune**. Confronta produttore, stanza ed entità HA. Un ID HA esatto ha precedenza su nomi e alias. I filtri lavorano sull’elenco già caricato.

**Collegamento a Home Assistant.** «Entità non trovata» indica che questa installazione non riconosce il riferimento di Alexa. «Entità non disponibile» indica un’entità nota senza uno stato disponibile. Controlla in HA prima di proporre modifiche.

## 5. Come verificare l’esito e tornare indietro

- **Report.** In **Attività** controlla data e risultato. Dopo una ricarica di ASM i vecchi report restano nello storico. Aggiorna il catalogo prima di agire. L’evento HA `alexa_surface_manager_report` indica in `path` dove trovare il nuovo file.
- **Risultato.** `DRY_RUN` indica una simulazione. Per `BLOCKED` o `SKIPPED` leggi `reason`. Nei piani con più operazioni controlla ogni riga di `results` e i conteggi di errori e azioni saltate. Dopo l’esecuzione rileggi la destinazione.
- **Report di esecuzione.** Conservalo per verificare le modifiche. Per ripristinare azioni supportate vedi `rollback_apply_report` nel gruppo 9. Per le singole operazioni della coda prepara una modifica inversa.
- **Riservatezza.** Report ed esportazioni possono contenere dati della casa e identificativi. Oscurali prima di condividere un estratto.

---

# Gruppo 1 — Diagnostica e collegamento

### `check_alexa_session` — Verifica il collegamento con Alexa

- **Classe:** LW · lettura Alexa · report.
- Controlla `ok` nel report. ASM verifica che Amazon restituisca un elenco valido anche se la risposta HTTP è 200. Se l’accesso è scaduto, usa **Riconfigura** e ripeti il controllo. Se Amazon limita le richieste (HTTP 429), attendi.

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
- In **Casa → Leggi dispositivi e stanze**, ASM verifica l’accesso se serve e salva dispositivi, gruppi e appartenenze in un report con prefisso `inventory`. Dopo un errore il vecchio elenco rimane storico. Per verificare un’aggiunta, cerca il dispositivo nella nuova lettura. Per pubblicare nuovi dispositivi usa il tuo collegamento Smart Home. La lettura non avvia la ricerca di Alexa.
- **Cataloghi estesi.** Il pannello richiede a `panel-data` blocchi di 250 righe al massimo per elenco con `inventory_page` a partire da zero, `file` e `revision`. Prima delle modifiche verifica revisione, identità mascherate e appartenenze.
- **Ricerca locale.** La lista guidata mostra fino a 10 risultati per pagina. Nell’editor trovi fino a 50 risultati e il filtro **Solo nomi duplicati**. Un ID HA esatto ha precedenza su nomi e alias.

```yaml
service: alexa_surface_manager.refresh_inventory
```

### `diff_inventory` — Confronta due inventari

- **Classe:** LW · dati locali · report.
- In **Attività → Scegli le versioni** seleziona due letture. Nella chiamata diretta indica entrambi i percorsi. Se ne manca anche uno, ASM usa le due letture più recenti. Con meno di due letture l’esito è `skipped` e i conteggi a zero indicano un confronto saltato.
- `groups_changed` conta le modifiche alla struttura. Le sole variazioni acceso/spento finiscono in `group_state_changes`. Cambiare l'ordine dei sottogruppi non conta come modifica.
- **Campi.** `before_path`, `after_path`.

```yaml
service: alexa_surface_manager.diff_inventory
data:
  before_path: alexa_surface_manager/inventory_prima.json
  after_path: alexa_surface_manager/inventory_dopo.json
```

### `build_post_discovery_drift` — Cosa è cambiato dopo la ricerca

- **Classe:** LW · dati locali · report.
- Rilegge gli ultimi report di `start_discovery` e `diff_inventory`. Dopo una ricerca reale aggiorna l'inventario e confronta le versioni prima di ricalcolare. Il servizio non avvia ricerche. Le sole variazioni di alimentazione dei gruppi non aumentano `drift_total`.

```yaml
service: alexa_surface_manager.build_post_discovery_drift
```

### `start_discovery` — Simula la ricerca con la skill AASKA

- **Classe:** **MUT** · anteprima predefinita · ricerca Amazon.
- Nel modulo di **Strumenti** inserisci l’ID della skill Smart Home e scegli `LIVE` o `DEVELOPMENT`. Senza `skill_id` ASM restituisce `BLOCKED` con motivo `missing_skill_id`. In simulazione `DRY_RUN` con `ok: false` è previsto. Non parte alcuna richiesta ad Amazon.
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
- **In Casa.** Durante l’analisi il pannello blocca i doppi clic e le nuove letture. Se vedi **Analisi della sessione precedente**, rileggi dispositivi e stanze con l’account attuale.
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
# Controlla questa simulazione anche se hai già esaminato il piano.
service: alexa_surface_manager.sync_rooms_from_ha_areas
data:
  execute: false
```

### `apply_ha_area_suggestions` — Simula le nuove aree in HA

- **Classe:** **MUT** · anteprima predefinita · aree HA.
- Legge `suggest_ha_areas_from_alexa`. `suggest_set_area` copre le assegnazioni mancanti. Aggiungi `mismatch` in `actions` solo per rivedere anche le aree discordanti. Con `assignment_target` impostato su `device`, le entità senza area propria ereditano quella del dispositivo.
- Se la proposta risulta superata o ambigua, ricontrolla le corrispondenze e ricalcola. Verifica l’area in HA e conserva il report di esecuzione per simulare `rollback_apply_report`.
- **Campi.** `plan_path`, `report_path`, `actions` (`["suggest_set_area"]`), `max_actions` (`50`).
- **Esecuzione diretta.** `execute: true` e `confirm: true`.

```yaml
# Dopo aver rivisto il report di suggest_ha_areas_from_alexa
service: alexa_surface_manager.apply_ha_area_suggestions
data:
  report_path: alexa_surface_manager/suggest_ha_areas_from_alexa_esempio.json
  execute: false
```

---

# Gruppo 5 — Esposizione ad Alexa

### `audit_alexa_yaml` — Verifica cosa HA espone ad Alexa

- **Classe:** LW · lettura Alexa · report.
- Richiede il collegamento Amazon e un file YAML di esposizione leggibile. Se il file si trova altrove, indica il percorso in `yaml_path`. Controlla entità mancanti e impostazioni obsolete in **Strumenti → Esposizione e YAML**.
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
- Parte dal report di `audit_alexa_yaml`. Controlla sia `safe_actions` sia `manual_review_actions`. Per vedere l’effetto sul file, passa il piano a `apply_alexa_yaml_plan`.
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
- Con `actions` vuoto ASM usa `safe_actions`. `would_change` indica se il testo cambierebbe. Esamina `unified_diff`, salva una copia e modifica a mano le righe necessarie. Se il file cambia nel frattempo, ripeti il confronto. Controlla la configurazione in HA e ripeti `audit_alexa_yaml`.
- **Campi.** `plan_path`, `report_path`, `expected_source_hash`, `yaml_path` (`""`), `actions` (`[]`), `max_actions` (`10`).
- **Compatibilità.** `execute: true` restituisce `BLOCKED`, anche con `confirm: true`. Non vengono scritti né il file né un backup.

```yaml
# Sostituisci il percorso con quello del piano verificato.
service: alexa_surface_manager.apply_alexa_yaml_plan
data:
  report_path: alexa_surface_manager/build_approved_yaml_plan_esempio.json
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
- Ricostruisce le esclusioni e, per impostazione predefinita, include i suggerimenti da `build_homeless_triage`. Controlla gli avvisi sulle fonti. Per scegliere solo alcune voci usa `build_approved_policy_plan`.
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
- Senza percorso ASM sceglie il report più recente tra `render_policy` e `build_approved_policy_plan`. Controlla `unified_diff` e copia `recommended_expected_source_hash` dall’anteprima. Una proposta incompleta blocca la scrittura. Dopo la modifica verifica `ignore.yaml` con `validate_policy`.
- **Campi.** `report_path`, `expected_source_hash`, `ignore_path`.
- **Esecuzione diretta.** `execute: true` e `confirm: true`.

```yaml
# Sostituisci il percorso con quello del piano verificato.
service: alexa_surface_manager.apply_policy
data:
  report_path: alexa_surface_manager/build_approved_policy_plan_esempio.json
  execute: false
  # expected_source_hash: "<sha256_del_piano_approvato>"
```

### `validate_semantic_policy` — Verifica le regole dei dispositivi composti

- **Classe:** LW · dati locali · report.
- Verifica formato e abbinamenti in `alexa_surface_manager/semantic_devices.yaml`, compreso il campo facoltativo `ha_state_platform`. Correggi gli errori dell’intero file. Il servizio di comando controlla anche la corrispondenza con la lampadina registrata.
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
- Legge `render_semantic_policy`. Controlla il percorso e `unified_diff` perché il servizio sostituisce l’intero `semantic_devices.yaml` e non accetta `expected_source_hash`. Le proposte incomplete sono bloccate. Dopo l’esecuzione usa `validate_semantic_policy`.
- **Campi.** `report_path`, `semantic_policy_path`.
- **Esecuzione diretta.** `execute: true` e `confirm: true`.

```yaml
# Dopo aver rivisto il report di render_semantic_policy
service: alexa_surface_manager.apply_semantic_policy
data:
  report_path: alexa_surface_manager/render_semantic_policy_esempio.json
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
- Richiede l’inventario Alexa e il file di esposizione indicato in `yaml_path`. Se ometti `package_paths` ASM cerca `packages/matter_shelly_master_lights.yaml`. Controlla `missing_optional_files` e gli errori di lettura prima di usare le associazioni proposte.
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
- Usa tre ID distinti. La luce virtuale e la lampadina appartengono al dominio `light`, il relè a `switch` o `light`. **Genera anteprima YAML** prepara il codice della luce, il collegamento dei componenti e l’esposizione ad Alexa. Installa i tre frammenti a mano.
- **Scelta del controllo.** Usa `ha_state: true` per una lampadina fisica registrata in HA, inclusa Matter. Il piano registra la piattaforma in `ha_state_platform`. Se usi la precedente opzione `verified_matter`, lascia `ha_state` disabilitato. Entrambe leggono gli stati di Home Assistant.
- **Bianco regolabile.** L'esempio abilita luminosità e temperatura del bianco senza i comandi RGB. Una lista `supported_features` vuota attiva il rilevamento automatico. Controlla che le singole componenti non siano già esposte ad Alexa.
- **Limiti del bianco.** I nuovi modelli con verifica HA o Matter rileggono i limiti della lampadina a ogni regolazione. Se la luce supporta da 2700 a 5000 K, una richiesta di 6500 K diventa 5000 K. In assenza di due limiti validi, il modello lascia la richiesta al controllo del servizio. I valori predefiniti del cursore valgono solo per la visualizzazione.
- **Luce esistente.** L’aggiornamento conserva il vecchio YAML. I nuovi modelli con verifica evitano di mostrare la luminosità massima quando il dato manca. Confronta l’anteprima con una copia del modello installato. Mantieni gli identificativi e aggiorna la regola senza duplicarla.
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
- Il pannello esporta il confronto Alexa e HA. Nella chiamata diretta scegli il report per percorso o prefisso e limita le sezioni da esportare. `format` accetta `csv`, `md` e `markdown`. Nel report JSON di esito, `export_path` indica il file prodotto. Verificalo prima di condividerlo.
- **Variante.** «Esporta l’ultimo confronto Alexa e HA in Markdown» genera la versione leggibile come testo formattato.
- **Campi.** `report_path`, `plan_path`, `report_prefix` (`audit_alexa_to_ha`), `format` (`csv`), `sections` (`[]`).

```yaml
service: alexa_surface_manager.export_report
data:
  report_path: alexa_surface_manager/audit_alexa_to_ha_esempio.json
  format: csv
```

### `prune_reports` — Mostra quali report verrebbero rimossi

- **Classe:** **MUT** · anteprima predefinita · eliminazione dei report.
- Considera i report JSON riconosciuti nella sola cartella scelta, senza scendere nelle sottocartelle. I CSV e i file Markdown restano al loro posto. Puoi eliminare report in `alexa_surface_manager/` o in una sua sottocartella. Nelle altre cartelle private è ammessa solo l’anteprima.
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

- **Classe:** PX · lettura Alexa per il piano ordinario · piano o anteprima.
- Il piano ordinario confronta Alexa e HA. Per la stessa entità puoi dover scegliere se cambiare la stanza Alexa o l’area HA.
- Con `physical_changes`, indica da una a dieci richieste distinte. `ensure_floor` e `set_device_area` riguardano HA, `create_alexa_group` richiede Alexa. `remove_room_mapping` mostra solo una modifica manuale per configurazioni esclusivamente YAML. `adopt_ha_entity` è stato rimosso. Rigenera i vecchi piani.
- **Campi.** `physical_changes`, `domains` (domini delle stanze), `manufacturer` (`Home Assistant`), `include_snapshot` (`true`).

```yaml
service: alexa_surface_manager.build_repair_plan
```

### `apply_repair_plan` — Simula il piano di correzione

- **Classe:** **MUT** · anteprima predefinita · Alexa o HA.
- **Piano ordinario.** Senza `sections` ASM considera tutte le sezioni. Scegli `room_membership` per le stanze Alexa o `ha_area_suggestions` per le aree HA. In caso di conflitto tra le due direzioni l’anteprima salta le proposte e l’esecuzione via REST restituisce HTTP 400 anche con `max_actions: 1`. Le eliminazioni richiedono anche `allow_delete: true` e sono irreversibili.
- **Piano dedicato.** Entro 15 minuti usa solo `sections: [physical_changes]` anche in anteprima. `max_actions` deve coprire l’intero piano. Copia `source_report.sha256` dall’anteprima in `expected_source_hash` per eseguire. Una voce `remove_room_mapping` blocca l’esecuzione dell’intero piano.
- **Verifica.** Con `PARTIAL` controlla le operazioni già riuscite e quelle saltate. ASM si ferma al primo esito incerto del piano dedicato, senza riprovare né annullare i passaggi precedenti.
- **Campi.** `expected_source_hash`, `plan_path`, `report_path`, `sections` (`[]`), `max_actions` (`50`), `allow_delete` (`false`).
- **Esecuzione diretta.** `execute: true` e `confirm: true`.

```yaml
# Anteprima di un piano dedicato già generato
service: alexa_surface_manager.apply_repair_plan
data:
  plan_path: alexa_surface_manager/build_repair_plan_esempio.json
  sections: [physical_changes]
  execute: false
```

### `build_autofix_plan` — Trova correzioni raggruppabili

- **Classe:** PX · lettura Alexa · piano o anteprima.
- Legge un piano ordinario di `build_repair_plan` e l’inventario Alexa. Separa le proposte in `safe_actions`, `manual_review_actions` e `blocked_actions`. Le correzioni in conflitto restano bloccate. Con `include_delete_groups: true` propone anche i gruppi vuoti da esaminare.
- **Campi.** `plan_path`, `report_path`, `include_delete_groups` (`false`).

```yaml
service: alexa_surface_manager.build_autofix_plan
```

### `apply_autofix_plan` — Simula le correzioni selezionate

- **Classe:** **MUT** · anteprima predefinita · Alexa o aree delle entità HA.
- Parte da `safe_actions` di `build_autofix_plan`. `include_manual_review: true` aggiunge tutte le proposte da rivedere. Controlla nome, stanza e area di ogni destinatario. Per eliminare i gruppi vuoti proposti serve anche `allow_delete_groups: true`. L’eliminazione è irreversibile.
- Verifica ogni riga di `results`. Per le aree HA conserva l’assegnazione iniziale. Il report può mancare dei dati necessari a `rollback_apply_report`.
- **Campi.** `plan_path`, `report_path`, `include_manual_review` (`false`), `allow_delete_groups` (`false`), `max_actions` (`50`).
- **Esecuzione diretta.** `execute: true` e `confirm: true`.

```yaml
# Dopo aver rivisto il report di build_autofix_plan
service: alexa_surface_manager.apply_autofix_plan
data:
  plan_path: alexa_surface_manager/build_autofix_plan_esempio.json
  execute: false
```

### `rollback_apply_report` — Simula il ripristino da un report

- **Classe:** **MUT** · anteprima predefinita · Alexa o HA.
- In **Attività → Vai allo storico** scegli un report eseguito di `apply_repair_plan` o `apply_ha_area_suggestions` con operazioni recuperabili. **Simula il ripristino** mostra le azioni inverse per il file scelto. Cambiando report ripeti la simulazione.
- Nella chiamata diretta indica il report di esecuzione, anche per verificare le azioni recuperabili di `apply_autofix_plan`. Senza percorso ASM cerca l’ultimo `apply_repair_plan`. Servono `EXECUTED`, `ok: true` e un’azione inversa supportata. Sono esclusi `physical_changes` e le eliminazioni.
- Per un'area verifica entità o dispositivo, area precedente ed eventuale ereditarietà. Se le assegnazioni sono cambiate, ASM salta la riga. Dopo l'esecuzione controlla il risultato. Per le modifiche dirette della coda prepara un'operazione inversa.
- **Campi.** `plan_path`, `report_path`, `sections` (`[]`), `max_actions` (`50`).
- **Esecuzione diretta.** `execute: true` senza il campo `confirm`.

```yaml
# Anteprima del ripristino di un'area
service: alexa_surface_manager.rollback_apply_report
data:
  report_path: alexa_surface_manager/apply_ha_area_suggestions_esempio.json
  sections: [ha_area_suggestions]
  execute: false
```

### `rename_endpoint` — Rinomina su Alexa

- **Classe:** **MUT** · anteprima predefinita · Alexa.
- Indica `new_name` e almeno un selettore fra `endpoint_id`, `entity_id` e `name`. Il nome può corrispondere anche a un alias. Lascia `allow_multiple: false` per fermarti in caso di omonimia. `expected_current_name` verifica il nome attuale esatto. Rileggi il catalogo dopo l’invio. Per annullare ripristina il nome precedente.
- **Campi.** `endpoint_id`, `entity_id`, `name`, `manufacturer`, `allow_multiple` (`false`), `new_name`, `expected_current_name`.
- **Esecuzione diretta.** `execute: true` senza il campo `confirm`.

```yaml
# Solo anteprima
service: alexa_surface_manager.rename_endpoint
data:
  entity_id: light.example
  expected_current_name: Esempio Lampada
  new_name: Nome Esempio
  execute: false
```

### `rename_group` — Rinomina il gruppo su Alexa

- **Classe:** **MUT** · anteprima predefinita · Alexa.
- Apri **Stanze → Rinomina un gruppo Alexa**. Seleziona un solo gruppo con `group_id` o `group_name`. Scegli un `new_name` libero e controlla il nome corrente con `expected_current_name`. Rileggi le stanze. Per annullare, prepara la rinomina inversa.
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
- Il pannello consente la sola anteprima se un piano propone l’eliminazione. Seleziona un solo gruppo con `group_id` o `group_name`. In presenza di membri o sottogruppi ASM segnala `SKIPPED` con motivo `group_not_empty`. Per eseguire serve anche `expected_current_name` con il nome esatto. L’eliminazione è irreversibile.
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
- Indica una sola stanza con `group_id` o `group_name` e il dispositivo con `endpoint_id`, `entity_id` o `name`. Gli identificativi mascherati dei report non sono selettori. `allow_multiple: true` può estendere la modifica a più dispositivi. Le altre stanze restano invariate. Verifica con `list_rooms`.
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
- **Prerequisiti anche in anteprima.** Le tre entità devono esistere in HA, essere distinte e avere un unico abbinamento in `alexa_surface_manager/semantic_devices.yaml`. La lampadina deve essere abilitata e registrata nella piattaforma `ha_state_platform` indicata. Se la regola omette la piattaforma, serve una lampadina Matter. Sono esclusi gruppi e luci create da modelli.
- **Parametri per `turn_on`.** Puoi indicare `brightness` (intero 1-255) e al massimo uno tra `color_temp_kelvin` (intero positivo), `hs_color` (tonalità 0-360 e saturazione 0-100) e `rgb_color` (tre interi 0-255). Per `turn_off` ometti tutti e quattro i parametri.
- **Capacità della lampadina.** Le funzioni richieste devono figurare nella regola. Quando HA indica le modalità supportate, il controller rifiuta quelle incompatibili anche in anteprima. Una chiamata diretta deve rispettare i limiti in kelvin dichiarati dalla lampadina. Oltre il margine di arrotondamento, ASM restituisce `temperature_out_of_range`. Solo l'azione `set_temperature` dei nuovi modelli HA e Matter adatta la richiesta prima dell'invio.
- **Esecuzione diretta.** Anteprima per impostazione predefinita. Esecuzione solo con `execute: true` e `confirm: true`. Non accetta `output_dir`, percorsi, nodo o endpoint.
- **Alimentazione.** L’anteprima verifica abbinamento e parametri. Solo all’esecuzione di `turn_on` ASM verifica anche lo stato del relè. Uno stato sconosciuto, stimato o ripristinato blocca l’accensione con `power_unavailable`. Con un abbinamento valido puoi chiedere lo spegnimento.
- **Accensione tramite HA.** Dopo l’accensione del relè ASM attende un nuovo stato della lampadina fino a 120 secondi per Matter, inclusa una breve stabilizzazione, o 25 secondi negli altri casi (`readiness_timeout`). Accetta una nuova stima e scarta gli stati ripristinati.
- **Conferma del comando.** A lampadina connessa ASM attende fino a 6 secondi per verificare le regolazioni. Per il primo aggiornamento dopo la riconnessione Matter può usare il tempo residuo dei 120 secondi iniziali. Dal primo aggiornamento concede fino a 6 secondi per stabilizzare i valori. In caso di `ha_feedback_timeout` il relè può restare acceso. Controlla la lampada prima di riprovare.
- **Verifica dal pannello.** In **Dispositivi → Stato delle luci composte**, premi **Aggiorna stato**. La lettura non esegue il servizio. A relè spento, un valore «accesa» rimane solo come ultimo stato noto. Al ritorno della corrente serve un nuovo riscontro. Il pannello distingue le stime dagli stati comunicati e conserva in memoria l'ultimo riscontro osservato fino alla riconfigurazione o al riavvio.
- **Colore Matter.** ASM usa solo le azioni e gli stati di HA. Se la lampadina supporta HS e XY, per passare dal bianco a un colore saturo ASM può inviare un unico comando XY equivalente.
- **Verifica.** La conferma di HA non garantisce il colore visibile. Un nuovo comando valido di spegnimento annulla l’accensione in attesa. ASM non riprova automaticamente.
- **Esiti.** L’evento distingue `preview`, `on`, `off`, `superseded` (richiesta superata da una più recente), `power_only_off` e `failed`. Se la lampadina è irraggiungibile ma il relè risulta spento dopo il comando, `power_only_off` segnala con un avviso che è stato verificato solo il taglio dell’alimentazione. La verifica si basa sugli stati riferiti dai dispositivi.

---

# Matrice di sicurezza (16 servizi MUT e un confronto manuale)

| Servizio | Destinazione | Anteprima | execute | confirm | EXECUTE pannello | SHA-256 | Backup | Ripristino | Irreversibile |
|---|---|---|---|---|---|---|---|---|---|
| `control_master_light` | **HA** (coppia relè/lampadina dichiarata) | sì | sì | **sì** | assente | no | non applicabile | comando inverso esplicito | no |
| `start_discovery` | Alexa (Amazon) | sì | sì | **sì** | — | no | no | **no** | **sì** (Amazon) |
| `sync_rooms_from_ha_areas` | Stanze Alexa | sì | sì | **sì** | — | no | no | manuale | no |
| `apply_ha_area_suggestions` | **HA** (area entità o dispositivo) | sì | sì | **sì** | — | no | no | `rollback_apply_report` | no |
| `apply_alexa_yaml_plan` | confronto manuale | sì | bloccato | nessun effetto | — | **opzionale** | no | modifica manuale | no |
| `apply_policy` | file `ignore.yaml` | sì | sì | **sì** | — | **opzionale** | se esiste | manuale dal backup | no |
| `apply_semantic_policy` | file `semantic_devices.yaml` | sì | sì | **sì** | — | **no** | se esiste | manuale dal backup | no |
| `apply_repair_plan` | Alexa o HA | sì | sì | **sì** | — | vedi nota | no | solo azioni reversibili del piano ordinario | eliminazioni |
| `apply_autofix_plan` | Alexa o area di un’entità HA | sì | sì | **sì** | — | no | no | `rollback_apply_report` se supportato | eliminazioni |
| `rollback_apply_report` | Alexa o HA | sì | sì | **no** | solo prova | no | no | è già il ripristino | non ricrea voci eliminate |
| `rename_endpoint` | Alexa (nome) | sì | sì | **no** | `EXECUTE` | no | no | azione inversa | no |
| `rename_group` | Alexa (nome) | sì | sì | **no** | `EXECUTE` | no | no | azione inversa | no |
| `add_endpoint_to_group` | Alexa (appartenenza) | sì | sì | **no** | `EXECUTE` | no | no | azione inversa (remove) | no |
| `remove_endpoint_from_group` | Alexa (appartenenza) | sì | sì | **no** | `EXECUTE` | no | no | azione inversa (add) | no |
| `delete_group` | Alexa (gruppo vuoto, nome attuale esatto richiesto) | sì | sì | **sì** | — | no | no | **no** | **sì (da ASM)** |
| `delete_endpoint` | Alexa (richiede il nome attuale esatto per eliminare il dispositivo) | sì | sì | **sì** | — | no | no | **no** | **sì (da ASM)** |
| `prune_reports` | file di report | sì | sì | **sì** | — | no | no | **no** | **sì** |

**Nota sull'impronta.** `expected_source_hash` è facoltativo per `apply_policy`, `apply_alexa_yaml_plan` e i piani ordinari di `apply_repair_plan`. Per le correzioni fisiche specifica `sections: [physical_changes]` anche in anteprima. L'esecuzione richiede l'impronta. Un'impronta errata produce HTTP 400 via REST.

**File protetti.** Per le regole ASM, `changed: true` indica una differenza anche in anteprima. Controlla `status` e `counts.applied`. `NO_CHANGE` indica che i contenuti coincidono. Prima di sostituire un file esistente ASM ne conserva una copia. Per il ripristino manuale usa `backup_path`.

**Aree e stanze.** `rollback_apply_report` può ripristinare l'area di un'entità o di un dispositivo dal report eseguito di `apply_ha_area_suggestions`. Verifica e approva prima l'anteprima. Per eseguire usa una chiamata diretta con `execute: true`, senza `confirm`. La sincronizzazione delle stanze modifica le appartenenze Alexa e richiede un recupero manuale.

---

*Consulta il [manuale utente](MANUALE_UTENTE_IT.md) per i casi pratici, i [requisiti](INSTALLATION_CONTRACT.md) per l’installazione e la [guida alla migrazione](../MIGRATION.md) per aggiornare dalla 0.1.0 o dalla 0.2.0-beta.1.*
