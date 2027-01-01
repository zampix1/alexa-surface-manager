"""AlexaSurfaceManager panel JavaScript bundle."""

PANEL_JS = r"""    const MASTER_DETAIL_LIMIT = 5;
    const QUEUE_STORAGE_KEY = "alexaSurfaceManager.actionQueue.v1";
    const QUEUE_RESULT_STORAGE_KEY = "alexaSurfaceManager.actionQueueResult.v1";
    const QUEUE_SENDING_KEY = "alexaSurfaceManager.sending.v1";
    const state = {
      data: null,
      rows: [],
      insightRows: [],
      syncRows: [],
      planRows: [],
      applyRows: [],
      historyRows: [],
      inventoryHistory: [],
      selectedActions: new Map(),
      queueFocused: false,
      heldSelections: [],
      lastQueueResult: null,
      view: "dashboard",
      mode: "panoramica",
      filter: "problems",
      insightFilter: "needs_action",
      syncFilter: "needs_action",
      planFilter: "manual_review_actions",
      resolveExpanded: {},
      resolveFocusedKey: "",
      planGroupExpanded: {},
      toolSearch: "",
      toolCategory: "all",
      toolRisk: "all",
      toolGroupOpen: {},
      advExpanded: {},
      historyExpanded: false,
      historyPage: 0,
      metricsTechOpen: false,
      guidedSelection: "",
      guidedSearch: "",
      guidedShowAll: false,
      guidedPreview: null
    };
    const viewTabs = [
      ["dashboard", "Stato"],
      ["actions", "Applica"],
      ["rooms", "Stanze"],
      ["yaml", "Voce/YAML"],
      ["native", "Compatibilità Alexa"],
      ["tools", "Strumenti"],
      ["inventory", "Inventario"],
      ["history", "Storico"],
      ["all", "Tutto"]
    ];
    const viewModes = [
      ["panoramica", "Panoramica", ["dashboard"]],
      ["risolvi", "Risolvi", ["actions", "rooms", "yaml", "native"]],
      ["avanzati", "Strumenti avanzati", ["tools", "inventory", "history", "all"]]
    ];
    function modeOfView(view) {
      for (const m of viewModes) { if (m[2].includes(view)) return m[0]; }
      return "panoramica";
    }
    function defaultViewForMode(mode) {
      const found = viewModes.find(m => m[0] === mode);
      return found ? found[2][0] : "dashboard";
    }
    const sections = [
      ["problems", "Problemi"],
      ["ha_area_mismatches", "Non allineati"],
      ["ha_area_missing", "Senza area"],
      ["ha_entity_missing", "Entità mancante"],
      ["external_endpoints_in_rooms", "Esterni"],
      ["homeless_endpoints", "Senza stanza"],
      ["ignored_homeless_endpoints", "Ignorati"],
      ["empty_groups", "Gruppi vuoti"],
      ["meta_groups", "Meta gruppi"],
      ["all", "Tutto"]
    ];
    const sectionNames = {
      ha_area_mismatches: "Non allineati",
      ha_area_missing: "Senza area",
      ha_entity_missing: "Entità mancante",
      external_endpoints_in_rooms: "Esterni",
      unknown_members: "Sconosciuti",
      homeless_endpoints: "Senza stanza",
      ignored_homeless_endpoints: "Senza stanza (ignorato)",
      empty_groups: "Gruppo vuoto",
      meta_groups: "Meta gruppo"
    };
    const insightFilters = [
      ["needs_action", "Da guardare"],
      ["attention", "Prossime azioni"],
      ["diff", "Modifiche rilevate"],
      ["post_discovery", "Differenze rilevate"],
      ["rooms", "Stanze"],
      ["voice_ready", "Stato comandi vocali"],
      ["complex", "Dispositivi composti"],
      ["semantic_policy", "Regole dei dispositivi composti"],
      ["semantic", "Collegamenti tra dispositivi"],
      ["master_wizard", "Abbinamenti da controllare"],
      ["master_create", "Piani per luci composte"],
      ["native", "Compatibilità Alexa"],
      ["color", "Colore e temperatura del bianco"],
      ["yaml", "YAML"],
      ["voice", "Comandi vocali"],
      ["voice_command_checks", "Frasi da verificare"],
      ["session", "Verifica sessione Alexa"],
      ["homeless", "Senza stanza"],
      ["rename", "Rinomina"],
      ["all", "Tutto"]
    ];
    const syncFilters = [
      ["needs_action", "Da guardare"],
      ["ha_to_alexa", "Da Home Assistant ad Alexa"],
      ["alexa_to_ha", "Da Alexa a Home Assistant"],
      ["planned", "Operazioni"],
      ["ok", "OK"],
      ["skipped", "Saltate"],
      ["all", "Tutto"]
    ];
    const planFilters = [
      ["all", "Tutto"],
      ["safe_actions", "Proposte automatiche"],
      ["manual_review_actions", "Da verificare"],
      ["blocked_actions", "Bloccate"],
      ["build_room_sync_plan", "Allinea stanze"],
      ["build_room_membership_editor", "Dispositivi nella stanza"],
      ["build_room_assignment_editor", "Assegna stanze"],
      ["audit_complex_devices", "Dispositivi complessi"],
      ["build_homeless_triage", "Senza stanza"],
      ["build_rename_advisor", "Rinomina"],
      ["build_voice_command_report", "Comandi vocali"],
      ["build_semantic_device_model", "Dispositivi composti"],
      ["build_master_feature_wizard", "Funzione principale"],
      ["build_master_feature_create_plan", "Crea funzione principale"],
      ["build_policy_editor", "Regole di esclusione"],
      ["build_alexa_yaml_plan", "Dispositivi esposti"],
      ["build_yaml_editor", "Modifica esposizione"],
      ["build_yaml_cleanup_plan", "Pulizia esposizione"],
      ["build_semantic_yaml_plan", "Esposizione composti"],
      ["build_approved_yaml_plan", "Esposizione approvata"],
      ["build_autofix_plan", "Correzioni proposte"]
    ];
    const planNames = {
      build_room_sync_plan: "Allinea stanze",
      build_room_membership_editor: "Dispositivi nella stanza",
      build_room_assignment_editor: "Assegna stanze",
      audit_complex_devices: "Dispositivi complessi",
      build_homeless_triage: "Senza stanza",
      build_rename_advisor: "Rinomina",
      build_voice_command_report: "Comandi vocali",
      build_semantic_device_model: "Dispositivi composti",
      build_master_feature_wizard: "Funzione principale",
      build_master_feature_create_plan: "Crea funzione principale",
      build_policy_editor: "Regole di esclusione",
      build_alexa_yaml_plan: "Dispositivi esposti",
      build_yaml_editor: "Modifica esposizione",
      build_yaml_cleanup_plan: "Pulizia esposizione",
      build_semantic_yaml_plan: "Esposizione composti",
      build_approved_yaml_plan: "Esposizione approvata",
      build_autofix_plan: "Correzioni proposte"
    };
    const bucketNames = {
      safe_actions: "Proposte automatiche",
      manual_review_actions: "Da verificare",
      blocked_actions: "Bloccata"
    };
    const dryRunServices = new Set([
      "rename_endpoint",
      "rename_group",
      "add_endpoint_to_group",
      "remove_endpoint_from_group",
      "delete_group",
      "build_approved_policy_plan",
      "apply_alexa_yaml_plan",
      "apply_ha_area_suggestions"
    ]);
    const policyPlanServices = new Set([
      "policy_add_ignore_entry"
    ]);
    const yamlPlanServices = new Set([
      "yaml_add_entity_config",
      "yaml_add_exclude_entity",
      "yaml_add_include_entity",
      "yaml_remove_entity_config",
      "yaml_remove_include_entity"
    ]);
    const executableServices = new Set([
      "rename_endpoint",
      "rename_group",
      "add_endpoint_to_group",
      "remove_endpoint_from_group"
    ]);
    const applyReportSpecs = [
      ["apply_repair_plan", "Applica piano di correzione"],
      ["apply_policy", "Applica regole"],
      ["apply_alexa_yaml_plan", "Anteprima esposizione"],
      ["apply_semantic_policy", "Applica regole composti"],
      ["apply_autofix_plan", "Applica correzioni"],
      ["apply_ha_area_suggestions", "Applica stanze in HA"],
      ["rollback_apply_report", "Ripristina modifiche"]
    ];
    const RESOLVE_GROUP_LIMIT = 5;
    const resolveGroupDefs = [
      {key: "voice", title: "Comandi vocali", copy: "Frasi teoriche da verificare ed esiti delle analisi. Nessun comando viene inviato ai dispositivi."},
      {key: "rooms", title: "Stanze e dispositivi", copy: "Dispositivi non assegnati, associati alla stanza sbagliata o non allineati con Home Assistant."},
      {key: "exposure", title: "Dispositivi esposti ad Alexa", copy: "Differenze tra i dispositivi configurati in Home Assistant e quelli disponibili in Alexa."},
      {key: "advanced", title: "Configurazione avanzata", copy: "Interventi che richiedono una verifica tecnica o una modifica esplicita della configurazione."}
    ];
    const resolveGroupReports = {
      voice: ["build_voice_command_report", "build_post_discovery_drift", "run_voice_ready_check", "check_alexa_session"],
      rooms: ["audit_alexa_to_ha"],
      exposure: ["audit_alexa_yaml", "build_yaml_editor"],
      advanced: ["build_repair_plan", "build_autofix_plan", "build_alexa_yaml_plan"]
    };
    const serviceActionNames = {
      audit_alexa_to_ha: "Esegui una verifica completa",
      build_homeless_triage: "Analizza i dispositivi senza stanza",
      build_room_membership_editor: "Rivedi i dispositivi nella stanza",
      build_room_assignment_editor: "Assegna i dispositivi alle stanze",
      build_room_sync_plan: "Prepara l'allineamento delle stanze",
      sync_rooms_from_ha_areas: "Allinea le stanze con Home Assistant",
      suggest_ha_areas_from_alexa: "Suggerisci le aree per Home Assistant",
      apply_ha_area_suggestions: "Aggiorna le stanze in Home Assistant",
      add_endpoint_to_group: "Aggiungi il dispositivo alla stanza",
      remove_endpoint_from_group: "Togli il dispositivo dalla stanza",
      rename_endpoint: "Rinomina il dispositivo Alexa",
      rename_group: "Rinomina il gruppo Alexa",
      delete_endpoint: "Rimuovi il dispositivo da Alexa",
      delete_group: "Rimuovi la stanza Alexa",
      start_discovery: "Prepara una ricerca Alexa",
      manual_append_package_yaml: "Aggiungi manualmente la configurazione suggerita",
      yaml_remove_include_entity: "Rimuovi una configurazione non più valida",
      yaml_add_include_entity: "Esponi il dispositivo ad Alexa",
      yaml_add_exclude_entity: "Nascondi il dispositivo ad Alexa",
      yaml_add_entity_config: "Aggiungi la configurazione del dispositivo",
      yaml_remove_entity_config: "Rimuovi la configurazione del dispositivo",
      build_alexa_yaml_plan: "Prepara il piano di esposizione",
      build_yaml_editor: "Prepara le modifiche all'esposizione",
      build_yaml_cleanup_plan: "Prepara la pulizia dell'esposizione",
      build_semantic_yaml_plan: "Prepara l'esposizione dei dispositivi composti",
      build_approved_yaml_plan: "Approva il piano di esposizione",
      apply_alexa_yaml_plan: "Mostra le righe da modificare",
      render_alexa_yaml: "Mostra l'anteprima della configurazione",
      build_repair_plan: "Prepara un piano di correzione",
      apply_repair_plan: "Applica il piano di correzione",
      build_autofix_plan: "Prepara le correzioni automatiche",
      apply_autofix_plan: "Applica le correzioni selezionate",
      build_approved_policy_plan: "Prepara le regole approvate",
      apply_policy: "Applica le regole",
      apply_semantic_policy: "Applica le regole dei dispositivi composti",
      policy_add_ignore_entry: "Ignora il dispositivo nelle verifiche",
      build_master_feature_wizard: "Rivedi le luci composte",
      build_master_feature_create_plan: "Prepara il codice per una luce composta",
      rollback_apply_report: "Simula il ripristino da un report",
      run_voice_ready_check: "Analisi completa · 35 passaggi",
      build_voice_ready_report: "Prepara lo stato dei comandi vocali",
      build_voice_command_report: "Simula i comandi vocali per stanza",
      build_post_discovery_drift: "Ricalcola l’esito della ricerca dai report",
      check_alexa_session: "Verifica la sessione Alexa",
      refresh_inventory: "Aggiorna l'elenco dispositivi"
    };
    const statusDisplayNames = {
      critical: "Critico",
      error: "Non riuscita",
      failed: "Non riuscita",
      warning: "Avviso",
      warn: "Avviso",
      review: "Da verificare",
      manual_review_actions: "Da verificare",
      needs_edit: "Da modificare",
      blocked: "Bloccata",
      blocked_actions: "Bloccata",
      ready: "Pronta",
      ok: "OK",
      pass: "OK",
      safe: "Sicura",
      safe_actions: "Sicura",
      low: "Sicura",
      high: "Rischio alto",
      skipped: "Saltata",
      optional_unavailable: "Funzione facoltativa non disponibile",
      partial: "Esito parziale",
      no_change: "Nessuna variazione",
      ignored: "Ignorata",
      ignored_homeless: "Ignorato",
      applied: "Applicata",
      executed: "Applicata",
      dry_run: "Anteprima",
      "dry-run": "Anteprima",
      add: "Da aggiungere",
      planned: "Pianificata",
      homeless: "Senza stanza",
      homeless_endpoints: "Senza stanza",
      area_mismatch: "Stanza non allineata",
      ha_area_mismatches: "Stanza non allineata",
      mismatch: "Non allineato",
      ha_area_missing: "Senza area",
      ha_entity_missing: "Entità mancante",
      alexa_endpoint_missing: "Assente in Alexa",
      entity_config_missing: "Configurazione mancante",
      entity_config_orphans: "Configurazione orfana",
      config_orphan: "Configurazione orfana",
      missing_ha_entity: "Entità mancante",
      empty_group: "Stanza vuota",
      empty_groups: "Stanza vuota",
      duplicate_group: "Stanza duplicata",
      conflict_wrong_groups: "Stanza da correggere",
      yaml_warning: "Avviso di configurazione",
      yaml_editor: "Da modificare",
      yaml_preview: "Anteprima",
      native_readiness: "Compatibilità da verificare",
      native_dispatch: "Comando da verificare",
      no: "No",
      yes: "Sì"
    };
    const reasonDisplayNames = {
      rename_group_requires_manual_review: "Controlla il nuovo nome del gruppo e conferma la rinomina in coda.",
      rename_group_source_blocked: "La proposta di rinomina è stata bloccata. Rigenera il piano.",
      invalid_group_rename: "Gruppo o nuovo nome non validi. Controlla la selezione.",
      missing_skill_id: "Inserisci lo Skill ID nel modulo di ricerca.",
      dependency_failed: "Un passaggio precedente non è riuscito.",
      missing_snapshot: "Aggiorna i dati richiesti per la prova.",
      missing_native_snapshot: "Genera prima l'anteprima di compatibilità.",
      execute_requires_confirm_true: "Manca la conferma richiesta per procedere.",
      alexa_yaml_missing: "File alexa.yaml assente. I controlli che lo richiedono sono facoltativi.",
      not_enough_inventory_reports: "Per il confronto servono almeno due inventari.",
      ha_area_assignment_target_changed: "È cambiato il destinatario dell'assegnazione area, tra entità e dispositivo: rigenera la proposta.",
      stale_device_area_suggestion: "L'area del dispositivo o le sue entità sono cambiate dopo la proposta: rigenera i suggerimenti.",
      device_area_assignment_unsupported: "La procedura disponibile non supporta l'assegnazione dell'area a questo dispositivo.",
      device_area_has_child_devices: "Il dispositivo ha dispositivi secondari: questa assegnazione automatica dell'area richiede una verifica.",
      device_area_entity_override_present: "L'entità ha già un'area propria: verifica questa assegnazione prima di cambiare l'area del dispositivo.",
      device_area_siblings_incomplete: "L'elenco delle entità del dispositivo è incompleto: rigenera la proposta prima di assegnare l'area.",
      device_area_suggestions_incomplete: "La proposta non descrive tutte le entità interessate e le loro assegnazioni: rigenerala prima di procedere.",
      device_area_destinations_ambiguous: "Le stanze Alexa del dispositivo corrispondono a più aree Home Assistant: chiarisci l'associazione prima di procedere.",
      device_area_destinations_conflict: "Le entità dello stesso dispositivo indicano aree diverse: risolvi il conflitto prima di assegnare l'area al dispositivo.",
      device_area_destination_unresolved: "Una stanza Alexa del dispositivo non corrisponde a un'area Home Assistant identificabile: verifica l'associazione.",
      covered_by_device_area_assignment: "Questa entità è inclusa nella proposta di assegnazione dell'area al suo dispositivo.",
      device_area_already_processed: "L'assegnazione dell'area a questo dispositivo è già stata elaborata nell'operazione corrente.",
      device_area_rollback_preconditions_missing: "Mancano i dati necessari per ripristinare in sicurezza l'area precedente del dispositivo: verifica il report originale.",
      stale_device_area_rollback: "Il dispositivo o le sue entità sono cambiati dopo l'assegnazione: il ripristino automatico dell'area è bloccato.",
      device_area_inherited_by_entities: "La proposta assegna l'area al dispositivo. Le entità senza area propria la ereditano; quelle con area propria la conservano.",
      area_suggestion_preconditions_missing: "La proposta non contiene i dati necessari per verificarla: rigenera i suggerimenti delle aree.",
      stale_area_suggestion: "L'area Home Assistant è cambiata dopo la proposta: rigenera i suggerimenti prima di applicarla.",
      ha_entity_not_in_registry: "L'entità non è più presente nel registro Home Assistant.",
      unsupported_area_suggestion_action: "Questa proposta non contiene un'assegnazione area supportata.",
      suggested_ha_area_not_found: "L'area Home Assistant proposta non esiste più.",
      ambiguous_ha_area_mapping: "Più aree Home Assistant corrispondono alla stessa stanza Alexa: chiarisci l'associazione prima di procedere.",
      ha_area_mapping_changed: "L'associazione tra area Home Assistant e stanza Alexa è cambiata: rigenera la proposta.",
      included_entity_references_missing_ha_entity: "La configurazione punta a un'entità che non esiste più in Home Assistant.",
      remove_include_for_missing_ha_entity: "La voce può essere rimossa: l'entità non esiste più in Home Assistant.",
      covered_by_ha_group_endpoint_in_alexa_room: "Già coperto da un gruppo Home Assistant nella stanza Alexa.",
      entity_id_ignored: "Il dispositivo è nell'elenco di quelli da ignorare.",
      entity_not_in_state_machine: "L'entità non è presente in Home Assistant.",
      missing_ha_state: "Lo stato del dispositivo non è disponibile in Home Assistant.",
      no_area: "Il dispositivo non ha un'area in Home Assistant."
    };
    const auditProblemTitles = {
      homeless_endpoints: "Dispositivo senza stanza",
      ha_area_mismatches: "Stanza diversa tra Alexa e Home Assistant",
      ha_area_missing: "Dispositivo senza area in Home Assistant",
      ha_entity_missing: "Entità non trovata in Home Assistant",
      external_endpoints_in_rooms: "Dispositivo esterno in una stanza",
      unknown_members: "Dispositivo sconosciuto nella stanza",
      empty_groups: "Stanza Alexa senza dispositivi"
    };
    const insightProblemTitles = {
      alexa_endpoint_missing: "Dispositivo non presente in Alexa",
      entity_config_missing: "Configurazione mancante",
      entity_config_orphans: "Configurazione senza dispositivo",
      config_orphan: "Configurazione senza dispositivo",
      ha_entity_missing: "Entità non trovata in Home Assistant",
      missing_ha_entity: "Entità non trovata in Home Assistant",
      needs_edit: "Esposizione da rivedere",
      blocked: "Verifica bloccata: esamina la causa",
      review: "Compatibilità da verificare",
      warning: "Avviso di compatibilità",
      critical: "Comando vocale non funzionante"
    };

    function readableActionName(service) {
      return serviceActionNames[service] || "";
    }

    function readableStatus(value) {
      const text = String(value === null || value === undefined ? "" : value).trim();
      if (!text) return "-";
      const mapped = statusDisplayNames[text] || statusDisplayNames[text.toLowerCase()];
      if (mapped) return mapped;
      return text.replace(/_/g, " ");
    }

    function readableReason(reason) {
      const text = String(reason === null || reason === undefined ? "" : reason).trim();
      if (!text) return "";
      if (reasonDisplayNames[text]) return reasonDisplayNames[text];
      if (/^[a-z0-9_]+$/.test(text) && text.includes("_")) return "Richiede una verifica tecnica (vedi dettagli tecnici).";
      return text;
    }

    function readableRisk(row) {
      if (row?.service === "delete_endpoint") return {label: "SOLO SERVIZIO HA", cls: "risk-del"};
      if (row && row.executeAllowed) return {label: "MODIFICA", cls: "risk-del"};
      if (row && (row.queueable || dryRunServices.has(row.runService || row.service))) return {label: "ANTEPRIMA", cls: "risk-dry"};
      return {label: "SOLA LETTURA", cls: "risk-ro"};
    }


    function readableAffectedObject(row) {
      const raw = (row && (row.raw || row.actionData)) || {};
      const endpoint = raw.endpoint || raw.source_endpoint || {};
      const candidates = [
        row && row.target,
        row && row.name,
        endpoint.endpoint_name,
        endpoint.name,
        raw.endpoint_name,
        raw.ha_name,
        raw.yaml_name,
        Array.isArray(raw.alexa_names) ? raw.alexa_names[0] : "",
        raw.legacy_name,
        raw.name,
        row && row.room,
        raw.ha_area,
        raw.desired_alexa_room,
        (row && row.entity) || raw.entity_id
      ];
      for (const value of candidates) {
        const text = String(value === null || value === undefined ? "" : value).trim();
        if (text && !/^[a-z0-9]+(_[a-z0-9]+)+$/.test(text)) return text;
      }
      return "Dispositivo non identificato";
    }

    function resolveGroupForPlanRow(row) {
      if (!row) return "advanced";
      if (row.bucket === "blocked_actions" || row.bucket === "manual_review_actions") return "advanced";
      const key = String(row.reportKey || "");
      if (key.includes("yaml")) return "exposure";
      if (["build_room_sync_plan", "build_room_membership_editor", "build_room_assignment_editor", "build_homeless_triage"].includes(key)) return "rooms";
      if (key === "build_voice_command_report") return "voice";
      return "advanced";
    }

    function resolveTech(pairs) {
      return pairs.filter(pair => {
        const value = pair && pair[1];
        return value !== null && value !== undefined && String(value).trim() !== "";
      });
    }

    function resolveItemFromAuditRow(row) {
      const suggested = row.actions && row.actions.length ? row.actions[0] : null;
      const previewable = Boolean(suggested && dryRunServices.has(suggested.service));
      const deletion = ["delete_endpoint", "delete_group"].includes(suggested?.service);
      return {
        group: "rooms",
        status: row.status || row.section || "review",
        title: auditProblemTitles[row.section] || "Stanza da verificare",
        object: readableAffectedObject(row),
        desc: deletion ? guidedActionEffect({...row, service: suggested.service, actionData: suggested.data})
          : readableReason(row.reason) || "Controlla la stanza del dispositivo in Alexa e in Home Assistant.",
        action: (suggested && readableActionName(suggested.service)) || "Assegna il dispositivo alla stanza giusta",
        risk: deletion ? readableRisk(suggested) : previewable ? {label: "ANTEPRIMA", cls: "risk-dry"} : {label: "SOLA LETTURA", cls: "risk-ro"},
        open: "Apri stanze e dispositivi",
        view: "rooms",
        reportId: "detail-room-audit",
        scope: "audit",
        tech: resolveTech([
          ["Sezione", row.section],
          ["Stato interno", row.status],
          ["Entità", row.entity],
          ["Motivo interno", row.reason],
          ["Servizio suggerito", suggested ? suggested.service : ""]
        ])
      };
    }

    function resolveItemFromSyncRow(row) {
      return {
        group: "rooms",
        status: row.status || "review",
        title: "Stanza da allineare con Home Assistant",
        object: readableAffectedObject(row),
        desc: row.room ? "Stanza proposta: " + row.room + "." : "Le stanze di Alexa e Home Assistant non coincidono.",
        action: "Allinea le stanze con Home Assistant",
        risk: {label: "ANTEPRIMA", cls: "risk-dry"},
        open: "Apri l'allineamento stanze",
        view: "rooms",
        reportId: "detail-room-sync",
        scope: "sync",
        tech: resolveTech([
          ["Direzione", row.direction],
          ["Entità", row.entity],
          ["Report", row.reportKey],
          ["Stato interno", row.status],
          ["Operazioni", row.detail]
        ])
      };
    }

    function resolveItemFromInsightRow(row, group) {
      const statusKey = String(row.status || "").toLowerCase();
      const fallbackTitle = group === "voice" ? "Problema di compatibilità Alexa" : "Esposizione da verificare";
      return {
        group,
        status: row.status || "review",
        title: insightProblemTitles[statusKey] || fallbackTitle,
        object: readableAffectedObject(row),
        desc: readableReason(row.reason) || (group === "voice"
          ? "Alexa potrebbe non controllare correttamente questo dispositivo."
          : "La configurazione del dispositivo non corrisponde a quella disponibile in Alexa."),
        action: group === "voice" ? "Verifica la compatibilità del dispositivo" : "Rivedi l'esposizione del dispositivo",
        risk: {label: "SOLA LETTURA", cls: "risk-ro"},
        open: group === "voice" ? "Apri la compatibilità Alexa" : "Apri i dispositivi esposti",
        view: group === "voice" ? "native" : "yaml",
        reportId: "detail-insights",
        scope: "insight",
        tech: resolveTech([
          ["Categoria", row.category],
          ["Stato interno", row.status],
          ["Entità", row.entity],
          ["Origine", row.manufacturer],
          ["Dettaglio", row.detail]
        ])
      };
    }

    function resolveItemFromPlanRow(row) {
      const group = resolveGroupForPlanRow(row);
      const blocked = row.bucket === "blocked_actions";
      return {
        group,
        status: blocked ? "blocked" : row.bucket === "manual_review_actions" ? "review" : "ready",
        title: readableActionName(row.service) || "Operazione preparata dal piano",
        object: readableAffectedObject(row),
        desc: ["delete_endpoint", "delete_group"].includes(row.service) ? guidedActionEffect(row)
          : readableReason(row.reason) || "Operazione proposta dal piano «" + (row.planName || "") + "».",
        action: blocked ? "Consulta i dettagli tecnici prima di procedere" : (readableActionName(row.runService) || readableActionName(row.service) || "Apri il piano"),
        risk: readableRisk(row),
        open: "Apri il piano",
        view: planView(row.reportKey),
        planIds: [row.id], reportKey: row.reportKey,
        reportId: "detail-plans",
        scope: "plan",
        tech: resolveTech([
          ["Servizio", row.service],
          ["Servizio eseguito", row.runService !== row.service ? row.runService : ""],
          ["Piano", row.reportKey],
          ["Categoria interna", row.bucket],
          ["Entità", row.entity],
          ["Report", row.reportPath],
          ["Motivo interno", row.reason]
        ])
      };
    }

    function resolveItemFromApplyRow(row) {
      return {
        group: "advanced",
        status: "failed",
        title: "Operazione non riuscita",
        object: readableAffectedObject(row),
        desc: readableReason(row.reason) || "L'ultima applicazione non è andata a buon fine.",
        action: "Controlla il risultato e valuta il ripristino",
        risk: {label: "SOLA LETTURA", cls: "risk-ro"},
        open: "Apri applica e ripristina",
        view: "actions",
        reportId: "detail-apply",
        scope: "apply",
        tech: resolveTech([
          ["Servizio", row.service],
          ["Report", row.reportName],
          ["Stato interno", row.status],
          ["Entità", row.entity],
          ["Motivo interno", row.reason]
        ])
      };
    }

    function resolveReportDate(report) {
      const value = reportTimestamp(report);
      const date = Date.parse(value);
      return Number.isFinite(date) ? new Date(date).toLocaleString("it-IT") : "data non disponibile";
    }

    function resolveDiscoveryItem(row, report) {
      const status = String(row.status || "").replace(/^post_discovery_/, "");
      const descriptions = {
        discovery_failed: ["Ultima ricerca dispositivi non riuscita", "L'ultimo tentativo di ricerca registrato non è terminato correttamente. Questo esito storico non dimostra che i dispositivi attuali non funzionino."],
        failed: ["Ultima ricerca dispositivi non riuscita", "L'ultimo tentativo di ricerca registrato non è terminato correttamente. Questo esito storico non dimostra che i dispositivi attuali non funzionino."],
        needs_diff_after_discovery: ["Confronto dopo la ricerca da aggiornare", "Manca un confronto dell'inventario successivo alla ricerca. Non è ancora verificato quali dispositivi siano stati aggiunti, rimossi o modificati."],
        needs_diff: ["Confronto dopo la ricerca da aggiornare", "Manca un confronto dell'inventario successivo alla ricerca. Non è ancora verificato quali dispositivi siano stati aggiunti, rimossi o modificati."],
        drift_detected: ["Inventario cambiato dopo la ricerca", "Il confronto registra differenze nei dispositivi o nelle stanze. Una differenza non è di per sé un guasto: esamina gli oggetti coinvolti."],
        drift: ["Inventario cambiato dopo la ricerca", "Il confronto registra differenze nei dispositivi o nelle stanze. Una differenza non è di per sé un guasto: esamina gli oggetti coinvolti."]
      };
      descriptions.missing_post_discovery_diff = descriptions.needs_diff;
      descriptions.diff_before_discovery = descriptions.needs_diff;
      const text = descriptions[status] || ["Esito della ricerca da verificare", "Il report non consente una conclusione sul funzionamento attuale dei dispositivi. Esamina l'esito e le fonti del confronto."];
      return {
        group: "voice", kind: "operation", key: "discovery-result", status,
        title: text[0], object: "Ricerca dispositivi in Alexa", desc: text[1],
        action: "Leggi l'esito; il ricalcolo usa soltanto i report salvati e non avvia una nuova ricerca.",
        evidence: "Tentativo registrato: " + resolveReportDate({file: row.discovery_path || ""})
          + " · Analisi del " + resolveReportDate(report),
        risk: {label: "SOLA LETTURA", cls: "risk-ro"},
        open: "Apri esito della ricerca", view: "inventory",
        reportId: "detail-insights", scope: "insight", insightFilter: "post_discovery",
        readService: "build_post_discovery_drift", readLabel: "Ricalcola esito dai report",
        focus: [
          ["Che cosa verifica", "Legge l'ultimo tentativo di ricerca salvato e, se riuscito, il confronto successivo dell'inventario."],
          ["Esito", text[0]],
          ["Tentativo registrato", resolveReportDate({file: row.discovery_path || ""})],
          ["Ultimo ricalcolo", resolveReportDate(report)],
          ["Cosa fa il pulsante", "Rilegge soltanto i report locali. Non cerca nuovi dispositivi, non invia comandi e non modifica Alexa."],
          ["Limite", "Un tentativo fallito non prova un guasto attuale. Il ricalcolo può confermare lo stesso errore storico senza risolverlo."]
        ],
        tech: resolveTech([["Stato interno", row.status], ["Report", report?.file],
          ["Tentativo di ricerca", row.discovery_path], ["Confronto inventario", row.diff_path],
          ["Dettaglio originale", row.detail]])
      };
    }

    function resolveVoiceCommandItem(row, report) {
      const warningText = {
        ha_expected_endpoint_missing_from_alexa_room: "Alcuni dispositivi attesi nell'area Home Assistant non risultano nella stanza Alexa.",
        ha_voice_target_unavailable: "Home Assistant segnala indisponibili alcuni destinatari della frase.",
        ha_voice_target_state_unknown: "Lo stato Home Assistant di alcuni destinatari è sconosciuto o non presente; va verificato.",
        alexa_room_hierarchy_incomplete: "Mancano dati su alcune stanze o dispositivi inclusi nel gruppo Alexa: i destinatari potrebbero essere incompleti.",
        alexa_room_hierarchy_cycle: "Alcuni gruppi Alexa si includono a vicenda: occorre verificare la loro struttura prima di interpretare la frase.",
        alexa_room_identity_ambiguous: "Il nome o l'identità di un gruppo Alexa non è univoco: non è possibile determinare con certezza tutti i destinatari.",
        external_endpoint_in_voice_target: "La frase potrebbe coinvolgere anche dispositivi provenienti da altre integrazioni.",
        mixed_home_assistant_and_external_targets: "La frase comprende dispositivi Home Assistant e di altre integrazioni.",
        duplicate_endpoint_names: "Più dispositivi hanno lo stesso nome: il bersaglio della frase può essere ambiguo.",
        group_and_individual_light_targets_overlap: "La stanza contiene sia un gruppo di luci sia alcune delle sue luci singole."
      };
      const warnings = Array.isArray(row.warnings) ? row.warnings : [];
      const missing = (Array.isArray(row.missing_expected_ha_endpoints) ? row.missing_expected_ha_endpoints : []).filter(endpoint => endpoint && typeof endpoint === "object").map(endpoint => endpoint.name || endpoint.entity_id).filter(Boolean);
      const causes = [...new Set(warnings.map(warning => warningText[warning] || "L'analisi segnala una condizione da verificare nei dettagli."))];
      let desc = causes.join(" ") || "L'analisi della frase richiede una verifica delle stanze e dei dispositivi coinvolti.";
      if (missing.length) desc += " Da verificare: " + missing.join(", ") + ".";
      const targetNames = value => (Array.isArray(value) ? value : []).filter(endpoint => endpoint && typeof endpoint === "object")
        .map(endpoint => endpoint.name || endpoint.entity_id).filter(Boolean);
      const unavailable = targetNames(row.unavailable_ha_targets);
      const unknown = targetNames(row.unknown_ha_targets);
      if (unavailable.length) desc += " Indisponibili in HA: " + unavailable.join(", ") + ".";
      if (unknown.length) desc += " Stato HA da verificare: " + unknown.join(", ") + ".";
      desc += " È una simulazione basata sull'inventario, non una prova vocale eseguita.";
      const availabilityIssue = warnings.some(code => ["ha_voice_target_unavailable", "ha_voice_target_state_unknown"].includes(code));
      const membershipIssue = warnings.includes("ha_expected_endpoint_missing_from_alexa_room");
      const hierarchyIssue = warnings.some(code => ["alexa_room_hierarchy_incomplete", "alexa_room_hierarchy_cycle", "alexa_room_identity_ambiguous"].includes(code));
      return {
        group: "voice", kind: "simulation",
        key: "voice-command:" + (row.room || "") + ":" + (row.command || row.phrase || ""),
        status: "warning", title: hierarchyIssue ? "Struttura dei gruppi Alexa da verificare" : availabilityIssue
          ? (membershipIssue ? "Destinatari e disponibilità da verificare" : "Disponibilità in Home Assistant da verificare")
          : "Destinatari della frase da verificare",
        object: row.phrase || row.command || "Frase senza nome", desc,
        action: hierarchyIssue ? "Verifica le stanze incluse e la struttura dei gruppi Alexa prima di modificare le assegnazioni." : availabilityIssue && !membershipIssue
          ? "Controlla lo stato in Home Assistant prima di modificare le stanze."
          : "Confronta i destinatari attesi con la stanza Alexa prima di decidere un intervento.",
        evidence: "Analisi del " + resolveReportDate(report),
        risk: {label: "SIMULAZIONE", cls: "risk-dry"}, open: "Esamina questa frase",
        view: "inventory", reportId: "detail-insights", scope: "insight", insightFilter: "voice_command_checks",
        focus: [
          ["Frase analizzata", row.phrase || row.command || "Non disponibile"],
          ["Stanza Alexa", row.room || "Non specificata"],
          ["Stanze incluse nell'analisi", Array.isArray(row.included_rooms) && row.included_rooms.length ? row.included_rooms.join(", ") : (row.room || "Non specificate")],
          ["Completezza dei gruppi", row.scope_complete === false ? "Dati incompleti: alcuni destinatari potrebbero non comparire." : row.scope_complete === true ? "Struttura completa secondo l'inventario disponibile." : "Non indicata nel report"],
          ["Destinatari rilevati", targetNames(row.matched_endpoints).join(", ") || "Nessun nome riportato"],
          ["Attesi ma fuori dalla stanza", missing.join(", ") || "Nessuno segnalato"],
          ["Indisponibili in Home Assistant", unavailable.join(", ") || "Nessuno segnalato"],
          ["Stato HA da verificare", unknown.join(", ") || "Nessuno segnalato"],
          ["Luci già coperte da un gruppo HA", Array.isArray(row.covered_ha_group_members) && row.covered_ha_group_members.length
            ? row.covered_ha_group_members.length + " componenti: non occorre aggiungerli singolarmente alla stanza."
            : "Nessuna copertura indicata nel report"],
          ["Data dell'analisi", resolveReportDate(report)],
          ["Limite", "La frase non è stata pronunciata né inviata ad Alexa. Inventario e stati HA sono le osservazioni usate per questa simulazione."]
        ],
        tech: resolveTech([["Stanza", row.room], ["Tipo di frase", row.command],
          ["Destinatari rilevati", row.matched_count], ["Destinatari HA attesi", row.expected_ha_count],
          ["Avvisi originali", warnings.join(", ")], ["Problemi della gerarchia", Array.isArray(row.hierarchy_issues) ? row.hierarchy_issues.join(", ") : ""], ["Report", report?.file]])
      };
    }

    function resolveSessionItem(report) {
      const errors = Array.isArray(report?.data?.errors) ? report.data.errors : [];
      const throttled = errors.some(error => error?.extensions?.errorCode === "UNOFFICIAL_CLIENT_TOO_MANY_REQUESTS");
      const desc = throttled
        ? "Amazon ha limitato le richieste durante questo controllo. È un errore della verifica, non la prova che la sessione sia scaduta o i dispositivi guasti."
        : "L'ultimo controllo della sessione non è riuscito. Questo esito non prova un guasto dei dispositivi; esamina la risposta della verifica.";
      return {
        group: "voice", kind: "operation", key: "session-check", status: "failed",
        title: throttled ? "Ultimo controllo limitato da Amazon" : "Ultima verifica della sessione non riuscita",
        object: "Collegamento con Alexa", desc,
        action: throttled ? "Attendi prima di ripetere il controllo; evita richieste ripetute."
          : "Esamina il controllo prima di ripetere l'accesso o modificare dispositivi.",
        evidence: "Tentativo del " + resolveReportDate(report),
        risk: {label: "SOLA LETTURA", cls: "risk-ro"}, open: "Esamina questo controllo",
        view: "inventory", reportId: "detail-insights", scope: "insight", insightFilter: "session",
        focus: [["Che cosa verifica", "L'accesso di ASM all'inventario Alexa con la sessione disponibile."],
          ["Esito", desc], ["Data del tentativo", resolveReportDate(report)],
          ["Effetto sui dispositivi", "Nessun comando fisico è stato inviato da questo controllo."]],
        tech: resolveTech([["Report", report?.file], ["Stato", report?.observation?.status],
          ["Codici Amazon", errors.map(error => error?.extensions?.errorCode).filter(Boolean).join(", ")]])
      };
    }

    function resolveVoiceNotices(reports) {
      const report = reports?.build_voice_command_report;
      if (!report?.available || !Array.isArray(report?.data?.rows)) return ["Analisi delle frasi non disponibile: il numero di frasi da verificare non è determinabile."];
      const notices = [];
      if (reportFreshness(report).kind !== "fresh") notices.push("Analisi delle frasi da aggiornare (" + resolveReportDate(report) + "). Il risultato non descrive necessariamente la situazione attuale.");
      const visibleWarnings = report.data.rows.filter(row => row && row.status !== "command_not_applicable" && (row.warnings || []).length).length;
      if (Number(report.counts?.rows_with_warnings || 0) > visibleWarnings
          || Number(report.counts?.rows || 0) > report.data.rows.length) {
        notices.push("Dati parziali: sono disponibili " + report.data.rows.length + " righe di analisi; il report completo segnala "
          + Number(report.counts?.rows_with_warnings || 0) + " frasi con avvisi. Le schede mostrano solo quelle ricevute.");
      }
      return notices;
    }

    function buildResolveVoiceItems(source) {
      const reports = source?.data?.reports || source?.reports || {};
      const result = [];
      const voice = reports.build_voice_command_report;
      if (Array.isArray(voice?.data?.rows)) {
        for (const row of voice.data.rows) {
          if (!row || row.status === "command_not_applicable" || !(row.warnings || []).length) continue;
          result.push(resolveVoiceCommandItem(row, voice));
        }
      } else {
        // Compatibility with older payloads: only phrase anomalies, never
        // room totals, readiness aggregates or native implementation states.
        for (const row of source?.insightRows || []) {
          if (row.category !== "voice" || row.status !== "voice_warning") continue;
          result.push(resolveVoiceCommandItem(row.raw || {phrase: row.name, room: row.manufacturer}, voice));
        }
      }
      const drift = reports.build_post_discovery_drift;
      if (Array.isArray(drift?.data?.rows)) {
        for (const row of drift.data.rows) {
          if (!row || ["ok", "not_applicable", "no_drift", "stable", "post_discovery_no_drift",
            "no_discovery_report", "discovery_not_executed"].includes(row.status)) continue;
          result.push(resolveDiscoveryItem({...row, discovery_path: row.discovery_path || reports.start_discovery?.file}, drift));
        }
      } else {
        const row = (source?.insightRows || []).find(row => row.category === "voice_ready" && /^post_discovery_/.test(row.status || ""));
        if (row && !["post_discovery_ok", "post_discovery_not_applicable", "post_discovery_no_drift"].includes(row.status)) {
          result.push(resolveDiscoveryItem(row.raw || row, reports.build_voice_ready_report));
        }
      }
      // HTTP success of the workflow does not cancel business errors in a
      // session report. Keep that observation separate from device symptoms.
      const session = reports.check_alexa_session;
      const sessionFailed = Boolean(session?.available && reportHasFailure(session));
      if (sessionFailed) result.push(resolveSessionItem(session));
      // A failed workflow step is an analysis error, not a broken device.
      const runner = reports.run_voice_ready_check;
      for (const row of Array.isArray(runner?.data?.results) ? runner.data.results : []) {
        if (!row || !["error", "failed"].includes(String(row.status || "").toLowerCase())) continue;
        if (row.service === "check_alexa_session" && sessionFailed) continue;
        result.push({
          group: "voice", kind: "operation", key: "analysis-step:" + row.service, status: "failed",
          title: "Un passaggio dell'analisi non è riuscito",
          object: readableActionName(row.service) || "Verifica diagnostica",
          desc: "L'analisi è incompleta. Questo errore non dimostra un guasto dei dispositivi.",
          action: "Esamina il passaggio fallito prima di ripetere l'analisi.",
          evidence: "Analisi del " + resolveReportDate(runner),
          risk: {label: "SOLA LETTURA", cls: "risk-ro"},
          open: "Apri esito dell'analisi", view: "inventory", reportId: "detail-insights",
          scope: "insight", insightFilter: "voice_ready",
          tech: resolveTech([["Servizio", row.service], ["Report", runner.file], ["Stato interno", row.status]])
        });
      }
      return result;
    }

    function buildResolveGroupItems(source) {
      const canonical = canonicalAttention(source?.data || source);
      if (canonical) return canonicalResolveGroups(canonical);
      const groups = {voice: [], rooms: [], exposure: [], advanced: []};
      const src = source || {};
      groups.voice = buildResolveVoiceItems(src);
      (src.insightRows || []).forEach(row => {
        if (!row || priorityStatusIsOk(row.status)) return;
        if (row.category === "yaml") groups.exposure.push(resolveItemFromInsightRow(row, "exposure"));
      });
      (src.rows || []).forEach(row => {
        if (!row || ["meta_groups", "ignored_homeless_endpoints", "allowed_external_endpoints_in_rooms"].includes(row.section)) return;
        groups.rooms.push(resolveItemFromAuditRow(row));
      });
      (src.syncRows || []).forEach(row => {
        if (!row) return;
        if (row.hasOperation || !["ok", "skipped"].includes(row.status)) groups.rooms.push(resolveItemFromSyncRow(row));
      });
      (src.planRows || []).forEach(row => {
        if (!row) return;
        groups[resolveGroupForPlanRow(row)].push(resolveItemFromPlanRow(row));
      });
      (src.applyRows || []).forEach(row => {
        if (!row) return;
        if (row.status === "ERROR" || row.ok === "no") groups.advanced.push(resolveItemFromApplyRow(row));
      });
      for (const key of Object.keys(groups)) {
        const seen = new Set();
        groups[key] = groups[key]
          .filter(item => {
            const dedupKey = item.key || [item.title, item.object, item.desc].join("|");
            if (seen.has(dedupKey)) return false;
            seen.add(dedupKey);
            return true;
          })
          .sort((left, right) => priorityScore(left.status) - priorityScore(right.status));
      }
      return groups;
    }

    function resolveGroupMissingMessage(key, reports) {
      const wanted = resolveGroupReports[key] || [];
      const available = wanted.some(name => reports && reports[name] && reports[name].available);
      if (available) return "";
      if (key === "advanced") return "Prima prepara un piano di correzione.";
      return "Analisi non disponibile. Esegui prima una verifica completa.";
    }

    function setStatus(text, cls = "") {
      const el = document.getElementById("status");
      el.textContent = /^TypeError: (Failed to fetch|Load failed|NetworkError)/i.test(text)
        ? "Connessione interrotta. Rileggi l’elenco e verifica lo stato prima di riprovare." : text;
      el.hidden = !text;
      el.className = "status " + cls;
    }

    const toolCategories = [
      ["diagnostica", "Diagnostica", "Controlli di stato e verifica dell'integrazione."],
      ["inventario", "Inventario", "Elenco e aggiornamento dei dispositivi conosciuti da Alexa."],
      ["voce", "Comandi vocali", "Simulazioni di nomi e stanze. Per verificare la risposta usa il tuo Echo."],
      ["stanze", "Stanze", "Stanze e gruppi Alexa e allineamento con le aree di Home Assistant."],
      ["esposizione", "Dispositivi esposti", "Che cosa è esposto ad Alexa tramite la configurazione."],
      ["regole", "Regole", "Regole di esclusione e criteri di trattamento dei dispositivi."],
      ["compat", "Compatibilità Alexa", "Controlla le luci composte o simula le risposte che Home Assistant potrebbe dare ad Alexa."],
      ["report", "Report", "Esportazione e manutenzione dei report generati."],
      ["modifiche", "Modifiche", "Qui puoi preparare o simulare una modifica. Per inviarla segui le indicazioni della scheda."]
    ];
    const toolRiskFilters = [
      ["all", "Tutti"],
      ["ro", "Sola lettura"],
      ["dry", "Anteprima"],
      ["mut", "Modifica"]
    ];
    const toolRiskBadges = {
      ro: {label: "SOLA LETTURA", cls: "risk-ro"},
      dry: {label: "ANTEPRIMA", cls: "risk-dry"},
      mut: {label: "MODIFICA", cls: "risk-del"}
    };
    const DEVICE_CHANGE_NOTE = "Cerca il dispositivo nella pagina iniziale, apri la scheda e scegli «Modifica nome o stanza su Alexa». Controlla l’anteprima prima di confermare.";
    const toolCatalog = [
      {service: "check_alexa_session", task: "Verifica il collegamento con Alexa", route: "Casa / Collegamento", previousTitle: "Verifica la sessione Alexa", effect: "Legge e salva un report",
        title: serviceActionNames.check_alexa_session, description: "Verifica se ASM può leggere il tuo catalogo Alexa.", category: "diagnostica", risk: "ro", action: "Esegui controllo", keywords: ["accesso", "credenziali", "Session check", "connessione", "login"]},
      {service: "audit_alexa_to_ha", preset: "ha", task: "Confronta i dispositivi HA con Alexa", route: "Casa / Confronto con HA", previousTitle: "Verifica i dispositivi Home Assistant", effect: "Legge e salva un report",
        title: "Verifica i dispositivi Home Assistant", description: "Confronta le stanze dei dispositivi pubblicati da Home Assistant con le loro aree. Esclude i dispositivi di altre marche collegati direttamente ad Alexa.", category: "diagnostica", risk: "ro", action: "Esegui controllo", keywords: ["Audit HA", "audit", "verifica completa"]},
      {service: "build_attention_report", task: "Ordina le differenze da esaminare", route: "Casa / Confronto con HA", previousTitle: "Prossime azioni consigliate", effect: "Legge e salva un report",
        title: "Prossime azioni consigliate", description: "Riunisce gli avvisi già raccolti e mostra quali controllare per primi.", category: "diagnostica", risk: "ro", action: "Genera report", keywords: ["Next actions", "priorità", "attenzione"]},
      {service: "refresh_inventory", task: "Leggi dispositivi e stanze", route: "Casa / Collegamento", previousTitle: "Aggiorna l'elenco dispositivi", effect: "Legge e salva un report",
        title: serviceActionNames.refresh_inventory, description: "Legge quali dispositivi conosce Alexa e in quali stanze o gruppi si trovano. Salva una copia per i confronti successivi.", category: "inventario", risk: "ro", action: "Aggiorna elenco", keywords: ["Inventory", "refresh", "elenco"]},
      {service: "diff_inventory", task: "Confronta due inventari", route: "Attività / Confronti e report", previousTitle: "Confronta due elenchi dispositivi", effect: "Legge e salva un report",
        title: "Confronta due elenchi dispositivi", description: "Mostra quali dispositivi, nomi o assegnazioni sono cambiati tra le ultime due letture.", category: "inventario", risk: "ro", action: "Esegui confronto", keywords: ["Diff", "differenze", "inventory"]},
      {service: "build_post_discovery_drift", task: "Cosa è cambiato dopo la ricerca", route: "Casa / Variazioni dopo la ricerca", previousTitle: "Differenze dopo l'aggiornamento dispositivi", effect: "Legge e salva un report",
        title: "Differenze dopo l'aggiornamento dispositivi", description: "Controlla se dopo l’ultima ricerca di Alexa sono cambiati i dispositivi. Usa i risultati salvati senza avviare una nuova ricerca.", category: "inventario", risk: "ro", action: "Esegui controllo", keywords: ["Post-discovery", "drift"]},
      {service: "start_discovery", task: "Simula la ricerca con la skill AASKA", route: "Strumenti / Ricerca e compatibilità", previousTitle: "Prepara una ricerca Alexa", effect: "Simula la richiesta di ricerca.",
        title: serviceActionNames.start_discovery, description: "Prepara una richiesta per cercare nuovi dispositivi tramite la skill AASKA. La prova non invia nulla ad Amazon.", category: "inventario", risk: "dry", action: "Apri modulo", keywords: ["Discovery dry-run", "discovery", "ricerca"]},
      {service: "build_rename_advisor", task: "Trova nomi simili e suggerisci alternative", route: "Dispositivi / Nome e duplicati", previousTitle: "Suggerisci nomi più chiari", effect: "Legge e salva un report",
        title: "Suggerisci nomi più chiari", description: "Cerca nomi che Alexa potrebbe confondere tra i dispositivi di Home Assistant e propone alternative.", category: "inventario", risk: "ro", action: "Genera report", keywords: ["doppioni", "duplicati", "omonimi", "stesso nome", "Rename advisor", "nomi", "rinomina"]},
      {service: "run_voice_ready_check", task: "Analisi completa", route: "Casa / Confronto con HA", previousTitle: "Analizza nomi e stanze", effect: "Legge e salva un report",
        title: serviceActionNames.run_voice_ready_check, description: "Controlla dispositivi, nomi, stanze e comandi possibili senza accendere o spegnere nulla.", category: "voce", risk: "ro", action: "Esegui analisi", keywords: ["Analizza nomi e stanze", "Run voice check", "voice", "comandi vocali"]},
      {service: "build_voice_ready_report", task: "Riepiloga i controlli sulla voce", route: "Casa / Confronto con HA", previousTitle: "Prepara lo stato dei comandi vocali", effect: "Legge e salva un report",
        title: serviceActionNames.build_voice_ready_report, description: "Riunisce i risultati dei controlli già eseguiti. Per provare davvero la risposta vocale usa l’Echo.", category: "voce", risk: "ro", action: "Genera report", keywords: ["Voice ready", "voice"]},
      {service: "build_voice_command_report", task: "Simula una frase per stanza", route: "Stanze e gruppi / Simulazioni vocali", previousTitle: "Analizza nomi e stanze", effect: "Genera una stima per famiglia di comandi e stanza.",
        title: serviceActionNames.build_voice_command_report, description: "Stima quali dispositivi potrebbero rispondere insieme in ogni stanza, anche se collegati direttamente ad Alexa.", category: "voce", risk: "ro", action: "Genera report", keywords: ["spegni le luci", "tapparelle", "Analizza nomi e stanze", "voice commands", "voice"]},
      {service: "build_voice_surface_report", task: "Controlla le funzioni esposte alla voce", route: "Stanze e gruppi / Simulazioni vocali", previousTitle: "Analizza cosa è esposto alla voce", effect: "Legge e salva un report",
        title: "Analizza cosa è esposto alla voce", description: "Elenca i comandi che ogni dispositivo dichiara di supportare. La risposta effettiva va provata sull’Echo.", category: "voce", risk: "ro", action: "Genera report", keywords: ["Voice surface", "voice"]},
      {service: "list_rooms", task: "Leggi stanze e gruppi Alexa", route: "Stanze e gruppi / Membri", previousTitle: "Elenca le stanze Alexa", effect: "Legge e salva un report",
        title: "Elenca le stanze Alexa", description: "Elenca stanze e gruppi di Alexa e mostra quali dispositivi ne fanno parte.", category: "stanze", risk: "ro", action: "Aggiorna stanze e gruppi", keywords: ["Stanze", "rooms", "gruppi"]},
      {service: "build_room_membership_editor", task: "Controlla i membri di questa stanza", route: "Stanze e gruppi / Membri", previousTitle: "Rivedi i dispositivi nella stanza", effect: "Prepara un piano o un’anteprima",
        title: serviceActionNames.build_room_membership_editor, description: "Mostra i dispositivi in ogni stanza e prepara proposte per cambiare le assegnazioni.", category: "stanze", risk: "dry", action: "Genera anteprima", keywords: ["Membership", "stanza"]},
      {service: "build_room_assignment_editor", task: "Proponi una stanza ai dispositivi", route: "Stanze e gruppi / Membri", previousTitle: "Assegna i dispositivi alle stanze", effect: "Prepara un piano o un’anteprima",
        title: serviceActionNames.build_room_assignment_editor, description: "Suggerisce dove mettere i dispositivi senza stanza in base alle aree di Home Assistant.", category: "stanze", risk: "dry", action: "Genera anteprima", keywords: ["room assignment", "assegna"]},
      {service: "build_homeless_triage", task: "Distingui i dispositivi senza stanza", route: "Stanze e gruppi / Membri", previousTitle: "Analizza i dispositivi senza stanza", effect: "Legge e salva un report",
        title: serviceActionNames.build_homeless_triage, description: "Distingue i dispositivi da sistemare da quelli che puoi lasciare senza stanza.", category: "stanze", risk: "ro", action: "Esegui controllo", keywords: ["Homeless triage", "senza stanza"]},
      {service: "build_room_sync_plan", task: "Proponi stanze Alexa dalle aree HA", route: "Stanze e gruppi / Confronto con le aree", previousTitle: "Prepara l'allineamento delle stanze", effect: "Prepara un piano o un’anteprima",
        title: serviceActionNames.build_room_sync_plan, description: "Propone come correggere le stanze su Alexa usando le aree di Home Assistant.", category: "stanze", risk: "dry", action: "Prepara piano", keywords: ["Room sync plan", "allinea"]},
      {service: "build_room_sync_plan", preset: "external", task: "Rivedi i dispositivi esterni nelle stanze", route: "Stanze e gruppi / Confronto con le aree", previousTitle: "Prepara la pulizia dei dispositivi esterni", effect: "Prepara un piano o un’anteprima",
        title: "Prepara la pulizia dei dispositivi esterni", description: "Include anche i dispositivi collegati direttamente ad Alexa. Controlla se vuoi davvero toglierli dalla stanza.", category: "stanze", risk: "dry", action: "Prepara piano", keywords: ["External cleanup", "esterni"]},
      {service: "sync_rooms_from_ha_areas", task: "Simula l’allineamento delle stanze Alexa", route: "Stanze e gruppi / Confronto con le aree", previousTitle: "Allinea le stanze con Home Assistant", effect: "Simula senza applicare modifiche",
        title: "Simula l’allineamento delle stanze Alexa", description: "Mostra come cambierebbero le stanze su Alexa usando le aree di Home Assistant. Le assegnazioni esistenti restano invariate.", category: "stanze", risk: "dry", simulation: true, action: "Simula", keywords: [serviceActionNames.sync_rooms_from_ha_areas, "Sync HA->Alexa", "allinea"]},
      {service: "suggest_ha_areas_from_alexa", task: "Proponi aree HA dalle stanze Alexa", route: "Stanze e gruppi / Confronto con le aree", previousTitle: "Suggerisci le aree per Home Assistant", effect: "Prepara un piano o un’anteprima",
        title: serviceActionNames.suggest_ha_areas_from_alexa, description: "Usa le stanze di Alexa per suggerire in quale area di Home Assistant inserire ogni dispositivo.", category: "stanze", risk: "dry", action: "Genera anteprima", keywords: ["Alexa->HA hints", "aree"]},
      {service: "apply_ha_area_suggestions", task: "Simula le nuove aree in HA", route: "Stanze e gruppi / Confronto con le aree", previousTitle: "Aggiorna le stanze in Home Assistant", effect: "Simula senza applicare modifiche",
        title: "Simula le nuove aree in HA", description: "Mostra quali assegnazioni cambierebbero in Home Assistant seguendo le proposte di area.", category: "stanze", risk: "dry", simulation: true, action: "Simula", keywords: [serviceActionNames.apply_ha_area_suggestions, "Apply Alexa->HA dry-run", "aree"]},
      {service: "audit_alexa_yaml", task: "Verifica cosa HA espone ad Alexa", route: "Strumenti / Esposizione Alexa", previousTitle: "Verifica la configurazione di esposizione", effect: "Legge e salva un report",
        title: "Verifica la configurazione di esposizione", description: "Controlla quali dispositivi Home Assistant offre ad Alexa. Per sapere quali ha già aggiunto Alexa, leggi il catalogo.", category: "esposizione", risk: "ro", action: "Esegui controllo", keywords: ["Audit YAML", "yaml"]},
      {service: "build_yaml_editor", task: "Scegli cosa esporre o nascondere", route: "Strumenti / Esposizione Alexa", previousTitle: "Prepara le modifiche all'esposizione", effect: "Prepara un piano o un’anteprima",
        title: serviceActionNames.build_yaml_editor, description: "Elenca le voci di configurazione che puoi proporre di aggiungere o togliere.", category: "esposizione", risk: "dry", action: "Genera anteprima", keywords: ["YAML editor", "esposizione"]},
      {service: "build_alexa_yaml_plan", task: "Prepara le modifiche ad alexa.yaml", route: "Strumenti / Esposizione Alexa", previousTitle: "Prepara il piano di esposizione", effect: "Prepara un piano o un’anteprima",
        title: serviceActionNames.build_alexa_yaml_plan, description: "Propone cosa cambiare nel file alexa.yaml per scegliere quali dispositivi presentare ad Alexa.", category: "esposizione", risk: "dry", action: "Prepara piano", keywords: ["YAML plan", "esposizione"]},
      {service: "build_yaml_cleanup_plan", task: "Trova configurazioni obsolete", route: "Strumenti / Esposizione Alexa", previousTitle: "Prepara la pulizia dell'esposizione", effect: "Prepara un piano o un’anteprima",
        title: serviceActionNames.build_yaml_cleanup_plan, description: "Segnala voci che potrebbero essere obsolete e ne propone la rimozione dal file.", category: "esposizione", risk: "dry", action: "Prepara piano", keywords: ["YAML cleanup plan", "pulizia"]},
      {service: "build_semantic_yaml_plan", task: "Prepara l’esposizione delle luci composte", route: "Strumenti / Esposizione Alexa", previousTitle: "Prepara l'esposizione dei dispositivi composti", effect: "Prepara un piano o un’anteprima",
        title: serviceActionNames.build_semantic_yaml_plan, description: "Propone come presentare ad Alexa un unico dispositivo al posto dei suoi componenti separati.", category: "esposizione", risk: "dry", action: "Prepara piano", keywords: ["Semantic YAML plan", "composti"]},
      {service: "render_alexa_yaml", task: "Mostra il file di esposizione risultante", route: "Strumenti / Esposizione Alexa", previousTitle: "Mostra l'anteprima della configurazione", effect: "Prepara un piano o un’anteprima",
        title: serviceActionNames.render_alexa_yaml, description: "Mostra come diventerebbe il file alexa.yaml. Il file in uso resta invariato.", category: "esposizione", risk: "dry", action: "Genera anteprima", keywords: ["YAML preview", "anteprima"]},
      {service: "apply_alexa_yaml_plan", task: "Mostra le modifiche ad alexa.yaml", route: "Strumenti / Esposizione Alexa", previousTitle: "Mostra le righe da modificare", effect: "Simula senza applicare modifiche",
        title: "Mostra le modifiche ad alexa.yaml", description: "Leggi le righe da aggiungere o togliere a mano. ASM lascia intatto il file.", category: "esposizione", risk: "dry", simulation: true, action: "Simula", keywords: [serviceActionNames.apply_alexa_yaml_plan, "Simula la scrittura di alexa.yaml", "YAML apply dry-run", "applica"]},
      {service: "build_approved_yaml_plan", task: "Crea il piano con le sole voci scelte", route: "Strumenti / Esposizione Alexa", previousTitle: "Approva il piano di esposizione", effect: "Crea il piano dalla selezione",
        title: serviceActionNames.build_approved_yaml_plan, description: "Riunisce solo le voci che hai scelto per alexa.yaml. Riporta manualmente le righe nel file.", category: "esposizione", risk: "dry", availability: "Seleziona le proposte e scegli «Prepara il piano di esposizione» nella coda.", keywords: ["Approved yaml", "approvato"]},
      {service: "validate_policy", task: "Verifica le regole", route: "Strumenti / Regole e mappa", previousTitle: "Verifica le regole", effect: "Legge e salva un report",
        title: "Verifica le regole", description: "Controlla che le regole per ignorare alcuni avvisi siano scritte correttamente.", category: "regole", risk: "ro", action: "Esegui controllo", keywords: ["Policy check", "policy"]},
      {service: "build_policy_editor", task: "Rivedi le esclusioni", route: "Strumenti / Regole e mappa", previousTitle: "Rivedi le regole di esclusione", effect: "Prepara un piano o un’anteprima",
        title: "Rivedi le regole di esclusione", description: "Elenca i dispositivi che puoi proporre di escludere dai controlli. Restano visibili ad Alexa.", category: "regole", risk: "dry", action: "Genera anteprima", keywords: ["Policy editor", "policy"]},
      {service: "render_policy", task: "Mostra il file delle regole risultante", route: "Strumenti / Regole e mappa", previousTitle: "Mostra l'anteprima delle regole", effect: "Prepara un piano o un’anteprima",
        title: "Mostra l'anteprima delle regole", description: "Mostra come diventerebbe il file delle esclusioni.", category: "regole", risk: "dry", action: "Genera anteprima", keywords: ["Policy YAML", "policy"]},
      {service: "build_approved_policy_plan", task: "Scegli le regole per il piano", route: "Strumenti / Regole e mappa", previousTitle: "Prepara le regole approvate", effect: "Prepara un piano o un’anteprima",
        title: serviceActionNames.build_approved_policy_plan, description: "Apri le proposte e scegli quali regole inserire nel piano.", category: "regole", risk: "dry", action: "Scegli le regole", keywords: ["Approved policy", "policy"]},
      {service: "apply_policy", task: "Simula la scrittura delle regole", route: "Strumenti / Regole e mappa", previousTitle: "Applica le regole", effect: "Simula senza applicare modifiche",
        title: "Simula le regole di esclusione", description: "Verifica quali esclusioni cambierebbero nel file delle regole. Il file in uso resta invariato.", category: "regole", risk: "dry", simulation: true, action: "Simula", keywords: [serviceActionNames.apply_policy, "Policy apply dry-run", "policy"]},
      {service: "validate_semantic_policy", task: "Verifica le regole dei dispositivi composti", route: "Strumenti / Regole e mappa", previousTitle: "Verifica le regole dei dispositivi composti", effect: "Legge e salva un report",
        title: "Verifica le regole dei dispositivi composti", description: "Controlla le regole che collegano più componenti, per esempio un relè e una lampadina.", category: "regole", risk: "ro", action: "Esegui controllo", keywords: ["Semantic policy", "composti"]},
      {service: "render_semantic_policy", task: "Mostra le regole dei dispositivi composti", route: "Strumenti / Regole e mappa", previousTitle: "Mostra l'anteprima delle regole composte", effect: "Prepara un piano o un’anteprima",
        title: "Mostra l'anteprima delle regole composte", description: "Mostra come diventerebbe il file che descrive i componenti da usare insieme.", category: "regole", risk: "dry", action: "Genera anteprima", keywords: ["Semantic policy YAML", "composti"]},
      {service: "apply_semantic_policy", task: "Simula le regole dei dispositivi composti", route: "Strumenti / Regole e mappa", previousTitle: "Applica le regole dei dispositivi composti", effect: "Simula senza applicare modifiche",
        title: "Simula le regole dei dispositivi composti", description: "Mostra quali regole cambierebbero per i dispositivi composti. Il file in uso resta invariato.", category: "regole", risk: "dry", simulation: true, action: "Simula", keywords: [serviceActionNames.apply_semantic_policy, "Semantic policy dry-run", "composti"]},
      {service: "audit_complex_devices", task: "Trova dispositivi con più funzioni", route: "Dispositivi / Luci composte", previousTitle: "Analizza i dispositivi con più funzioni", effect: "Legge e salva un report",
        title: "Analizza i dispositivi con più funzioni", description: "Cerca dispositivi che offrono più funzioni e potrebbero aver bisogno di regole specifiche.", category: "compat", risk: "ro", action: "Esegui controllo", keywords: ["policy device", "complessi"]},
      {service: "build_semantic_device_model", task: "Mostra i componenti collegati", route: "Dispositivi / Luci composte", previousTitle: "Analizza la struttura dei dispositivi composti", effect: "Legge e salva un report",
        title: "Analizza la struttura dei dispositivi composti", description: "Mostra quali componenti formano un unico dispositivo e quale funzione svolge ciascuno.", category: "compat", risk: "ro", action: "Genera report", keywords: ["Semantic model", "composti"]},
      {service: "build_master_feature_wizard", task: "Controlla gli abbinamenti esistenti", route: "Dispositivi / Luci composte", previousTitle: "Rivedi le luci composte", effect: "Prepara un piano o un’anteprima",
        title: serviceActionNames.build_master_feature_wizard, description: "Controlla gli abbinamenti già configurati tra i relè di alimentazione e le lampadine.", category: "compat", risk: "dry", action: "Genera anteprima", keywords: ["master wizard", "funzione principale"]},
      {service: "build_master_feature_create_plan", task: "Prepara il codice per relè e lampadina", route: "Dispositivi / Luci composte", previousTitle: "Crea una luce composta", effect: "Genera YAML da installare a parte",
        title: serviceActionNames.build_master_feature_create_plan, description: "Prepara il codice per controllare un relè e una lampadina come una sola luce. Non installa la luce.", category: "compat", risk: "dry", action: "Scegli le entità", keywords: ["Crea una luce composta", "Create master", "funzione principale", "Matter", "lampadina", "luce composta", "relè"]},
      {service: "build_native_discovery_preview", task: "Simula i dispositivi presentati ad Alexa", route: "Strumenti / Ricerca e compatibilità", previousTitle: "Anteprima dei dispositivi per Alexa", effect: "Prova senza azionare dispositivi",
        title: "Anteprima dei dispositivi per Alexa", description: "Mostra quali dispositivi verrebbero presentati ad Alexa, senza avviare la ricerca.", category: "compat", risk: "ro", action: "Genera anteprima", keywords: ["Native preview", "nativa"]},
      {service: "build_native_state_report_preview", task: "Simula gli stati riportati ad Alexa", route: "Strumenti / Ricerca e compatibilità", previousTitle: "Stato dei dispositivi visti da Alexa", effect: "Prova senza azionare dispositivi",
        title: "Stato dei dispositivi visti da Alexa", description: "Simula gli stati che Alexa potrebbe ricevere, per esempio se una luce è accesa.", category: "compat", risk: "ro", action: "Genera report", keywords: ["Native state", "nativa"]},
      {service: "build_native_readiness_report", task: "Controlla quali funzioni sono implementate", route: "Strumenti / Ricerca e compatibilità", previousTitle: "Verifica la prontezza dell'integrazione", effect: "Legge e salva un report",
        title: "Verifica la prontezza dell'integrazione", description: "Verifica quali funzioni sono previste per rispondere alle richieste di Alexa. La prova è locale.", category: "compat", risk: "ro", action: "Esegui controllo", keywords: ["Native readiness", "nativa"]},
      {service: "build_native_directive_plan", task: "Simula i comandi ricevuti da Alexa", route: "Strumenti / Ricerca e compatibilità", previousTitle: "Prova i comandi dell'integrazione", effect: "Prova senza azionare dispositivi",
        title: "Prova i comandi dell'integrazione", description: "Mostra come verrebbe gestita una richiesta di Alexa senza inviarla al dispositivo.", category: "compat", risk: "ro", action: "Genera report", keywords: ["Native directives", "nativa"]},
      {service: "build_native_handler_fixtures", task: "Genera dati sintetici per i test", route: "Strumenti / Ricerca e compatibilità", previousTitle: "Dati di test compatibilità", effect: "Legge e salva un report",
        title: "Dati di test compatibilità", description: "Prepara esempi di richieste per chi sviluppa e verifica la compatibilità con Alexa.", category: "compat", risk: "ro", action: "Genera report", keywords: ["Native fixtures", "nativa"]},
      {service: "build_native_dispatch_dry_run", task: "Simula il percorso di un comando", route: "Strumenti / Ricerca e compatibilità", previousTitle: "Prova l'instradamento dei comandi", effect: "Prova senza azionare dispositivi",
        title: "Prova l'instradamento dei comandi", description: "Mostra come una richiesta di Alexa verrebbe tradotta in un comando di Home Assistant.", category: "compat", risk: "ro", action: "Esegui controllo", keywords: ["Native dispatch", "nativa"]},
      {service: "export_report", format: "csv", task: "Esporta l’ultimo confronto Alexa e HA in CSV", route: "Attività / Confronti e report", previousTitle: "Esporta l'ultimo report in CSV", effect: "Crea un file locale",
        title: "Esporta il confronto Alexa e HA in CSV", description: "Salva in Home Assistant l’ultimo confronto in un file CSV da aprire con un foglio di calcolo.", category: "report", risk: "ro", action: "Esporta in CSV", keywords: ["Export CSV", "esporta"]},
      {service: "export_report", format: "markdown", task: "Esporta l’ultimo confronto Alexa e HA in Markdown", route: "Attività / Confronti e report", previousTitle: "Esporta l'ultimo report in Markdown", effect: "Crea un file locale",
        title: "Esporta il confronto Alexa e HA in Markdown", description: "Salva in Home Assistant l’ultimo confronto in un file di testo Markdown.", category: "report", risk: "ro", action: "Esporta in Markdown", keywords: ["Export MD", "esporta"]},
      {service: "prune_reports", task: "Mostra quali report verrebbero rimossi", route: "Attività / Confronti e report", previousTitle: "Ripulisci i report più vecchi", effect: "Simula senza applicare modifiche",
        title: "Mostra quali report verrebbero rimossi", description: "Elenca i report più vecchi che la pulizia rimuoverebbe. Tutti i file restano al loro posto.", category: "report", risk: "dry", simulation: true, action: "Simula", keywords: ["Ripulisci i report più vecchi", "Prune report dry-run", "pulizia"]},
      {service: "build_repair_plan", task: "Prepara le correzioni", route: "Attività / Piani e modifiche", previousTitle: "Prepara un piano di correzione", effect: "Prepara un piano o un’anteprima",
        title: serviceActionNames.build_repair_plan, description: "Analizza i problemi rilevati e propone interventi senza applicarli.", category: "modifiche", risk: "dry", action: "Prepara piano", keywords: ["Repair plan", "correzione"]},
      {service: "apply_repair_plan", task: "Simula il piano di correzione", route: "Attività / Piani e modifiche", previousTitle: "Applica il piano di correzione", effect: "Simula senza applicare modifiche",
        title: "Simula il piano di correzione", description: "Mostra quali correzioni del piano si potrebbero eseguire e quali resterebbero bloccate.", category: "modifiche", risk: "dry", simulation: true, action: "Simula", keywords: [serviceActionNames.apply_repair_plan, "Repair dry-run", "correzione"]},
      {service: "build_autofix_plan", task: "Trova correzioni raggruppabili", route: "Attività / Piani e modifiche", previousTitle: "Prepara le correzioni automatiche", effect: "Prepara un piano o un’anteprima",
        title: serviceActionNames.build_autofix_plan, description: "Riunisce le correzioni che puoi esaminare insieme. Controlla ogni proposta prima di decidere.", category: "modifiche", risk: "dry", action: "Prepara piano", keywords: ["Autofix plan", "correzioni"]},
      {service: "apply_autofix_plan", task: "Simula le correzioni selezionate", route: "Attività / Piani e modifiche", previousTitle: "Applica le correzioni selezionate", effect: "Simula senza applicare modifiche",
        title: "Simula le correzioni selezionate", description: "Mostra come cambierebbero i dispositivi con le correzioni proposte.", category: "modifiche", risk: "dry", simulation: true, action: "Simula", keywords: [serviceActionNames.apply_autofix_plan, "Autofix dry-run", "correzioni"]},
      {service: "rollback_apply_report", task: "Simula il ripristino da un report", route: "Attività / Confronti e report", previousTitle: "Simula il ripristino da un report", effect: "Prova senza azionare dispositivi",
        title: serviceActionNames.rollback_apply_report, description: "Controlla quali modifiche già eseguite potresti annullare a partire da un report. Il ripristino resta una simulazione.", category: "modifiche", risk: "dry", action: "Scegli report", keywords: ["Rollback dry-run", "ripristina"]},
      {service: "rename_endpoint", task: "Rinomina su Alexa", route: "Dispositivi / Nome e duplicati", previousTitle: "Rinomina il dispositivo Alexa", effect: "Modifica Alexa dopo conferma",
        title: serviceActionNames.rename_endpoint, description: "Cambia il nome usato da Alexa. Il nome in Home Assistant resta invariato.", category: "modifiche", risk: "mut", availability: DEVICE_CHANGE_NOTE, keywords: ["rinomina", "cambia nome"]},
      {service: "rename_group", task: "Rinomina il gruppo su Alexa", route: "Stanze e gruppi / Membri", previousTitle: "Rinomina il gruppo Alexa", effect: "Modifica Alexa dopo conferma",
        title: serviceActionNames.rename_group, description: "Cambia il nome di una stanza o di un gruppo su Alexa mantenendo i dispositivi assegnati.", category: "modifiche", risk: "mut", availability: "Apri Stanze e scegli «Rinomina un gruppo Alexa». Controlla l’anteprima prima di confermare.", keywords: ["rinomina", "stanza", "cambia nome"]},
      {service: "delete_endpoint", task: "Eliminazione dal catalogo Alexa", route: "Strumenti / Operazioni riservate a HA", previousTitle: "Rimuovi il dispositivo da Alexa", effect: "Solo servizio HA",
        title: serviceActionNames.delete_endpoint, description: "Elimina il dispositivo scelto dall'account Alexa. ASM non può ripristinarlo.", category: "modifiche", risk: "mut", availability: "Solo servizio HA. Per eliminare il dispositivo serve il servizio di Home Assistant indicato nei dettagli.", keywords: ["elimina"]},
      {service: "delete_group", task: "Eliminazione di una stanza Alexa", route: "Strumenti / Operazioni riservate a HA", previousTitle: "Rimuovi la stanza Alexa", effect: "Anteprima dal piano, esecuzione solo in HA",
        title: serviceActionNames.delete_group, description: "Elimina la stanza o il gruppo scelto in Alexa. ASM non può ripristinarlo.", category: "modifiche", risk: "dry", availability: "Solo anteprima se il piano contiene la proposta. Per eliminare il gruppo serve il servizio di Home Assistant indicato nei dettagli.", keywords: ["elimina", "stanza"]},
      {service: "add_endpoint_to_group", task: "Aggiungi alla stanza mantenendo le altre", route: "Dispositivi / Stanza Alexa", previousTitle: "Aggiungi il dispositivo alla stanza", effect: "Modifica Alexa dopo conferma",
        title: serviceActionNames.add_endpoint_to_group, description: "Aggiunge il dispositivo alla stanza scelta senza toglierlo dalle altre.", category: "modifiche", risk: "mut", availability: DEVICE_CHANGE_NOTE, keywords: ["stanza", "assegna"]},
      {service: "remove_endpoint_from_group", task: "Togli solo da questa stanza", route: "Dispositivi / Stanza Alexa", previousTitle: "Togli il dispositivo dalla stanza", effect: "Modifica Alexa dopo conferma",
        title: serviceActionNames.remove_endpoint_from_group, description: "Toglie il dispositivo dalla stanza scelta. Resta nel catalogo Alexa e negli altri gruppi.", category: "modifiche", risk: "mut", availability: DEVICE_CHANGE_NOTE, keywords: ["stanza", "rimuovi dalla stanza"]}
    ];

    function servicePayloadFor(service, preset, format) {
      const data = {};
      if (service === "audit_alexa_to_ha" && preset === "ha") {
        data.manufacturer = "Home Assistant";
        data.include_external = false;
      }
      if (service === "audit_alexa_to_ha" && preset === "all") {
        data.include_external = true;
      }
      if (service === "build_room_sync_plan" && preset === "external") {
        data.include_external = true;
        data.include_empty_groups = false;
      }
      if (service === "export_report") {
        data.report_prefix = "audit_alexa_to_ha";
        data.format = format || "csv";
      }
      if (service === "sync_rooms_from_ha_areas") {
        data.manufacturer = "Home Assistant";
        data.remove_wrong_groups = false;
      }
      if (service === "suggest_ha_areas_from_alexa") {
        data.manufacturer = "Home Assistant";
      }
      if (service === "build_voice_surface_report") {
        data.include_external = true;
      }
      if (service === "build_voice_command_report") {
        data.include_external = true;
      }
      if (service === "build_homeless_triage") {
        data.include_external = true;
      }
      if (service === "build_rename_advisor") {
        data.manufacturer = "Home Assistant";
        data.include_external = false;
      }
      return data;
    }

    function toolSearchText(value) {
      return String(value).normalize("NFD").replace(/[\u0300-\u036f]/g, "")
        .replace(/[’‘]/g, "'").toLowerCase();
    }

    function toolEntryMatches(entry) {
      if (state.toolCategory !== "all" && entry.category !== state.toolCategory) return false;
      if (state.toolRisk !== "all" && entry.risk !== state.toolRisk) return false;
      const query = toolSearchText(state.toolSearch.trim());
      if (!query) return true;
      const categoryLabel = (toolCategories.find(c => c[0] === entry.category) || ["", ""])[1];
      const haystack = toolSearchText([entry.title, entry.description, entry.service, categoryLabel, entry.action, entry.simulation ? "simulazione" : ""]
        .concat(entry.keywords || [], entry.previousTitle, entry.task, entry.route)
        .join(" "));
      return query.split(/\s+/).every(part => haystack.includes(part));
    }

    function visibleToolEntries() {
      return toolCatalog.filter(toolEntryMatches);
    }

    function toolFilterChip(label, active, onClick) {
      const button = document.createElement("button");
      button.type = "button";
      button.textContent = label;
      button.setAttribute("aria-pressed", String(active));
      if (active) button.className = "primary";
      button.addEventListener("click", onClick);
      return button;
    }

    function renderToolControls() {
      const categoryWrap = document.getElementById("tool-category-filters");
      const riskWrap = document.getElementById("tool-risk-filters");
      const countEl = document.getElementById("tool-count");
      if (!categoryWrap || !riskWrap || !countEl) return;
      categoryWrap.replaceChildren();
      riskWrap.replaceChildren();
      const rerender = () => { renderToolControls(); renderToolCards(); };
      categoryWrap.appendChild(toolFilterChip("Tutti", state.toolCategory === "all", () => { state.toolCategory = "all"; rerender(); }));
      for (const [key, label] of toolCategories) {
        categoryWrap.appendChild(toolFilterChip(label, state.toolCategory === key, () => {
          state.toolCategory = state.toolCategory === key ? "all" : key;
          rerender();
        }));
      }
      for (const [key, label] of toolRiskFilters) {
        riskWrap.appendChild(toolFilterChip(label, state.toolRisk === key, () => {
          state.toolRisk = key;
          rerender();
        }));
      }
      const entries = visibleToolEntries();
      const services = new Set(entries.map(entry => entry.service)).size;
      countEl.textContent = services === 1 ? "1 servizio" : services + " servizi";
      if (services !== entries.length) countEl.textContent += " · " + entries.length + " varianti";
    }

    function toolCardEl(entry) {
      const card = document.createElement("div");
      card.className = "tool-card" + (entry.risk === "mut" ? " tool-card-mut" : "");
      const head = document.createElement("div");
      head.className = "tool-card-head";
      const title = document.createElement("span");
      title.className = "tool-card-title";
      title.textContent = entry.title || entry.service;
      const badge = document.createElement("span");
      const riskInfo = toolRiskBadges[entry.risk] || toolRiskBadges.ro;
      badge.className = "risk-badge " + riskInfo.cls;
      badge.textContent = entry.simulation ? "SIMULAZIONE" : riskInfo.label;
      head.append(title, badge);
      const desc = document.createElement("p");
      desc.className = "tool-card-desc";
      desc.textContent = entry.description || "";
      const meta = document.createElement("details");
      meta.className = "tool-card-meta";
      meta.appendChild(guidedText("summary", "Dettagli del servizio Home Assistant"));
      const categoryLabel = (toolCategories.find(c => c[0] === entry.category) || ["", ""])[1];
      const chip = document.createElement("span");
      chip.className = "lchip";
      chip.textContent = categoryLabel;
      const code = document.createElement("code");
      code.textContent = entry.service;
      meta.append(chip, code);
      const foot = document.createElement("div");
      foot.className = "tool-card-foot";
      if (entry.availability) {
        const note = document.createElement("p");
        note.className = "tool-availability muted";
        note.textContent = toolRequirement(entry);
        foot.appendChild(note);
      } else {
        const button = document.createElement("button");
        button.type = "button";
        button.textContent = entry.action;
        button.addEventListener("click", () => {
          runAction(entry.service, servicePayloadFor(entry.service, entry.preset, entry.format))
            .catch(err => setStatus(String(err), "bad"));
        });
        foot.appendChild(button);
      }
      card.dataset.tool = toolKey(entry);
      card.tabIndex = -1;
      card.append(head, desc);
      if (!entry.availability) card.appendChild(guidedText("p", toolRequirement(entry), "tool-requirement muted"));
      card.append(meta, foot);
      return card;
    }

    function renderToolCards() {
      const wrap = document.getElementById("tool-cards");
      if (!wrap) return;
      wrap.replaceChildren();
      const entries = visibleToolEntries();
      renderWorkspaceIndex(entries);
      if (!entries.length) {
        const empty = document.createElement("p");
        empty.className = "muted";
        empty.textContent = "Nessuno strumento corrisponde ai filtri selezionati.";
        wrap.appendChild(empty);
        return;
      }
      const filtered = state.toolSearch.trim() !== "" || state.toolCategory !== "all" || state.toolRisk !== "all";
      if (filtered) {
        const grid = document.createElement("div");
        grid.className = "tool-cards";
        for (const entry of entries) grid.appendChild(toolCardEl(entry));
        wrap.appendChild(grid);
        return;
      }
      for (const [key, label, description] of toolCategories) {
        const groupEntries = entries.filter(entry => entry.category === key);
        if (!groupEntries.length) continue;
        const group = document.createElement("details");
        group.className = "tool-group" + (key === "modifiche" ? " tool-group-mut" : "");
        group.open = !!state.toolGroupOpen[key];
        group.addEventListener("toggle", () => { state.toolGroupOpen[key] = group.open; });
        const summary = document.createElement("summary");
        const summaryTitle = document.createElement("span");
        summaryTitle.className = "tool-group-title";
        summaryTitle.textContent = label;
        const summaryCount = document.createElement("span");
        summaryCount.className = "tool-group-count";
        summaryCount.textContent = groupEntries.length === 1 ? "1 voce" : groupEntries.length + " voci";
        summary.append(summaryTitle, summaryCount);
        const groupDesc = document.createElement("p");
        groupDesc.className = "tool-group-desc muted";
        groupDesc.textContent = description;
        const grid = document.createElement("div");
        grid.className = "tool-cards";
        for (const entry of groupEntries) grid.appendChild(toolCardEl(entry));
        group.append(summary, groupDesc, grid);
        wrap.appendChild(group);
      }
    }

    function authFetch(url, options = {}) {
      const frame = window.frameElement;
      if (typeof frame?.asmFetch !== "function") {
        throw new PanelReadError("Apri Alexa Surface Manager dalla barra laterale di Home Assistant.");
      }
      return frame.asmFetch(url, options);
    }

    async function readJson(response) {
      const text = await response.text();
      if (!text) return {};
      try {
        return JSON.parse(text);
      } catch (_) {
        return {error: text};
      }
    }

    class PanelReadError extends Error {
      toString() { return this.message; }
    }

    async function openPanel() {
      const retry = document.getElementById("panel-retry");
      if (retry.disabled) return;
      const retrying = !retry.hidden;
      retry.disabled = true;
      const title = document.getElementById("panel-start-title");
      const help = document.getElementById("panel-start-help");
      title.textContent = "Apertura del pannello…";
      help.textContent = "Leggo i dati salvati in Home Assistant.";
      const controller = new AbortController();
      const timer = setTimeout(() => controller.abort(), 20000);
      try {
        await loadData(controller.signal);
        document.getElementById("panel-start").hidden = true;
        document.body.removeAttribute("data-starting");
        if (retrying) {
          const first = document.querySelector("#guided-start .home-actions :is(a,button):not(:disabled)");
          (first?.getClientRects().length ? first : document.getElementById("workspace-toggle")).focus();
        }
      } catch (error) {
        title.textContent = "Il pannello non si è aperto";
        help.textContent = error instanceof PanelReadError ? error.message
          : "Home Assistant non ha risposto correttamente. Controlla la connessione e riprova.";
        retry.hidden = false;
      } finally {
        clearTimeout(timer);
        retry.disabled = false;
      }
    }

    let panelRead = 0;
    async function loadData(signal) {
      const read = ++panelRead;
      setStatus("Carico i report disponibili…");
      const response = await authFetch("/api/alexa_surface_manager/panel-data", {signal});
      if (read !== panelRead) return;
      if (!response.ok) {
        const cause = {
          401: "Accedi di nuovo a Home Assistant con un account amministratore.",
          403: "Per questo pannello serve un amministratore di Home Assistant.",
          404: "ASM non è disponibile. Controlla l’integrazione in Dispositivi e servizi.",
          409: "Controlla la cartella dei report nelle opzioni di ASM. Scegli una cartella privata fuori da www, poi riprova."
        };
        throw new PanelReadError(cause[response.status] || "Home Assistant non riesce a caricare il pannello. Riprova tra poco.");
      }
      const data = await readJson(response);
      if (read !== panelRead) return;
      // An expired session or proxy can return an HTML login page with HTTP 200.
      if (!data?.reports || typeof data.reports !== "object" || Array.isArray(data.reports) || data.error) {
        throw new PanelReadError("La risposta di Home Assistant è incompleta. Verifica di aver effettuato l’accesso e riprova.");
      }
      const previous = overviewReport(state.data, "inventory");
      state.data = data;
      state.analysisNotice = "";
      if (state.catalogRequested || state.deviceBusy || state.renameBusy || queueBusy) await ensureInventoryPages(previous);
      if (read !== panelRead) return;
      buildRows();
      buildInsightRows();
      buildSyncRows();
      buildPlanRows();
      buildApplyRows();
      buildHistoryRows();
      reconcileQueueWithPlanRows();
      render();
      setStatus(state.interruptedQueue || "", state.interruptedQueue ? "warn" : "");
    }

    function buildRows() {
      const audit = state.data?.reports?.audit_alexa_to_ha || {};
      const data = audit.data || {};
      const names = [
        "ha_area_mismatches",
        "ha_area_missing",
        "ha_entity_missing",
        "external_endpoints_in_rooms",
        "unknown_members",
        "homeless_endpoints",
        "ignored_homeless_endpoints",
        "empty_groups",
        "meta_groups"
      ];
      state.rows = [];
      for (const name of names) {
        for (const row of data[name] || []) {
          state.rows.push(normalizeRow(name, row));
        }
      }
    }

    function buildInsightRows() {
      state.insightRows = [];
      buildDiffRows();
      buildSessionRows();
      buildPostDiscoveryRows();
      buildAttentionRows();
      buildVoiceReadyRows();
      buildRoomHealthRows();
      buildRoomMembershipRows();
      buildRoomAssignmentRows();
      buildComplexDeviceRows();
      buildMasterFeatureWizardRows();
      buildMasterFeatureCreateRows();
      buildNativeDiscoveryRows();
      buildNativeStateRows();
      buildNativeReadinessRows();
      buildNativeDirectiveRows();
      buildNativeFixtureRows();
      buildNativeDispatchRows();
      buildVoiceSurfaceRows();
      buildVoiceCommandRows();
      buildHomelessTriageRows();
      buildRenameAdvisorRows();
      buildPolicyValidationRows();
      buildPolicyEditorRows();
      buildSemanticPolicyRows();
      buildAlexaYamlRows();
    }

    function buildDiffRows() {
      const diff = state.data?.reports?.diff_inventory || {};
      const data = diff.data || {};
      const sections = [
        "endpoints_added",
        "endpoints_removed",
        "endpoints_renamed",
        "endpoints_changed",
        "groups_added",
        "groups_removed",
        "groups_renamed",
        "groups_changed",
        "memberships_added",
        "memberships_removed",
        "endpoint_room_changes"
      ];
      for (const section of sections) {
        for (const row of data[section] || []) {
          state.insightRows.push(normalizeDiffRow(section, row));
        }
      }
    }

    function buildSessionRows() {
      const report = state.data?.reports?.check_alexa_session;
      if (!report?.available) return;
      const failed = reportHasFailure(report);
      const observationStatus = String(report.observation?.status || "").toLowerCase();
      const verified = !failed && (report.observation?.ok === true || ["ok", "success"].includes(observationStatus));
      const item = resolveSessionItem(report);
      state.insightRows.push({
        area: "Sessione Alexa", category: "session", status: failed ? "failed" : verified ? "ok" : "review",
        name: failed ? item.title : verified ? "Ultimo controllo riuscito" : "Esito della verifica non determinabile",
        entity: "", manufacturer: "", detail: (failed ? item.desc : verified
          ? "La sessione ha consentito il controllo dell'inventario."
          : "Il report non contiene un esito esplicito: la presenza del file non prova che il controllo sia riuscito.")
          + " Tentativo del " + resolveReportDate(report)
      });
    }

    function buildPostDiscoveryRows() {
      const report = state.data?.reports?.build_post_discovery_drift || {};
      for (const row of report.data?.rows || []) {
        state.insightRows.push({
          area: "Differenze rilevate",
          category: "post_discovery",
          status: row.status || report.data?.status || "post_discovery",
          name: row.detail || row.status || "",
          entity: "drift=" + (row.drift_total ?? report.counts?.drift_total ?? 0),
          manufacturer: row.severity || report.data?.status || "",
          detail: [row.discovery_path, row.diff_path].filter(Boolean).join(" | ")
        });
      }
    }

    function buildVoiceReadyRows() {
      const report = state.data?.reports?.build_voice_ready_report || {};
      const data = report.data || {};
      for (const row of data.rows || []) {
        state.insightRows.push({
          area: "Stato comandi vocali",
          category: "voice_ready",
          status: row.status || row.severity || "voice_ready",
          name: row.source || "",
          entity: "count=" + (row.count ?? 0),
          manufacturer: row.severity || "",
          detail: (row.source_file ? row.source_file + " - " : "") + (row.detail || "")
        });
      }
      const runner = state.data?.reports?.run_voice_ready_check || {};
      for (const row of Array.isArray(runner.data?.results) ? runner.data.results : []) {
        if (!row) continue;
        state.insightRows.push({
          area: "Analisi nomi e stanze",
          category: "voice_ready",
          status: row.status || "step",
          name: readableActionName(row.service) || row.service || "",
          entity: "",
          manufacturer: readableStatus(row.status),
          detail: readableReason(row.reason) || (row.blocked_by ? "Dipende da " + row.blocked_by : row.error)
            || ((row.started_at || "") + " → " + (row.finished_at || ""))
        });
      }
    }

    function buildAttentionRows() {
      const canonical = canonicalAttention(state.data);
      if (canonical) {
        for (const finding of canonical.findings) {
          const item = canonicalResolveItem(finding, canonical);
          state.insightRows.push({area: finding.scope === "current" ? "Problemi attuali" : finding.scope === "history" ? "Storico" : "Informazioni",
            category: "attention", status: finding.scope === "current" ? finding.severity : finding.scope,
            name: item.title, entity: item.object, manufacturer: "",
            detail: item.desc + " · " + item.evidence, raw: finding});
        }
        return;
      }
      const report = state.data?.reports?.build_attention_report || {};
      const data = report.data || {};
      for (const row of data.rows || []) {
        const action = row.action || {};
        state.insightRows.push({
          area: "Prossime azioni",
          category: "attention",
          status: row.status || row.severity || "attention",
          name: (row.priority ? row.priority + " - " : "") + (action.label || row.source || ""),
          entity: "count=" + (row.count ?? 0),
          manufacturer: row.severity || "",
          detail: [
            row.source || "",
            action.service ? "service=" + action.service : "",
            action.detail || row.detail || "",
            row.source_file || ""
          ].filter(Boolean).join(" - ")
        });
      }
      for (const action of data.quick_actions || []) {
        state.insightRows.push({
          area: "Prossime azioni",
          category: "attention",
          status: action.severity || "quick_action",
          name: action.label || action.service || "",
          entity: action.service || "",
          manufacturer: action.dry_run_first ? "dry-run first" : "",
          detail: action.first_status || ""
        });
      }
    }

    function buildRoomHealthRows() {
      const rooms = state.data?.reports?.list_rooms || {};
      const data = rooms.data || {};
      for (const row of data.empty_groups || []) {
        state.insightRows.push({
          area: "Stanze",
          category: "rooms",
          status: "empty_group",
          name: row.name || "",
          entity: "",
          manufacturer: "",
          detail: "Gruppo Alexa vuoto"
        });
      }
      for (const name of data.duplicate_group_names || []) {
        state.insightRows.push({
          area: "Stanze",
          category: "rooms",
          status: "duplicate_group",
          name,
          entity: "",
          manufacturer: "",
          detail: "Nome stanza duplicato"
        });
      }
    }

    function buildRoomMembershipRows() {
      const report = state.data?.reports?.build_room_membership_editor || {};
      const data = report.data || {};
      for (const group of data.groups || []) {
        state.insightRows.push({
          area: "Room membership",
          category: "rooms",
          status: group.is_empty ? "empty_group" : "room_membership",
          name: group.name || "",
          entity: "",
          manufacturer: "",
          detail: [
            "members: " + (group.member_count ?? 0),
            "child groups: " + (group.child_group_count ?? 0),
            group.power_state ? "power: " + group.power_state : "",
            "on/off/unknown: " + [group.devices_on ?? 0, group.devices_off ?? 0, group.devices_unknown ?? 0].join("/")
          ].filter(Boolean).join(" | ")
        });
      }
      for (const row of data.rows || []) {
        const endpoint = row.endpoint || {};
        const member = row.member || {};
        state.insightRows.push({
          area: row.group_name || "Room membership",
          category: "rooms",
          status: row.status || "member",
          name: row.member_name || endpoint.name || member.member_name || "",
          entity: row.entity_id || endpoint.entity_id || "",
          manufacturer: row.manufacturer || endpoint.manufacturer || member.manufacturer || "",
          detail: [
            (endpoint.display_categories || member.display_categories || []).join(", "),
            endpoint.model || member.model || "",
            row.can_remove ? "remove action available" : ""
          ].filter(Boolean).join(" | ")
        });
      }
    }

    function buildRoomAssignmentRows() {
      const report = state.data?.reports?.build_room_assignment_editor || {};
      const data = report.data || {};
      for (const row of data.rows || []) {
        state.insightRows.push({
          area: row.desired_alexa_room || row.ha_area || "Assegna stanze",
          category: "rooms",
          status: row.status || "room_assignment",
          name: row.name || "",
          entity: row.entity_id || "",
          manufacturer: row.manufacturer || "",
          detail: [
            "attuale: " + ((row.current_groups || []).join(", ") || "nessuna"),
            row.desired_alexa_room ? "desiderata: " + row.desired_alexa_room : "",
            (row.suggested_actions || []).length ? "azioni: " + row.suggested_actions.length : "",
            (row.reasons || []).join(", ")
          ].filter(Boolean).join(" | ")
        });
      }
    }

    function buildComplexDeviceRows() {
      const complex = state.data?.reports?.audit_complex_devices || {};
      const data = complex.data || {};
      for (const row of data.duplicate_logical_devices || []) {
        const haCount = (row.home_assistant_endpoints || []).length;
        const externalCount = (row.external_endpoints || []).length;
        const actionCount = (row.suggested_actions || []).length;
        const externalRooms = (row.external_room_memberships || [])
          .flatMap(item => item.memberships || [])
          .map(item => item.group_name || "")
          .filter(Boolean);
        state.insightRows.push({
          area: "Device complessi",
          category: "complex",
          status: actionCount ? "wrapper_policy_review" : "duplicate_logical_device",
          name: row.normalized_name || "",
          entity: "",
          manufacturer: "Home Assistant + esterni",
          detail: "HA " + haCount + ", esterni " + externalCount + ", azioni " + actionCount
            + (externalRooms.length ? " - stanze esterne: " + [...new Set(externalRooms)].join(", ") : "")
            + " - " + (row.reason || "")
        });
      }
      for (const row of data.color_capable_policy || []) {
        const endpoint = row.endpoint || {};
        state.insightRows.push({
          area: "Color/CCT",
          category: "color",
          status: row.policy || "color_capable",
          name: endpoint.name || "",
          entity: endpoint.entity_id || "",
          manufacturer: row.manufacturer || endpoint.manufacturer || "",
          detail: (row.risk ? "risk " + row.risk + " - " : "") + (row.reason || "")
        });
      }
      const semantic = state.data?.reports?.build_semantic_device_model || {};
      for (const row of semantic.data?.rows || []) {
        const rawEntities = row.raw_entities || [];
        const failedRules = (row.rules || []).filter(rule => rule.status === "fail").map(rule => rule.rule);
        const warningRules = (row.rules || []).filter(rule => rule.status === "warn").map(rule => rule.rule);
        const detailParts = [
          "raw: " + rawEntities.join(", "),
          row.master_memberships?.length ? "stanze: " + row.master_memberships.map(item => item.group_name || "").filter(Boolean).join(", ") : "senza stanza",
          failedRules.length ? "fail: " + failedRules.join(", ") : "",
          warningRules.length ? "warn: " + warningRules.join(", ") : ""
        ].filter(Boolean);
        state.insightRows.push({
          area: "Modello dispositivi",
          category: "semantic",
          status: row.status || "semantic",
          name: row.name || row.master_entity || "",
          entity: row.master_entity || "",
          manufacturer: (row.supported_features || []).join(", "),
          detail: detailParts.join(" | ")
        });
      }
    }

    function buildMasterFeatureWizardRows() {
      const report = state.data?.reports?.build_master_feature_wizard || {};
      const data = report.data || {};
      for (const row of data.rows || []) {
        const steps = row.steps || [];
        const warnSteps = steps.filter(step => step.status === "warn" || step.status === "fail");
        const power = row.power_entities || [];
        const features = row.feature_entities || [];
        const detailParts = [
          power.length ? "power: " + power.join(", ") : "power mancante",
          features.length ? "feature: " + features.join(", ") : "feature mancante",
          "steps: " + steps.filter(step => step.status === "pass").length + "/" + steps.length,
          warnSteps.length ? "review: " + warnSteps.map(step => step.key || step.label || "").filter(Boolean).join(", ") : "",
          (row.next_actions || []).length ? "azioni: " + row.next_actions.length : ""
        ].filter(Boolean);
        state.insightRows.push({
          area: row.area || "Funzione principale",
          category: "master_wizard",
          status: row.status || "master_feature",
          name: row.name || row.master_entity || "",
          entity: row.recommended_voice_endpoint || row.master_entity || "",
          manufacturer: (row.supported_features || []).join(", "),
          detail: detailParts.join(" | ")
        });
      }
    }

    function buildMasterFeatureCreateRows() {
      const report = state.data?.reports?.build_master_feature_create_plan || {};
      const data = report.data || {};
      for (const row of data.rows || []) {
        const detailParts = [
          row.power_entity ? "power: " + row.power_entity : "power mancante",
          row.feature_entity ? "feature: " + row.feature_entity : "feature mancante",
          (row.supported_features || []).length ? "features: " + row.supported_features.join(", ") : "",
          (row.errors || []).length ? "errori: " + row.errors.join(", ") : "",
          (row.warnings || []).length ? "warn: " + row.warnings.join(", ") : "",
          (row.suggested_actions || []).length ? "azioni: " + row.suggested_actions.length : ""
        ].filter(Boolean);
        state.insightRows.push({
          area: row.area || "Crea funzione principale",
          category: "master_create",
          status: row.status || "master_feature_create",
          name: row.name || row.master_entity || "",
          entity: row.master_entity || "",
          manufacturer: (row.supported_features || []).join(", "),
          detail: detailParts.join(" | ")
        });
      }
    }

    function buildNativeDiscoveryRows() {
      const report = state.data?.reports?.build_native_discovery_preview || {};
      const data = report.data || {};
      for (const row of data.rows || []) {
        const capabilities = row.capabilities || [];
        const warnings = row.warnings || [];
        const detailParts = [
          row.source ? "source: " + row.source : "",
          capabilities.length ? "cap: " + capabilities.join(", ") : "",
          warnings.length ? "warn: " + warnings.join(", ") : "",
          row.reason || ""
        ].filter(Boolean);
        state.insightRows.push({
          area: "Compatibilità Alexa",
          category: "native",
          status: row.status || "native_discovery_preview",
          name: row.name || row.entity_id || "",
          entity: row.entity_id || "",
          manufacturer: row.display_category || row.domain || "",
          detail: detailParts.join(" | ")
        });
      }
    }

    function buildNativeStateRows() {
      const report = state.data?.reports?.build_native_state_report_preview || {};
      const data = report.data || {};
      for (const row of data.rows || []) {
        const value = row.value === undefined || row.value === null ? "" : JSON.stringify(row.value);
        const detailParts = [
          row.property ? "property: " + row.property : "",
          row.interface ? "interface: " + row.interface : "",
          value ? "value: " + value : "",
          row.ha_state ? "ha: " + row.ha_state : "",
          row.reason || ""
        ].filter(Boolean);
        state.insightRows.push({
          area: "Compatibilità Alexa",
          category: "native",
          status: row.status || "native_state",
          name: row.name || row.property || "",
          entity: row.entity_id || "",
          manufacturer: row.interface || row.domain || "",
          detail: detailParts.join(" | ")
        });
      }
    }

    function buildNativeReadinessRows() {
      const report = state.data?.reports?.build_native_readiness_report || {};
      const data = report.data || {};
      for (const row of data.rows || []) {
        const directives = row.directives || [];
        const instances = row.instances || [];
        const detailParts = [
          row.endpoint_count !== undefined ? "endpoint: " + row.endpoint_count : "",
          directives.length ? "directives: " + directives.join(", ") : "",
          instances.length ? "instances: " + instances.join(", ") : "",
          row.reason || "",
          row.detail || ""
        ].filter(Boolean);
        state.insightRows.push({
          area: "Compatibilità Alexa",
          category: "native",
          status: row.status || "native_readiness",
          name: row.interface || row.name || row.reason || "",
          entity: row.entity_id || "",
          manufacturer: row.section || "",
          detail: detailParts.join(" | ")
        });
      }
    }

    function buildNativeDirectiveRows() {
      const report = state.data?.reports?.build_native_directive_plan || {};
      const data = report.data || {};
      for (const row of data.rows || []) {
        const payloadFields = row.payload_fields || [];
        const detailParts = [
          row.directive ? "directive: " + row.directive : "",
          row.handler ? "handler: " + row.handler : "",
          row.ha_service ? "service: " + row.ha_service : "",
          row.property ? "property: " + row.property : "",
          payloadFields.length ? "payload: " + payloadFields.join(", ") : "",
          row.reason || ""
        ].filter(Boolean);
        state.insightRows.push({
          area: "Compatibilità Alexa",
          category: "native",
          status: row.status || "native_directive_plan",
          name: row.name || row.interface || row.handler || "",
          entity: row.entity_id || "",
          manufacturer: row.interface || row.domain || "",
          detail: detailParts.join(" | ")
        });
      }
    }

    function buildNativeFixtureRows() {
      const report = state.data?.reports?.build_native_handler_fixtures || {};
      const data = report.data || {};
      for (const row of data.rows || []) {
        const haCall = row.ha_call || {};
        const detailParts = [
          row.directive ? "directive: " + row.directive : "",
          row.handler ? "handler: " + row.handler : "",
          haCall.service ? "service: " + haCall.service : "",
          row.reason || ""
        ].filter(Boolean);
        state.insightRows.push({
          area: "Compatibilità Alexa",
          category: "native",
          status: row.status || "native_fixture",
          name: row.name || row.handler || row.interface || "",
          entity: row.entity_id || "",
          manufacturer: row.interface || row.domain || "",
          detail: detailParts.join(" | ")
        });
      }
    }

    function buildNativeDispatchRows() {
      const report = state.data?.reports?.build_native_dispatch_dry_run || {};
      const data = report.data || {};
      for (const row of data.rows || []) {
        const errors = row.errors || [];
        const detailParts = [
          row.directive ? "directive: " + row.directive : "",
          row.handler ? "handler: " + row.handler : "",
          row.ha_service ? "service: " + row.ha_service : "",
          row.response_event ? "response: " + row.response_event : "",
          row.resolved_context_property_count !== undefined ? "ctx: " + row.resolved_context_property_count + "/" + row.context_property_count : "",
          row.placeholder_context_property_count ? "placeholder: " + row.placeholder_context_property_count : "",
          row.runtime_envelope ? "runtime envelope" : "",
          errors.length ? "errors: " + errors.join(", ") : "",
          row.reason || ""
        ].filter(Boolean);
        state.insightRows.push({
          area: "Compatibilità Alexa",
          category: "native",
          status: row.status || "native_dispatch",
          name: row.handler || row.interface || row.status || "",
          entity: row.entity_id || "",
          manufacturer: row.interface || "",
          detail: detailParts.join(" | ")
        });
      }
    }

    function buildVoiceSurfaceRows() {
      const report = state.data?.reports?.build_voice_surface_report || {};
      const data = report.data || {};
      for (const room of data.rooms || []) {
        state.insightRows.push({
          area: "Voice surface",
          category: "voice",
          status: "room_surface",
          name: room.room || "",
          entity: "",
          manufacturer: "",
          detail: (room.member_count ?? 0) + " endpoint comandabili"
        });
      }
      for (const row of data.homeless_endpoints || []) {
        const endpoint = row.endpoint || {};
        state.insightRows.push({
          area: "Voice surface",
          category: "voice",
          status: "homeless_endpoint",
          name: endpoint.name || "",
          entity: endpoint.entity_id || "",
          manufacturer: row.manufacturer || endpoint.manufacturer || "",
          detail: row.reason || ""
        });
      }
    }

    function buildRenameAdvisorRows() {
      const report = state.data?.reports?.build_rename_advisor || {};
      const data = report.data || {};
      for (const row of data.endpoint_rows || []) {
        state.insightRows.push({
          area: "Rename",
          category: "rename",
          status: "endpoint_name_review",
          name: row.name || "",
          entity: row.entity_id || "",
          manufacturer: row.manufacturer || "",
          detail: (row.warnings || []).join(", ") + (row.suggested_name ? " -> " + row.suggested_name : "")
        });
      }
      for (const row of data.group_rows || []) {
        state.insightRows.push({
          area: "Rename",
          category: "rename",
          status: "group_name_review",
          name: row.name || "",
          entity: "",
          manufacturer: "",
          detail: (row.warnings || []).join(", ") + (row.suggested_name ? " -> " + row.suggested_name : "")
        });
      }
    }

    function buildPolicyValidationRows() {
      const report = state.data?.reports?.validate_policy || {};
      const data = report.data || {};
      const sections = [
        ["errors", "policy_error"],
        ["warnings", "policy_warning"],
        ["unknown_keys", "policy_unknown_key"],
        ["invalid_values", "policy_invalid_value"],
        ["legacy_keys", "policy_legacy_key"],
        ["stale_entries", "policy_stale_entry"]
      ];
      for (const [section, status] of sections) {
        for (const row of data[section] || []) {
          state.insightRows.push({
            area: "Policy",
            category: "policy",
            status,
            name: row.key || row.status || section,
            entity: row.value || "",
            manufacturer: row.canonical_key || "",
            detail: row.message || row.expected || row.actual || row.match_kind || ""
          });
        }
      }
    }

    function buildPolicyEditorRows() {
      const report = state.data?.reports?.build_policy_editor || {};
      const data = report.data || {};
      for (const row of data.rows || []) {
        state.insightRows.push({
          area: "Regole di esclusione",
          category: "policy",
          status: row.status || "policy_entry",
          name: row.key || "",
          entity: row.value || "",
          manufacturer: row.match_kind || "",
          detail: [
            row.canonical_key && row.canonical_key !== row.key ? "canonical: " + row.canonical_key : "",
            row.reason || "",
            row.detail ? JSON.stringify(row.detail) : ""
          ].filter(Boolean).join(" | ")
        });
      }
      for (const row of data.suggested_entries || []) {
        state.insightRows.push({
          area: "Policy suggestions",
          category: "policy",
          status: row.status || "suggested",
          name: row.key || "",
          entity: row.value || row.source_entity_id || "",
          manufacturer: row.source_manufacturer || row.match_kind || "",
          detail: [
            row.source_name || "",
            row.reason || "",
            row.canonical_key && row.canonical_key !== row.key ? "canonical: " + row.canonical_key : ""
          ].filter(Boolean).join(" | ")
        });
      }
    }

    function buildSemanticPolicyRows() {
      const report = state.data?.reports?.validate_semantic_policy || {};
      const data = report.data || {};
      for (const row of data.errors || []) {
        state.insightRows.push({
          area: "Regole dispositivi complessi",
          category: "semantic_policy",
          status: row.status || "semantic_policy_error",
          name: row.entry_key || row.master_entity || row.status || "error",
          entity: row.master_entity || "",
          manufacturer: "",
          detail: row.message || ((row.expected || "") + " / " + (row.actual || "")).trim()
        });
      }
      for (const row of data.warnings || []) {
        state.insightRows.push({
          area: "Regole dispositivi complessi",
          category: "semantic_policy",
          status: row.status || "semantic_policy_warning",
          name: row.master_entity || row.status || "warning",
          entity: row.master_entity || "",
          manufacturer: "",
          detail: row.message || ""
        });
      }
      for (const row of data.rows || []) {
        const issues = row.issues || [];
        state.insightRows.push({
          area: "Regole dispositivi complessi",
          category: "semantic_policy",
          status: row.status || "ok",
          name: row.name || row.master_entity || "",
          entity: row.master_entity || "",
          manufacturer: (row.supported_features || []).join(", "),
          detail: [
            row.area ? "area: " + row.area : "",
            (row.power_entities || []).length ? "power: " + row.power_entities.join(", ") : "",
            (row.feature_entities || []).length ? "feature: " + row.feature_entities.join(", ") : "",
            issues.length ? "issues: " + issues.join(", ") : "",
            row.policy_note || ""
          ].filter(Boolean).join(" | ")
        });
      }
      const renderReport = state.data?.reports?.render_semantic_policy || {};
      for (const row of renderReport.data?.rows || []) {
        state.insightRows.push({
          area: "Semantic policy YAML",
          category: "semantic_policy",
          status: row.status || "rendered",
          name: row.key || row.name || row.master_entity || "",
          entity: row.master_entity || "",
          manufacturer: (row.supported_features || []).join(", "),
          detail: [
            row.name ? "name: " + row.name : "",
            row.area ? "area: " + row.area : "",
            (row.power_entities || []).length ? "power: " + row.power_entities.join(", ") : "",
            (row.feature_entities || []).length ? "feature: " + row.feature_entities.join(", ") : "",
            row.source ? "source: " + row.source : ""
          ].filter(Boolean).join(" | ")
        });
      }
    }

    function buildAlexaYamlRows() {
      const report = state.data?.reports?.audit_alexa_yaml || {};
      const data = report.data || {};
      for (const row of data.rows || []) {
        const issues = row.issues || [];
        const notes = row.notes || [];
        const detailParts = [
          issues.length ? "issues: " + issues.join(", ") : "",
          notes.length ? "note: " + notes.join(", ") : "",
          row.yaml_name ? "yaml: " + row.yaml_name : "",
          (row.alexa_names || []).length ? "alexa: " + row.alexa_names.join(", ") : "",
          row.ha_area ? "area: " + row.ha_area : ""
        ].filter(Boolean);
        state.insightRows.push({
          area: "YAML",
          category: "yaml",
          status: issues.length ? "yaml_warning" : "ok",
          name: row.yaml_name || (row.alexa_names || [])[0] || row.entity_id || "",
          entity: row.entity_id || "",
          manufacturer: (row.yaml_display_categories || []).join(", "),
          detail: detailParts.join(" | ")
        });
      }
      const editorReport = state.data?.reports?.build_yaml_editor || {};
      for (const row of editorReport.data?.rows || []) {
        const issues = row.issues || [];
        const notes = row.notes || [];
        const actions = row.actions || [];
        state.insightRows.push({
          area: "YAML editor",
          category: "yaml",
          status: row.status || "yaml_editor",
          name: row.yaml_name || row.ha_name || (row.alexa_names || [])[0] || row.entity_id || "",
          entity: row.entity_id || "",
          manufacturer: (row.yaml_display_categories || []).join(", "),
          detail: [
            row.ha_area ? "area: " + row.ha_area : "",
            issues.length ? "issues: " + issues.join(", ") : "",
            notes.length ? "note: " + notes.join(", ") : "",
            actions.length ? "actions: " + actions.map(action => action.service || action.bucket || "").filter(Boolean).join(", ") : "",
            "alexa endpoints: " + (row.alexa_endpoint_count ?? 0)
          ].filter(Boolean).join(" | ")
        });
      }
      const renderReport = state.data?.reports?.render_alexa_yaml || {};
      for (const row of renderReport.data?.rows || []) {
        const config = row.recommended_config || {};
        const issues = row.issues || [];
        const detailParts = [
          row.reason || "",
          config.name ? "name: " + config.name : "",
          config.display_categories ? "category: " + config.display_categories : "",
          issues.length ? "issues: " + issues.join(", ") : "",
          row.ha_area ? "area: " + row.ha_area : ""
        ].filter(Boolean);
        state.insightRows.push({
          area: "YAML preview",
          category: "yaml",
          status: "yaml_" + (row.status || "preview"),
          name: config.name || row.current_yaml_name || (row.alexa_names || [])[0] || row.entity_id || "",
          entity: row.entity_id || "",
          manufacturer: config.display_categories || "",
          detail: detailParts.join(" | ")
        });
      }
    }

    function buildVoiceCommandRows() {
      const report = state.data?.reports?.build_voice_command_report || {};
      for (const row of report.data?.rows || []) {
        const warnings = row.warnings || [];
        const notes = row.notes || [];
        const missing = row.missing_expected_ha_endpoints || [];
        const matched = row.matched_endpoints || [];
        const actionCount = (row.suggested_actions || []).length;
        const detailParts = [];
        if (warnings.length) detailParts.push("warn: " + warnings.join(", "));
        if (notes.length) detailParts.push("note: " + notes.join(", "));
        if (matched.length) {
          detailParts.push("targets: " + matched.map(endpoint => endpoint.name || endpoint.entity_id || "").filter(Boolean).join(", "));
        }
        if (missing.length) {
          detailParts.push("missing HA: " + missing.map(endpoint => endpoint.name || endpoint.entity_id || "").filter(Boolean).join(", "));
        }
        if (row.status === "command_not_applicable") {
          detailParts.push("non applicabile");
        }
        if (actionCount) detailParts.push("azioni: " + actionCount);
        state.insightRows.push({
          area: "Voice command",
          category: "voice",
          reportKey: "build_voice_command_report",
          raw: row,
          status: row.status === "command_not_applicable" ? "not_applicable" : warnings.length ? "voice_warning" : "ok",
          name: row.phrase || row.command || "",
          entity: "matched=" + (row.matched_count ?? 0) + " expected_ha=" + (row.expected_ha_count ?? 0),
          manufacturer: row.room || "",
          detail: detailParts.join(" | ")
        });
      }
      for (const row of report.data?.room_summaries || []) {
        if (!(row.warnings || []).length) continue;
        state.insightRows.push({
          area: "Voice room",
          category: "voice",
          status: "voice_room_warning",
          name: row.room || "",
          entity: "lights=" + (row.light_targets ?? 0) + " expected_ha=" + (row.expected_ha_light_targets ?? 0),
          manufacturer: "",
          detail: (row.warnings || []).join(", ")
        });
      }
    }

    function buildHomelessTriageRows() {
      const report = state.data?.reports?.build_homeless_triage || {};
      const data = report.data || {};
      for (const row of data.rows || []) {
        const endpoint = row.endpoint || {};
        const actionCount = (row.suggested_actions || []).length;
        const detailParts = [
          row.reason || "",
          row.desired_alexa_room ? "room: " + row.desired_alexa_room : "",
          actionCount ? "azioni: " + actionCount : "",
          row.suggested_ignore ? "ignore: " + row.suggested_ignore.key + "=" + row.suggested_ignore.value : ""
        ].filter(Boolean);
        state.insightRows.push({
          area: "Senza stanza",
          category: "homeless",
          status: row.classification || "homeless",
          name: row.name || endpoint.name || "",
          entity: row.entity_id || endpoint.entity_id || "",
          manufacturer: row.manufacturer || endpoint.manufacturer || "",
          detail: detailParts.join(" | ")
        });
      }
      for (const row of data.suggested_ignore_entries || []) {
        const endpoint = row.endpoint || {};
        state.insightRows.push({
          area: "Ignore list",
          category: "homeless",
          status: "suggest_ignore",
          name: endpoint.name || "",
          entity: row.value || endpoint.entity_id || "",
          manufacturer: endpoint.manufacturer || "",
          detail: row.key + " - " + (row.reason || "")
        });
      }
    }

    function buildSyncRows() {
      state.syncRows = [];
      const syncReport = state.data?.reports?.sync_rooms_from_ha_areas || {};
      for (const row of syncReport.data?.rows || []) {
        state.syncRows.push(normalizeSyncHaToAlexaRow(row));
      }
      const suggestReport = state.data?.reports?.suggest_ha_areas_from_alexa || {};
      for (const row of suggestReport.data?.rows || []) {
        state.syncRows.push(normalizeSyncAlexaToHaRow(row));
      }
    }

    function buildPlanRows() {
      state.planRows = [];
      const specs = [
        ["build_room_sync_plan", "Allinea stanze"],
        ["build_alexa_yaml_plan", "Dispositivi esposti"],
        ["build_yaml_cleanup_plan", "Pulizia esposizione"],
        ["build_semantic_yaml_plan", "Esposizione composti"],
        ["build_approved_yaml_plan", "Esposizione approvata"],
        ["build_autofix_plan", "Correzioni proposte"]
      ];
      for (const [reportKey, planName] of specs) {
        const report = state.data?.reports?.[reportKey] || {};
        const data = report.data || {};
        for (const bucket of ["safe_actions", "manual_review_actions", "blocked_actions"]) {
          (data[bucket] || []).forEach((action, index) => {
            state.planRows.push(normalizePlanRow(reportKey, planName, bucket, action, index, report.path || ""));
          });
        }
      }
      const complex = state.data?.reports?.audit_complex_devices || {};
      (complex.data?.duplicate_logical_devices || []).forEach((finding, findingIndex) => {
        (finding.suggested_actions || []).forEach((action, actionIndex) => {
          state.planRows.push(normalizePlanRow(
            "audit_complex_devices",
            "Dispositivi complessi",
            "manual_review_actions",
            {
              ...action,
              section: "duplicate_logical_devices",
              source_endpoint: (finding.external_endpoints || [])[0] || {},
              review_reason: action.reason || finding.reason || ""
            },
            findingIndex + "-" + actionIndex,
            complex.path || ""
          ));
        });
      });
      const rename = state.data?.reports?.build_rename_advisor || {};
      (rename.data?.endpoint_rows || []).forEach((finding, findingIndex) => {
        (finding.suggested_actions || []).forEach((action, actionIndex) => {
          state.planRows.push(normalizePlanRow(
            "build_rename_advisor",
            "Rinomina",
            "manual_review_actions",
            {
              ...action,
              section: "endpoint_rows",
              device_change: finding.device_change,
              source_endpoint: finding.endpoint || {},
              review_reason: (finding.warnings || []).join(", ")
            },
            findingIndex + "-" + actionIndex,
            rename.path || ""
          ));
        });
      });
      (rename.data?.group_rows || []).forEach((finding, i) => {
        (finding.suggested_actions || []).forEach((action, j) => {
          if (action.service !== "rename_group" || !finding.group?.group_id_masked) return;
          const inventory = editorInventoryReport();
          if (usableGroupInventory(inventory) && Date.parse(inventory.generated_at) >= Date.parse(rename.generated_at)
              && inventory.data.groups.some(g => g.group_id_masked === finding.group.group_id_masked
                && g.name === action.data?.new_name)) return;
          const blocked = proposalBlocked("", finding) || proposalBlocked("", action);
          state.planRows.push(normalizePlanRow(
            "build_rename_advisor", "Rinomina gruppo", blocked ? "blocked_actions" : "manual_review_actions",
            {...action, section: "group_rows", source_group: finding.group},
            "group-" + i + "-" + j, rename.path || ""
          ));
        });
      });
      const membership = state.data?.reports?.build_room_membership_editor || {};
      (membership.data?.rows || []).forEach((finding, findingIndex) => {
        (finding.suggested_actions || []).forEach((action, actionIndex) => {
          state.planRows.push(normalizePlanRow(
            "build_room_membership_editor",
            "Dispositivi nella stanza",
            "manual_review_actions",
            {
              ...action,
              section: "room_membership_editor",
              device_change: finding.device_change,
              source_endpoint: finding.endpoint || {},
              review_reason: action.reason || "room_membership_change"
            },
            findingIndex + "-" + actionIndex,
            membership.path || ""
          ));
        });
      });
      const assignment = state.data?.reports?.build_room_assignment_editor || {};
      (assignment.data?.rows || []).forEach((finding, findingIndex) => {
        (finding.suggested_actions || []).forEach((action, actionIndex) => {
          state.planRows.push(normalizePlanRow(
            "build_room_assignment_editor",
            "Assegna stanze",
            "manual_review_actions",
            {
              ...action,
              section: "room_assignment_editor",
              source_endpoint: finding.endpoint || {},
              review_reason: action.review_reason || action.reason || "room_assignment_change"
            },
            findingIndex + "-" + actionIndex,
            assignment.path || ""
          ));
        });
      });
      const masterWizard = state.data?.reports?.build_master_feature_wizard || {};
      (masterWizard.data?.rows || []).forEach((finding, findingIndex) => {
        (finding.next_actions || []).forEach((action, actionIndex) => {
          state.planRows.push(normalizePlanRow(
            "build_master_feature_wizard",
            "Funzione principale",
            "manual_review_actions",
            {
              ...action,
              section: "master_feature_wizard",
              source_endpoint: { entity_id: finding.master_entity, name: finding.name || finding.master_entity },
              review_reason: action.reason || "master_feature_wizard_action"
            },
            findingIndex + "-" + actionIndex,
            masterWizard.path || ""
          ));
        });
      });
      const masterCreate = state.data?.reports?.build_master_feature_create_plan || {};
      (masterCreate.data?.rows || []).forEach((finding, findingIndex) => {
        (finding.suggested_actions || []).forEach((action, actionIndex) => {
          const bucket = action.service && action.service.startsWith("yaml_") ? "manual_review_actions" : "blocked_actions";
          state.planRows.push(normalizePlanRow(
            "build_master_feature_create_plan",
            "Crea funzione principale",
            bucket,
            {
              ...action,
              section: "master_feature_create_plan",
              source_endpoint: action.source_endpoint || { entity_id: finding.master_entity, name: finding.name || finding.master_entity },
              review_reason: action.review_reason || action.reason || "master_feature_create_action"
            },
            findingIndex + "-" + actionIndex,
            masterCreate.path || ""
          ));
        });
      });
      const yamlEditor = state.data?.reports?.build_yaml_editor || {};
      (yamlEditor.data?.action_rows || []).forEach((action, actionIndex) => {
        const actionData = action.data || {};
        state.planRows.push(normalizePlanRow(
          "build_yaml_editor",
          "Modifica esposizione",
          action.bucket || "manual_review_actions",
          {
            service: action.service,
            status: action.status,
            data: actionData,
            reason: action.reason || "yaml_editor_action",
            review_reason: action.reason || "yaml_editor_action",
            source_endpoint: {
              entity_id: action.entity_id || actionData.entity_id || "",
              name: action.entity_id || actionData.entity_id || ""
            }
          },
          actionIndex,
          yamlEditor.data?.source_plan_path || yamlEditor.path || ""
        ));
      });
      const policyEditor = state.data?.reports?.build_policy_editor || {};
      (policyEditor.data?.suggested_entries || []).forEach((entry, entryIndex) => {
        if (entry.status !== "suggested") return;
        const value = entry.value || "";
        state.planRows.push(normalizePlanRow(
          "build_policy_editor",
          "Regole di esclusione",
          "manual_review_actions",
          {
            service: "policy_add_ignore_entry",
            data: {
              key: entry.key || entry.canonical_key || "",
              canonical_key: entry.canonical_key || entry.key || "",
              value,
              reason: entry.reason || "policy_editor_suggestion",
              source_name: entry.source_name || "",
              source_entity_id: entry.source_entity_id || "",
              source_manufacturer: entry.source_manufacturer || ""
            },
            reason: entry.reason || "policy_editor_suggestion",
            review_reason: entry.reason || "policy_editor_suggestion",
            source_endpoint: {
              entity_id: entry.source_entity_id || "",
              name: entry.source_name || value,
              manufacturer: entry.source_manufacturer || ""
            }
          },
          entryIndex,
          policyEditor.path || ""
        ));
      });
      const homeless = state.data?.reports?.build_homeless_triage || {};
      (homeless.data?.rows || []).forEach((finding, findingIndex) => {
        (finding.suggested_actions || []).forEach((action, actionIndex) => {
          state.planRows.push(normalizePlanRow(
            "build_homeless_triage",
            "Senza stanza",
            "manual_review_actions",
            {
              ...action,
              section: "homeless_triage",
              source_endpoint: action.source_endpoint || finding.endpoint || {
                name: finding.name || "",
                entity_id: finding.entity_id || "",
                manufacturer: finding.manufacturer || ""
              },
              review_reason: action.reason || finding.reason || ""
            },
            findingIndex + "-" + actionIndex,
            homeless.path || ""
          ));
        });
      });
      const voiceCommands = state.data?.reports?.build_voice_command_report || {};
      (voiceCommands.data?.rows || []).forEach((finding, findingIndex) => {
        (finding.suggested_actions || []).forEach((action, actionIndex) => {
          state.planRows.push(normalizePlanRow(
            "build_voice_command_report",
            "Comandi vocali",
            "manual_review_actions",
            {
              ...action,
              section: "voice_command",
              source_endpoint: action.source_endpoint || (finding.matched_endpoints || [])[0] || {},
              review_reason: action.reason || (finding.warnings || []).join(", ")
            },
            findingIndex + "-" + actionIndex,
            voiceCommands.path || ""
          ));
        });
      });
      const semantic = state.data?.reports?.build_semantic_device_model || {};
      (semantic.data?.suggested_actions || []).forEach((action, actionIndex) => {
        state.planRows.push(normalizePlanRow(
          "build_semantic_device_model",
          "Dispositivi composti",
          "manual_review_actions",
          {
            ...action,
            section: action.section || "semantic_device_model",
            review_reason: action.reason || ""
          },
          actionIndex,
          semantic.path || ""
        ));
      });
    }

    function buildApplyRows() {
      state.applyRows = [];
      for (const [reportKey, reportName] of applyReportSpecs) {
        const report = state.data?.reports?.[reportKey] || {};
        const rows = report.data?.results || [];
        rows.forEach((row, index) => {
          state.applyRows.push(normalizeApplyRow(reportKey, reportName, row, index));
        });
      }
    }

    function buildHistoryRows() {
      state.historyRows = [];
      state.inventoryHistory = [];
      state.historyPage = 0;
      const timestamp = entry => {
        const stamp = Date.parse(entry.generatedAt || reportTimestamp(entry));
        return Number.isFinite(stamp) ? stamp : -Infinity;
      };
      const newestFirst = (a, b) => timestamp(b) - timestamp(a);
      const reportNames = {
        export_report: "Esportazione",
        inventory: "Elenco dispositivi",
        check_alexa_session: "Verifica sessione Alexa",
        audit_alexa_to_ha: "Confronto tra Alexa e Home Assistant",
        refresh_inventory: "Elenco dispositivi",
        diff_inventory: "Differenze nei dispositivi Alexa",
        build_post_discovery_drift: "Differenze dopo l'aggiornamento dispositivi",
        build_attention_report: "Prossime azioni consigliate",
        prune_reports: "Pulizia dei report",
        list_rooms: "Stanze",
        build_voice_ready_report: "Stato comandi vocali",
        run_voice_ready_check: "Verifica comandi vocali",
        audit_alexa_yaml: "Verifica dell'esposizione",
        build_alexa_yaml_plan: "Piano di esposizione",
        build_yaml_cleanup_plan: "Pulizia esposizione",
        build_semantic_device_model: "Dispositivi composti",
        build_master_feature_wizard: "Funzione principale",
        build_master_feature_create_plan: "Crea funzione principale",
        build_native_discovery_preview: "Anteprima compatibilità Alexa",
        build_native_state_report_preview: "Stato compatibilità Alexa",
        build_native_readiness_report: "Prontezza compatibilità Alexa",
        build_native_directive_plan: "Comandi compatibilità Alexa",
        build_native_handler_fixtures: "Dati di test compatibilità",
        build_native_dispatch_dry_run: "Prova instradamento comandi",
        build_semantic_yaml_plan: "Esposizione composti",
        build_approved_yaml_plan: "Esposizione approvata",
        build_room_sync_plan: "Allinea stanze",
        build_room_membership_editor: "Dispositivi nella stanza",
        build_room_assignment_editor: "Assegna stanze",
        build_homeless_triage: "Analisi dispositivi senza stanza",
        build_rename_advisor: "Rinomina",
        build_policy_editor: "Regole di esclusione",
        render_policy: "Anteprima regole",
        build_approved_policy_plan: "Regole approvate",
        apply_repair_plan: "Applicazione piano di correzione",
        apply_policy: "Applicazione regole",
        apply_alexa_yaml_plan: "Anteprima esposizione",
        apply_autofix_plan: "Applicazione correzioni automatiche",
        apply_ha_area_suggestions: "Aggiornamento stanze in Home Assistant",
        rollback_apply_report: "Ripristino modifiche"
      };
      const reports = state.data?.reports || {};
      for (const [reportKey, report] of Object.entries(reports)) {
        // Preserve the per-type predecessor for comparisons before merging types.
        const history = [...(report.history || [])].sort(newestFirst);
        if (reportKey === "inventory") {
          state.inventoryHistory = history
            .filter(entry => entry.path)
            .map(entry => ({
              path: entry.path || "",
              file: entry.file || "",
              generatedAt: reportTimestamp(entry)
            }));
        }
        history.forEach((entry, entryIndex) => {
          state.historyRows.push({
            reportKey,
            reportName: reportNames[reportKey] || planNames[reportKey] || reportKey,
            file: entry.file || "",
            path: entry.path || "",
            recoverable: Number.isInteger(entry.recoverable) ? entry.recoverable : 0,
            previousPath: reportKey === "inventory" ? (history[entryIndex + 1]?.path || "") : "",
            generatedAt: reportTimestamp(entry),
            counts: entry.counts || {},
            statusCounts: entry.status_counts || {}
          });
        });
      }
      state.historyRows.sort(newestFirst);
    }

    function normalizeRow(section, row) {
      const endpoint = row.endpoint || row;
      const isGroupRow = ["empty_groups", "meta_groups"].includes(section);
      return {
        section,
        status: row.status || section,
        room: row.group_name || row.desired_alexa_room || row.ha_area || (isGroupRow ? row.name || "" : ""),
        name: isGroupRow ? "" : endpoint.name || row.member_name || row.name || "",
        entity: endpoint.entity_id || row.entity_id || "",
        manufacturer: row.manufacturer || endpoint.manufacturer || "",
        reason: row.reason || "",
        actions: row.suggested_actions || [],
        raw: row
      };
    }

    function normalizeDiffRow(section, row) {
      const before = row.before || {};
      const after = row.after || {};
      const item = after.name || after.member_name || after.group_name || before.name || before.member_name || before.group_name ? after : row;
      const name = after.name || after.member_name || after.group_name || before.name || before.member_name || before.group_name || row.member_name || row.group_name || row.endpoint_key || row.key || "";
      let detail = "";
      if (section.endsWith("_renamed")) {
        detail = (before.name || "") + " -> " + (after.name || "");
      } else if (section.endsWith("_changed")) {
        detail = (row.changed_fields || []).join(", ");
      } else if (section === "endpoint_room_changes") {
        detail = (row.before_groups || []).join(", ") + " -> " + (row.after_groups || []).join(", ");
      } else {
        detail = row.group_name || row.member_name || row.name || "";
      }
      return {
        area: "Diff",
        category: "diff",
        status: section,
        name,
        entity: item.entity_id || before.entity_id || after.entity_id || "",
        manufacturer: item.manufacturer || before.manufacturer || after.manufacturer || "",
        detail
      };
    }

    function normalizeSyncHaToAlexaRow(row) {
      const endpoint = row.endpoint || {};
      const operations = (row.operations || [])
        .map(op => (op.operation || "") + " " + (op.group_name || ""))
        .filter(Boolean);
      return {
        direction: "HA->Alexa",
        reportKey: "sync_rooms_from_ha_areas",
        status: row.action || "skipped",
        name: endpoint.name || row.entity_id || "",
        entity: row.entity_id || endpoint.entity_id || "",
        room: row.desired_group || row.ha_area || "",
        current: (row.current_groups || []).join(", "),
        detail: operations.length ? operations.join("; ") : row.reason || "",
        hasOperation: operations.length > 0
      };
    }

    function normalizeSyncAlexaToHaRow(row) {
      const endpoint = row.endpoint || {};
      const alexaGroups = row.alexa_groups || [];
      const matchingAreas = row.matching_ha_areas || [];
      return {
        direction: "Alexa->HA",
        reportKey: "suggest_ha_areas_from_alexa",
        status: row.action || "skipped",
        name: endpoint.name || row.entity_id || "",
        entity: row.entity_id || endpoint.entity_id || "",
        room: row.suggested_area || matchingAreas.join(", "),
        current: alexaGroups.join(", "),
        detail: row.reason || "",
        hasOperation: ["suggest_set_area", "mismatch"].includes(row.action)
      };
    }

    function normalizePlanRow(reportKey, planName, bucket, action, actionIndex, reportPath = "") {
      const data = action.data || {};
      const endpoint = action.source_endpoint || {};
      const group = action.source_group || {};
      const service = action.service || "";
      const membershipAction = ["add_endpoint_to_group", "remove_endpoint_from_group"].includes(service);
      const membershipDevice = endpoint.name || data.name || data.entity_id || endpoint.entity_id || data.endpoint_id || "Dispositivo non identificato";
      const membershipRoom = data.group_name || group.name || data.group_id || "Stanza non specificata";
      const isYamlPlanAction = yamlPlanServices.has(service);
      const isPolicyPlanAction = policyPlanServices.has(service);
      const runService = isYamlPlanAction ? "apply_alexa_yaml_plan" : isPolicyPlanAction ? "build_approved_policy_plan" : service;
      const runData = isYamlPlanAction
        ? {report_path: reportPath, max_actions: 1, actions: [action]}
        : isPolicyPlanAction
          ? {report_path: reportPath, approval_note: "panel_selected_policy_entries", entries: [data]}
        : data;
      return {
        id: [reportKey, reportPath, bucket, actionIndex, service, data.entity_id || data.name || data.group_name || data.new_name || ""].join("|"),
        reportKey,
        actionIndex,
        planName,
        bucket,
        service,
        runService,
        reportPath,
        target: service === "rename_group" ? (data.expected_current_name || membershipRoom) + " → " + data.new_name
          : service === "rename_endpoint" && data.expected_current_name ? data.expected_current_name + " → " + data.new_name
          : membershipAction ? membershipDevice + (service === "remove_endpoint_from_group" ? " · da " : " → ") + membershipRoom
          : data.group_name || data.new_name || data.name || endpoint.name || group.name || data.endpoint_id || data.group_id || "",
        entity: data.entity_id || endpoint.entity_id || "",
        risk: action.risk_level || "",
        reason: action.blocked_reason || action.review_reason || action.reason || "",
        queueable: dryRunServices.has(runService) && !proposalBlocked(bucket, action),
        executeAllowed: executableServices.has(service) && !proposalBlocked(bucket, action),
        data: runData,
        actionData: data,
        yamlPlanAction: isYamlPlanAction,
        policyPlanAction: isPolicyPlanAction,
        raw: action
      };
    }

    function normalizeApplyRow(reportKey, reportName, row, index) {
      const data = row.data || {};
      const endpoint = row.source_endpoint || {};
      const resultRows = row.result?.rows || [];
      const resultErrors = resultRows
        .flatMap(item => item.errors || [])
        .filter(Boolean);
      const errors = (row.errors || []).concat(resultErrors);
      return {
        id: [reportKey, index, row.service || "", data.entity_id || data.name || data.group_name || ""].join("|"),
        reportKey,
        reportName,
        status: row.status || "",
        service: row.service || "",
        target: data.group_name || data.new_name || data.name || endpoint.name || data.endpoint_id || data.group_id || "",
        entity: data.entity_id || endpoint.entity_id || "",
        reason: row.reason || errors.join(", "),
        ok: row.ok === true ? "ok" : row.status === "DRY_RUN" ? "dry-run" : "no",
        raw: row
      };
    }

    function rowsForFilter() {
      if (state.filter === "all") return state.rows;
      if (state.filter === "problems") {
        return state.rows.filter(row => !["meta_groups", "ignored_homeless_endpoints", "allowed_external_endpoints_in_rooms"].includes(row.section));
      }
      return state.rows.filter(row => row.section === state.filter);
    }

    function insightRowsForFilter() {
      if (state.insightFilter === "all") return state.insightRows;
      if (state.insightFilter === "voice_command_checks") return state.insightRows.filter(row => row.category === "voice" && row.status === "voice_warning");
      if (state.insightFilter === "needs_action") {
        return state.insightRows.filter(row => !["preferred_voice_wrapper"].includes(row.status));
      }
      return state.insightRows.filter(row => row.category === state.insightFilter);
    }

    function syncRowsForFilter() {
      if (state.syncFilter === "all") return state.syncRows;
      if (state.syncFilter === "ha_to_alexa") return state.syncRows.filter(row => row.reportKey === "sync_rooms_from_ha_areas");
      if (state.syncFilter === "alexa_to_ha") return state.syncRows.filter(row => row.reportKey === "suggest_ha_areas_from_alexa");
      if (state.syncFilter === "planned") return state.syncRows.filter(row => row.hasOperation);
      if (state.syncFilter === "ok") return state.syncRows.filter(row => row.status === "ok");
      if (state.syncFilter === "skipped") return state.syncRows.filter(row => row.status === "skipped");
      return state.syncRows.filter(row => !["ok", "skipped"].includes(row.status) || row.hasOperation);
    }

    function planRowsForFilter() {
      const viewRows = planRowsForCurrentView();
      if (state.planFilter === "linked") return viewRows.filter(row => state.linkedPlanIds?.includes(row.id));
      if (state.planFilter === "all") return viewRows;
      if (["build_room_sync_plan", "build_room_membership_editor", "build_room_assignment_editor", "audit_complex_devices", "build_homeless_triage", "build_rename_advisor", "build_voice_command_report", "build_semantic_device_model", "build_master_feature_wizard", "build_master_feature_create_plan", "build_policy_editor", "build_alexa_yaml_plan", "build_yaml_editor", "build_yaml_cleanup_plan", "build_semantic_yaml_plan", "build_approved_yaml_plan", "build_autofix_plan"].includes(state.planFilter)) {
        return viewRows.filter(row => row.reportKey === state.planFilter);
      }
      return viewRows.filter(row => row.bucket === state.planFilter);
    }

    function planView(key) {
      if (["build_room_sync_plan", "build_room_membership_editor", "build_room_assignment_editor",
           "build_homeless_triage", "build_rename_advisor"].includes(key)) return "rooms";
      if (key === "build_policy_editor" || String(key || "").includes("yaml")) return "yaml";
      return "actions";
    }

    function planRowsForCurrentView() {
      if (["rooms", "yaml"].includes(state.view)) return state.planRows.filter(row => planView(row.reportKey) === state.view);
      if (state.view === "native") return [];
      return state.planRows;
    }

    function renderAttentionBanner() {
      const el = document.getElementById("attention-banner");
      if (!el) return;
      const canonical = canonicalAttention(state.data);
      if (canonical) {
        el.textContent = problemCount(canonical.totals.current)
          + (canonical.complete ? "" : " · Analisi incompleta")
          + " · " + resolveReportDate(canonical.report);
        el.className = "attention-banner" + (canonical.totals.critical ? " bad" : canonical.totals.current || !canonical.complete ? " warn" : "");
        return;
      }
      const summary = state.data && state.data.summary ? state.data.summary : {};
      const reports = state.data && state.data.reports ? state.data.reports : {};
      const msgs = [];
      let severity = "";
      if (String(summary.alexa_session_status || "").toLowerCase() === "error") {
        msgs.push("Ultimo controllo della sessione Alexa fallito; verifica data ed esito nella panoramica");
        severity = "bad";
      }
      const attn = summary.attention_counts || {};
      const attnRows = Number(attn.rows || attn.actions || attn.quick_actions || attn.total || 0);
      if (attnRows > 0) {
        msgs.push(attnRows + " rilievi nei report (possono riferirsi allo stesso oggetto)");
        if (severity !== "bad") severity = "warn";
      }
      let newest = 0;
      for (const key of ["inventory", "audit_alexa_to_ha"]) {
        const g = reports[key] && reports[key].generated_at;
        const t = g ? Date.parse(g) : NaN;
        if (!Number.isNaN(t) && t > newest) newest = t;
      }
      if (newest > 0) {
        const ageH = (Date.now() - newest) / 3.6e6;
        if (ageH > 24) {
          msgs.push("Report inventario/audit obsoleto (" + Math.round(ageH) + "h)");
          if (severity !== "bad") severity = "warn";
        }
      }
      el.textContent = msgs.join("  •  ");
      el.className = "attention-banner" + (severity ? " " + severity : "");
    }

    function renderLandingStatus() {
      const el = document.getElementById("landing-status");
      if (!el) return;
      const summary = state.data && state.data.summary ? state.data.summary : {};
      const reports = state.data && state.data.reports ? state.data.reports : {};
      const chips = [];
      const connection = homeConnection();
      chips.push(connection.problem ? ["Controlla l’accesso ad Alexa", "bad"] : connection.tested
        ? ["Accesso ad Alexa verificato", "ok"] : ["Accesso ad Alexa da verificare", ""]);
      const metric = inventoryMetric(state.data);
      chips.push([metric.tone === "ok" ? "Inventario aggiornato · " + metric.value : metric.label, metric.tone]);
      const attn = summary.attention_counts || {};
      const n = Number(attn.rows || attn.actions || attn.quick_actions || attn.total || 0);
      if (reports.build_attention_report?.available && !reportHasFailure(reports.build_attention_report))
        chips.push([n > 0 ? "Rilievi nei report: " + n : "Nessun rilievo nel report", n > 0 ? "warn" : "ok"]);
      const latest = readableActionName(summary.last_report_service);
      if (latest) chips.push(["Ultimo controllo · " + latest, ""]);
      el.innerHTML = "";
      for (const [txt, cls] of chips) {
        const c = document.createElement("span");
        c.className = "lchip" + (cls ? " " + cls : "");
        c.textContent = txt;
        el.appendChild(c);
      }
    }

    function canonicalAttention(data, now = Date.now()) {
      const report = overviewReport(data, "build_attention_report");
      const body = report.data || {};
      if (!report.available || body.canonical !== true || Number(body.schema_version) !== 2) return null;
      const rows = Array.isArray(body.findings) ? body.findings
        : [...(Array.isArray(body.rows) ? body.rows : []), ...(Array.isArray(body.history) ? body.history : []), ...(Array.isArray(body.information) ? body.information : [])];
      const unique = new Map();
      for (const row of rows) {
        if (!row || typeof row !== "object" || !["current", "history", "information"].includes(row.scope)) continue;
        const object = row.object || {};
        const key = row.id || [row.scope, object.entity_id || object.endpoint_id_masked || object.group_id_masked || object.key || object.name || object.room, row.cause].join("|");
        if (!unique.has(key)) unique.set(key, row);
      }
      const findings = [...unique.values()];
      const current = findings.filter(row => row.scope === "current");
      let supplemental = 0;
      const appendFailure = (key, cause, source, detail, service) => {
        if (current.some(row => row.cause === cause || (row.category === "analysis"
            && (Array.isArray(row.source_refs) ? row.source_refs : []).some(ref => ref?.report_key === key)
            && (!service || row.object?.key === service || row.object?.name === service || row.failure_details?.service === service)))) return;
        const finding = {id: "observed:" + key + ":" + (service || ""), scope: "current", category: "analysis",
          severity: "critical", cause, status: "error", object: {name: service || readableActionName(key) || "Analisi"},
          detail, observed_at: reportTimestamp(source),
          source_refs: [{report_key: key, file: source.file, generated_at: reportTimestamp(source)}]};
        current.push(finding); findings.push(finding); supplemental++;
      };
      const session = overviewReport(data, "check_alexa_session");
      const sessionFailed = session.available && reportHasFailure(session);
      if (sessionFailed) appendFailure("check_alexa_session", "alexa_session_error", session,
        "L'ultimo controllo della sessione Alexa non è riuscito. Verifica l'esito e la data; non identifica dispositivi guasti.");
      const runner = overviewReport(data, "run_voice_ready_check");
      for (const row of Array.isArray(runner.data?.results) ? runner.data.results : []) {
        if (!["error", "failed"].includes(String(row?.status || "").toLowerCase())) continue;
        if (row.service === "check_alexa_session" && sessionFailed) continue;
        appendFailure("run_voice_ready_check", "analysis_step_failed:" + row.service, runner,
          "Un passaggio dell'analisi non è riuscito: le verifiche che dipendono da quel passaggio restano incomplete.", row.service);
      }
      const counts = report.counts || {};
      const number = (value, fallback) => Number.isFinite(Number(value)) && value !== null && value !== "" && Number(value) >= 0 ? Number(value) : fallback;
      const history = findings.filter(row => row.scope === "history"), information = findings.filter(row => row.scope === "information");
      const totals = {
        current: Math.max(number(counts.current_total, current.length - supplemental) + supplemental, current.length),
        critical: Math.max(number(counts.critical, 0), current.filter(row => row.severity === "critical").length),
        warnings: Math.max(number(counts.warnings, 0), current.filter(row => row.severity === "warning").length),
        history: Math.max(number(counts.historical_total, history.length), history.length),
        information: Math.max(number(counts.informational_total, information.length), information.length),
        externalRoomless: number(counts.external_roomless, information.filter(row => row.category === "rooms").length),
        actionableRoomless: number(counts.actionable_ha_roomless, 0)
      };
      const notices = [];
      const inventory = overviewReport(data, "inventory");
      if (inventory.reason || (inventory.available && (inventory.endpoints_complete === false || inventory.groups_complete === false
          || reportHasFailure(inventory) || reportFreshness(inventory, now).kind !== "fresh"))) {
        notices.push("Inventario incompleto o da aggiornare. Ripeti la lettura dei dispositivi.");
      }
      if (![counts.current_total, counts.historical_total, counts.informational_total].every(value => Number.isInteger(value) && value >= 0)) {
        notices.push("I contatori del riepilogo non sono completi: verifica le fonti prima di concludere che non ci siano problemi.");
      }
      if (reportFreshness(report, now).kind !== "fresh") notices.push("Il riepilogo è da aggiornare: i conteggi descrivono il report datato, non una verifica attuale.");
      if (body.complete !== true) notices.push("L'analisi non è completa. I problemi visibili non esauriscono le verifiche necessarie.");
      if (Array.isArray(body.optional_unavailable_sources) && body.optional_unavailable_sources.length) {
        notices.push("Controlli facoltativi non disponibili (" + body.optional_unavailable_sources.length + "). Le altre verifiche restano consultabili.");
      }
      for (const [key, label] of [["missing_sources", "Fonti mancanti"], ["stale_sources", "Fonti da aggiornare"], ["partial_sources", "Fonti parziali"]]) {
        const values = Array.isArray(body[key]) ? body[key] : [];
        if (values.length) notices.push(label + ": " + values.length + ". Consulta le fonti e rigenera l'analisi.");
      }
      const partial = (Array.isArray(report.truncated_sections) && report.truncated_sections.length > 0)
        || totals.current > current.length || totals.history > history.length || totals.information > information.length;
      if (partial) notices.push("Elenco parziale: il pannello mostra solo una parte dei dettagli. I contatori riportano il totale del riepilogo.");
      if (!Array.isArray(body.findings) && !Array.isArray(body.rows)) notices.push("L'elenco dei problemi non è disponibile nel report.");
      return {report, findings, current, history, information, totals, notices,
        complete: body.complete === true && notices.length === 0, partial};
    }

    function canonicalCategoryCount(attention, category) {
      const count = attention.report.counts?.current_by_category?.[category];
      return Math.max(Number.isFinite(Number(count)) ? Number(count) : 0, attention.current.filter(row => row.category === category).length);
    }

    function canonicalSourceTarget(ref) {
      const key = ref?.report_key || "";
      const source = {reportKey: key, sourceRef: ref};
      if (key === "audit_alexa_to_ha") return {...source, view: "rooms", reportId: "detail-room-audit", scope: "audit"};
      if (/sync_rooms/.test(key)) return {...source, view: "rooms", reportId: "detail-room-sync", scope: "sync"};
      if (/plan|editor|triage|advisor/.test(key) && !/native/.test(key)) return {...source, view: planView(key), reportId: "detail-plans", scope: "plan"};
      const filter = /post_discovery|start_discovery/.test(key) ? "post_discovery"
        : key === "check_alexa_session" ? "session" : /voice_command/.test(key) ? "voice_command_checks"
        : /yaml/.test(key) ? "yaml" : /policy/.test(key) ? "policy" : /native/.test(key) ? "native" : "voice_ready";
      return {...source, view: filter === "yaml" ? "yaml" : "inventory", reportId: "detail-insights", scope: "insight", insightFilter: filter};
    }

    function canonicalFindingText(finding) {
      const causes = {
        ha_entity_missing: "Entità non trovata in Home Assistant",
        missing_ha_entity: "Entità non trovata in Home Assistant",
        alexa_endpoint_missing: "Dispositivo non presente nell'inventario Alexa",
        entity_config_missing: "Configurazione di esposizione mancante",
        entity_config_orphans: "Configurazione di esposizione senza dispositivo",
        ha_expected_endpoint_missing_from_alexa_room: "Destinatario atteso fuori dalla stanza Alexa",
        ha_voice_target_unavailable: "Dispositivo indisponibile in Home Assistant",
        ha_voice_target_state_unknown: "Stato Home Assistant da verificare",
        ha_target_unavailable: "Dispositivo indisponibile in Home Assistant",
        ha_target_unknown: "Stato Home Assistant da verificare",
        ha_room_missing: "Dispositivo Home Assistant senza stanza Alexa",
        external_room_policy_mismatch: "Dispositivo esterno in una stanza da verificare",
        name_mismatch: "Nome diverso tra configurazione e Alexa",
        display_category_mismatch: "Categoria diversa tra configurazione e Alexa",
        entity_config_orphan: "Configurazione di esposizione senza dispositivo",
        group_and_individual_light_targets_overlap: "Il comando coinvolge un gruppo luci e alcuni suoi componenti",
        aggregate_light_paths_overlap: "Il piano comprende un gruppo luci e le sue stanze",
        external_endpoint_in_voice_target: "La frase coinvolge dispositivi provenienti da altre integrazioni",
        duplicate_endpoint_names: "Più dispositivi condividono lo stesso nome",
        area_mismatch: "Stanza Alexa diversa dall'area Home Assistant",
        ha_area_missing: "Area Home Assistant non assegnata",
        homeless_endpoints: "Dispositivo Home Assistant senza stanza Alexa",
        external_roomless: "Dispositivo esterno senza stanza",
        external_homeless: "Dispositivo esterno senza stanza",
        alexa_session_error: "Controllo della sessione Alexa non riuscito",
        missing_report: "Una fonte dell'analisi non è disponibile",
        stale_report: "Una fonte dell'analisi è da aggiornare",
        partial_report: "Una fonte dell'analisi contiene dati parziali"
      };
      const cause = String(finding.cause || "");
      const readable = causes[cause] || reasonDisplayNames[cause];
      const titles = {voice: "Destinatari delle frasi da verificare", rooms: "Assegnazione della stanza da verificare",
        exposure: "Esposizione del dispositivo da verificare", analysis: "Analisi da verificare", policy: "Regole da verificare"};
      return {title: readable || titles[finding.category] || "Rilievo da verificare",
        description: finding.detail || readable || "Esamina l'oggetto, le fonti e la proposta prima di scegliere un intervento."};
    }

    function canonicalResolveItem(finding, attention) {
      const refs = (Array.isArray(finding.source_refs) ? finding.source_refs : []).filter(ref => ref && typeof ref === "object");
      const object = finding.object || {}, text = canonicalFindingText(finding);
      const source = refs[0] || {};
      const phrases = (Array.isArray(finding.affected_phrases) ? finding.affected_phrases : [])
        .map(row => row.phrase || [row.command, row.room].filter(Boolean).join(" · ")).filter(Boolean);
      const observed = resolveReportDate({generated_at: finding.observed_at, file: source.file});
      const isHistory = finding.scope === "history", isInformation = finding.scope === "information";
      let item = {
        ...canonicalSourceTarget(source), key: finding.id, findingIds: [finding.id], sourceObject: object, canonical: true,
        group: isHistory ? "history" : isInformation ? "information" : ["voice", "rooms", "exposure"].includes(finding.category) ? finding.category : "advanced",
        kind: "finding", status: finding.severity || "warning", title: text.title,
        object: object.name || object.entity_id || object.room || "Verifica generale",
        desc: text.description, action: "Esamina le fonti e le eventuali proposte. La lettura non applica modifiche.",
        risk: {label: isHistory ? "STORICO" : isInformation ? "INFORMAZIONE" : "SOLA LETTURA", cls: "risk-ro"},
        open: "Esamina questo rilievo", evidence: "Osservazione: " + observed + " · Riepilogo del " + resolveReportDate(attention.report),
        focus: [["Oggetto", object.name || object.entity_id || object.room || "Verifica generale"],
          ["Rilievo", text.description], ["Data dell'osservazione", observed],
          ["Frasi coinvolte", phrases.join("; ") || "Nessuna frase specifica indicata"],
          ["Fonti", refs.map(ref => (readableActionName(ref.report_key) || ref.report_key || "Report")
            + " · " + resolveReportDate({generated_at: ref.generated_at, file: ref.file})).join("; ") || "Fonte non indicata"],
          ["Limite", isHistory ? "Questo è l'esito datato di un tentativo; non dimostra un guasto attuale."
            : isInformation ? "Questa informazione è separata dai problemi attuali che richiedono un intervento."
            : "Il rilievo descrive dati osservati o frasi simulate. Non prova il funzionamento di un comando fisico."]],
        sourceLinks: refs, linkedActions: Array.isArray(finding.actions) ? finding.actions : finding.action ? [finding.action] : [],
        tech: resolveTech([["Causa", finding.cause], ["Identità del rilievo", finding.id],
          ["Entità", object.entity_id], ["Stato originale", finding.status], ["Dettaglio originale", finding.detail],
          ["File sorgenti", refs.map(ref => ref.file).filter(Boolean).join(", ")],
          ["Errore registrato", finding.failure_details ? JSON.stringify(finding.failure_details) : ""],
          ["Operazione originale", finding.operation_file]])
      };
      if (isHistory && /discovery|ricerca/.test(String(finding.cause || "").toLowerCase())) {
        const attempt = refs.find(ref => ref.report_key === "start_discovery");
        const drift = overviewReport(state.data, "build_post_discovery_drift");
        const original = resolveDiscoveryItem({status: "discovery_failed", discovery_path: finding.operation_file || attempt?.file}, drift.available ? drift : attention.report);
        item = {...original, ...item, title: "Ricerca dispositivi non riuscita: esito storico",
          desc: original.desc, action: original.action, readService: original.readService, readLabel: original.readLabel,
          focus: item.focus.concat([["Cosa fa il ricalcolo", "Rilegge i report salvati; non avvia una nuova ricerca in Alexa."]])};
      }
      return item;
    }

    function canonicalResolveGroups(attention) {
      const groups = {voice: [], rooms: [], exposure: [], advanced: [], history: [], information: []};
      for (const finding of attention.findings) {
        const item = canonicalResolveItem(finding, attention);
        groups[item.group].push(item);
      }
      for (const items of Object.values(groups)) items.sort((a, b) => priorityScore(a.status) - priorityScore(b.status));
      return groups;
    }

    function guidedIdentity(obj, fallback) {
      if (obj.entity_id) return "entity:" + String(obj.entity_id).toLowerCase();
      if (obj.endpoint_id_masked) return "endpoint:" + obj.endpoint_id_masked;
      if (obj.group_id_masked) return "group:" + obj.group_id_masked;
      // A room label cannot establish that two findings describe the same room.
      return obj.key ? "source:" + obj.key : "finding:" + fallback;
    }

    function canonicalGuidedItems(existing, attention, data) {
      const objects = new Map(), endpoints = new Map();
      for (const finding of attention.current) {
        const obj = finding.object || {};
        if (obj.entity_id && obj.endpoint_id_masked) {
          const key = guidedIdentity(obj, finding.id);
          if (!endpoints.has(key)) endpoints.set(key, new Set());
          endpoints.get(key).add(obj.endpoint_id_masked);
        }
      }
      for (const [index, finding] of attention.current.entries()) {
        const obj = finding.object || {}, identity = guidedIdentity(obj, finding.id || index);
        const ambiguous = endpoints.get(identity)?.size > 1;
        const key = ambiguous ? identity + ":" + (obj.endpoint_id_masked || finding.id) : identity;
        const text = canonicalFindingText(finding);
        const legacy = ambiguous ? null : existing.get(key);
        if (!objects.has(key)) objects.set(key, {id: key, object: obj.name || obj.entity_id || obj.room || text.title,
          entity: obj.entity_id || "", group: finding.category, causes: [], plans: legacy?.plans || [],
          reportKeys: legacy?.reportKeys || [], diagnosticSources: [], primaryRank: 99,
          findingIds: [], sourceLinks: [], sourceObject: obj,
          mask: obj.group_id_masked || obj.endpoint_id_masked || "",
          view: finding.category === "rooms" ? "rooms" : finding.category === "exposure" ? "yaml" : "actions",
          compatibility: ambiguous ? "Più dispositivi associati alla stessa entità. Verifica gli identificativi prima di procedere." : legacy?.compatibility || ""});
        const item = objects.get(key), rank = guidedCause({reason: finding.cause}, text.title).rank;
        if (finding.id && !item.findingIds.includes(finding.id)) item.findingIds.push(finding.id);
        if (!item.causes.includes(text.description)) item.causes.push(text.description);
        if (rank < item.primaryRank) {item.primaryRank = rank; item.primaryCause = text.title;}
        for (const ref of Array.isArray(finding.source_refs) ? finding.source_refs : []) {
          if (ref?.report_key && !item.sourceLinks.some(link => link.report_key === ref.report_key && link.file === ref.file)) {
            item.sourceLinks.push(ref);
          }
          if (ref?.report_key && !item.diagnosticSources.includes(ref.report_key)) item.diagnosticSources.push(ref.report_key);
        }
      }
      const names = new Map();
      for (const item of objects.values()) names.set(item.object, (names.get(item.object) || 0) + 1);
      for (const item of objects.values()) {
        if (names.get(item.object) > 1) {
          const suffix = item.mask || item.entity || item.findingIds[0] || item.id;
          item.object += " · " + (item.id.startsWith("group:") ? "Gruppo " : "") + suffix;
        }
      }
      return [...objects.values()].sort((a, b) => a.primaryRank - b.primaryRank || a.object.localeCompare(b.object, "it"));
    }

    function renderCanonicalResolveGroups(wrap, attention) {
      const intro = guidedText("p", problemCount(attention.totals.current) + ". Apri i dettagli per controllare le proposte.", "resolve-intro");
      wrap.appendChild(intro);
      for (const notice of attention.notices) wrap.appendChild(guidedText("p", notice, "status warn"));
      const groups = canonicalResolveGroups(attention);
      const definitions = [...resolveGroupDefs,
        {key: "history", title: "Storico delle operazioni", copy: "Tentativi datati separati dai problemi attuali. Un errore passato non dimostra un guasto presente."},
        {key: "information", title: "Informazioni e funzioni non verificate", copy: "Dispositivi esterni senza stanza e altre informazioni da consultare. Non sono assegnazioni HA da correggere automaticamente."}];
      for (const def of definitions) {
        const items = groups[def.key], section = document.createElement("section"); section.className = "resolve-group";
        section.append(guidedText("h2", def.title), guidedText("p", def.copy, "muted resolve-copy"));
        const total = Math.max(items.length, def.key === "history" ? attention.totals.history : def.key === "information" ? attention.totals.information
          : def.key === "advanced" ? canonicalCategoryCount(attention, "analysis") + canonicalCategoryCount(attention, "policy")
          : canonicalCategoryCount(attention, def.key));
        section.appendChild(guidedText("div", total + (def.key === "history" ? " esiti storici" : def.key === "information" ? " informazioni" : " problemi attuali")
          + (total > items.length ? " · " + items.length + " dettagli disponibili" : ""), "resolve-count"));
        if (!items.length) section.appendChild(guidedText("p", attention.complete
          ? def.key === "history" ? "Nessun esito storico da esaminare." : def.key === "information" ? "Nessuna informazione aggiuntiva nel riepilogo."
            : "Nessun problema attuale in questa sezione. Il funzionamento dei comandi reali resta da verificare."
          : "Nessun dettaglio disponibile in questa sezione: considera i limiti dell'analisi indicati sopra.", "resolve-empty"));
        const expanded = Boolean(state.resolveExpanded[def.key]);
        for (const item of expanded ? items : items.slice(0, RESOLVE_GROUP_LIMIT)) section.appendChild(resolveRowNode(item));
        if (items.length > RESOLVE_GROUP_LIMIT) {
          const more = guidedText("button", expanded ? "Mostra meno" : "Mostra tutti (" + items.length + ")", "resolve-toggle");
          more.addEventListener("click", () => {state.resolveExpanded[def.key] = !expanded; renderResolveGroups();});
          section.appendChild(more);
        }
        wrap.appendChild(section);
      }
    }


    function overviewReport(data, key) { return (data && data.reports && data.reports[key]) || {}; }
    function overviewCounts(data, key) { return overviewReport(data, key).counts || {}; }
    function previousInventory(data) {
      return data?.setup?.inventory_current === false && overviewReport(data, "inventory").available;
    }
    function overviewHasData(data) {
      if (!data || !data.reports) return false;
      return Object.keys(data.reports).some(k => data.reports[k] && data.reports[k].available);
    }
    function overviewYamlIssues(data) {
      const canonical = canonicalAttention(data);
      if (canonical) return canonicalCategoryCount(canonical, "exposure");
      const c = overviewCounts(data, "audit_alexa_yaml");
      return Number(c.entity_config_missing || 0) + Number(c.entity_config_orphans || 0) + Number(c.ha_entity_missing || 0) + Number(c.alexa_endpoint_missing || 0);
    }
    function overviewHomeless(data) {
      const canonical = canonicalAttention(data);
      return canonical ? canonical.totals.actionableRoomless : Number(overviewCounts(data, "audit_alexa_to_ha").homeless_endpoints || 0);
    }
    function overviewMismatch(data) { const c = overviewCounts(data, "audit_alexa_to_ha"); return Number(c.area_mismatch || c.ha_area_mismatches || 0); }
    function overviewVoiceCritical(data) {
      const canonical = canonicalAttention(data);
      return canonical ? canonical.totals.critical : Number(overviewCounts(data, "build_voice_ready_report").critical || 0);
    }
    function overviewVoiceWarn(data) {
      const canonical = canonicalAttention(data);
      return canonical ? canonical.totals.warnings : Number(overviewCounts(data, "build_voice_ready_report").warnings || 0);
    }
    function overviewNativeWarn(data) { return Number(overviewCounts(data, "build_native_dispatch_dry_run").warnings || 0); }
    function inventoryMetric(data, now = Date.now()) {
      const report = overviewReport(data, "inventory");
      if (!report.available) {
        const prior = report.history?.length ? " · vedi storico" : "";
        return {label: "Inventario non letto" + prior, value: "—", tone: "warn"};
      }
      const count = report.counts?.endpoints;
      if (!Number.isSafeInteger(count) || count < 0 || !report.endpoints_complete || !report.groups_complete
          || reportHasFailure(report)) {
        return {label: "Inventario incompleto", value: "—", tone: "warn"};
      }
      const session = overviewReport(data, "check_alexa_session");
      const failedSession = reportHasFailure(session) || ["ERROR", "FAILED"].includes(session.reason)
        || String(data?.summary?.alexa_session_status || "").toLowerCase() === "error";
      const sinceFailure = Date.parse(reportTimestamp(report)) - Date.parse(reportTimestamp(session));
      if (previousInventory(data) || reportFreshness(report, now).kind !== "fresh" || (failedSession && !(sinceFailure > 0))) {
        return {label: "Inventario precedente · da aggiornare", value: count, tone: "warn"};
      }
      return {label: "Dispositivi nell’inventario", value: count, tone: "ok"};
    }
    function overviewTimestamp(data) {
      return reportTimestamp(overviewReport(data, "build_voice_ready_report"))
        || reportTimestamp(overviewReport(data, "audit_alexa_to_ha"))
        || reportTimestamp(overviewReport(data, "build_attention_report"));
    }
    function overviewIssueCount(data) {
      const canonical = canonicalAttention(data);
      if (canonical) return canonical.totals.current;
      return overviewVoiceCritical(data) + overviewVoiceWarn(data) + overviewHomeless(data) + overviewYamlIssues(data) + overviewMismatch(data) + overviewNativeWarn(data);
    }
    function problemCount(count) {
      return count === 1 ? "1 problema attuale" : count + " problemi attuali";
    }

    function deriveOverviewStatus(data, now = Date.now()) {
      const inv = overviewReport(data, "inventory");
      if (previousInventory(data)) {
        return {level:"stale", title:"Analisi della sessione precedente",
          sentence:"Rileggi dispositivi e stanze con l’account attuale prima di usare i risultati.",
          timestamp:reportTimestamp(overviewReport(data, "build_attention_report")) || overviewTimestamp(data)};
      }
      const canonical = canonicalAttention(data, now);
      if (canonical) {
        const timestamp = reportTimestamp(canonical.report);
        if (!canonical.complete) return {level: canonical.totals.critical ? "critico" : "stale",
          title: "Analisi incompleta o da aggiornare", sentence: problemCount(canonical.totals.current)
            + " nei dati disponibili. " + canonical.notices.join(" "), timestamp};
        if (canonical.totals.current) return {level: canonical.totals.critical ? "critico" : "attenzione",
          title: "Esamina i problemi attuali", sentence: problemCount(canonical.totals.current)
            + ". Scegli un oggetto per leggere le cause e le frasi coinvolte.", timestamp};
        return {level: "ok", title: "Nessun problema attuale nei dati analizzati",
          sentence: "Storico e informazioni restano separati. Le capacità non verificate e il funzionamento dei comandi reali richiedono riscontri specifici.", timestamp};
      }
      if (!overviewHasData(data) && !data?.reports?.check_alexa_session?.reason && !data?.reports?.inventory?.reason) return {level: "stale", title: "Inizia da un'analisi recente", sentence: "Rileggi l'inventario e genera i report. Poi scegli un solo oggetto da esaminare.", timestamp: ""};
      const ts = overviewTimestamp(data);
      const session = functionalEvidence(data, "check_alexa_session", now);
      if (session.kind === "failed") return {level: "critico", title: "Ultimo controllo della sessione fallito", sentence: "Controlla l'esito e la data sotto. L'errore della sessione non identifica dispositivi guasti.", timestamp: ts};
      const audit = overviewReport(data, "audit_alexa_to_ha");
      if (inv.endpoints_complete === false || inv.groups_complete === false || reportHasFailure(inv))
        return {level: "stale", title: "Inventario incompleto", sentence: "Ripeti la lettura prima di modificare i dispositivi.", timestamp: ts};
      if ([audit, inv].some(report => reportFreshness(report, now).kind !== "fresh")) return {level: "stale", title: "Aggiorna i dati prima di scegliere una modifica", sentence: "Inventario o analisi assenti, vecchi o senza data. Le proposte restano consultabili; occorre rigenerarle prima di procedere.", timestamp: ts};
      if (overviewIssueCount(data) > 0) return {level: "attenzione", title: "Cosa conviene controllare?", sentence: "Apri un risultato per capire la causa e vedere cosa puoi fare. Più segnalazioni possono riguardare lo stesso dispositivo.", timestamp: ts};
      return {level: "ok", title: "Analisi disponibile", sentence: "Nessun rilievo nei report consultati. Il funzionamento dei comandi reali resta da verificare separatamente.", timestamp: ts};
    }
    function buildOverviewRecommendations(data) {
      const canonical = canonicalAttention(data);
      if (canonical) return [
        ["voice", "Esamina i destinatari delle frasi", "actions"], ["exposure", "Controlla l'esposizione", "yaml"],
        ["rooms", "Controlla le assegnazioni delle stanze", "rooms"], ["analysis", "Completa le verifiche", "actions"],
        ["policy", "Rivedi le regole", "actions"]
      ].map(([category, title, view]) => ({title, count: canonicalCategoryCount(canonical, category),
        explain: problemCount(canonicalCategoryCount(canonical, category)) + ".",
        risk: "SOLA LETTURA", view})).filter(row => row.count);
      const recs = [];
      const vc = overviewVoiceCritical(data), vw = overviewVoiceWarn(data);
      if (vc > 0) recs.push({ title: "Verifica i comandi vocali", explain: vc + " rilievi critici nel report; non sono un conteggio di dispositivi guasti.", count: vc, risk: "SOLA LETTURA", view: "actions" });
      const yi = overviewYamlIssues(data);
      if (yi > 0) recs.push({ title: "Controlla i dispositivi esposti ad Alexa", explain: yi + " configurazioni richiedono una verifica.", count: yi, risk: "ANTEPRIMA", view: "yaml" });
      const hl = overviewHomeless(data);
      if (hl > 0) recs.push({ title: "Assegna i dispositivi alle stanze", explain: hl + " dispositivi non risultano associati a una stanza.", count: hl, risk: "ANTEPRIMA", view: "rooms" });
      const mm = overviewMismatch(data);
      if (mm > 0) recs.push({ title: "Allinea le stanze di Alexa", explain: mm + " stanze non corrispondono alle aree di Home Assistant.", count: mm, risk: "ANTEPRIMA", view: "rooms" });
      const nw = overviewNativeWarn(data);
      if (nw > 0) recs.push({ title: "Verifica la compatibilita Alexa", explain: nw + " avvisi nella simulazione; il funzionamento reale non è verificato.", count: nw, risk: "SOLA LETTURA", view: "native" });
      if (vc === 0 && vw > 0) recs.push({ title: "Verifica i comandi vocali", explain: vw + " avvisi nel report; alcuni possono riguardare lo stesso oggetto.", count: vw, risk: "SOLA LETTURA", view: "actions" });
      return recs;
    }
    function buildOverviewMetrics(data) {
      const canonical = canonicalAttention(data);
      const historical = previousInventory(data);
      if (canonical) return [
        {label: historical ? "Problemi nell’ultimo report" : "Problemi attuali distinti",
          value: canonical.totals.current, tone: canonical.totals.critical ? "bad" : canonical.totals.current || !canonical.complete || historical ? "warn" : "ok"},
        {label: "Esiti nello storico", value: canonical.totals.history, tone: ""},
        {label: "Esterni senza stanza · informazione", value: canonical.totals.externalRoomless, tone: ""},
        inventoryMetric(data)
      ];
      const m = [];
      if (overviewReport(data, "build_voice_ready_report").available === true) {
        m.push({ label: "Rilievi critici nel report", value: overviewVoiceCritical(data), tone: overviewVoiceCritical(data) ? "bad" : "ok" });
        m.push({ label: "Avvisi nel report", value: overviewVoiceWarn(data), tone: overviewVoiceWarn(data) ? "warn" : "ok" });
      }
      if (overviewHasData(data) || data?.summary?.alexa_session_counts || data?.reports?.inventory?.reason
          || data?.reports?.check_alexa_session?.reason) m.push(inventoryMetric(data));
      if (overviewReport(data, "audit_alexa_to_ha").available === true) m.push({ label: "Endpoint senza stanza", value: overviewHomeless(data), tone: overviewHomeless(data) ? "warn" : "ok" });
      return m.slice(0, 4);
    }
    function overviewRiskClass(risk) { return risk === "MODIFICA" ? "risk-del" : risk === "ANTEPRIMA" ? "risk-dry" : "risk-ro"; }
    function reportTimestamp(report) {
      if (report?.generated_at) return report.generated_at;
      const match = String(report?.file || "").match(/_(\d{4})(\d{2})(\d{2})_(\d{2})(\d{2})(\d{2})(?:_\d+)?\.json$/);
      return match ? match[1] + "-" + match[2] + "-" + match[3] + "T" + match[4] + ":" + match[5] + ":" + match[6] : "";
    }

    function reportFreshness(report, now = Date.now()) {
      if (!report || !report.available) return {kind: "missing", label: "Nessuna osservazione"};
      const stamp = Date.parse(reportTimestamp(report));
      if (!Number.isFinite(stamp)) return {kind: "undated", label: "Data non disponibile"};
      const age = now - stamp;
      if (age > 24 * 3600000 || age < -300000) return {kind: "stale", label: "Osservazione da aggiornare"};
      return {kind: "fresh", label: "Osservazione recente"};
    }

    function reportOutcome(report, key = "") {
      if (!report?.available) return "unknown";
      const obs = report.observation || {}, data = report.data || {}, counts = report.counts || {};
      const list = value => Array.isArray(value) ? value : [];
      const code = value => String(value || "").trim().toLowerCase().replace(/-/g, "_");
      const status = code(obs.status || data.status);
      const source = [...list(data.results), ...list(data.rows)];
      const rows = source.flatMap(row => Array.isArray(row?.operations) ? row.operations : [row]);
      const statuses = rows.map(row => code(row?.status));
      const has = value => status === value || statuses.includes(value)
        || Number(report.status_counts?.[value] || 0) > 0 || Number(report.status_counts?.[value.toUpperCase()] || 0) > 0;
      const errors = value => Boolean(value?.error || value?.has_errors || list(value?.errors).length);
      const workflow = key === "run_voice_ready_check";
      const operation = executableServices.has(key) || key === "delete_group" || key === "sync_rooms_from_ha_areas"
        || key === "prune_reports" || applyReportSpecs.some(([name]) => name === key);
      const executed = obs.execute === true;
      const dry = ["dry_run", "preview"];
      const success = ["executed", "applied", "deleted", "ok", "success"];
      const failed = ["error", "failed", "failure"].some(has) || Number(counts.errors) > 0 || Number(counts.failed) > 0
        || errors(obs) || errors(data) || rows.some(errors);
      const blocked = has("blocked") || Number(counts.blocked) > 0;
      const skipped = has("skipped") || has("no_change") || Number(counts.skipped) > 0;
      const unavailable = has("optional_unavailable") || Number(counts.optional_unavailable) > 0 || list(data.optional_unavailable_sources).length > 0;
      const mixed = statuses.some(value => dry.includes(value) || success.includes(value))
        || Number(counts.applied) > 0 || Number(counts.ok) > 0;
      if (["blocked", "skipped", "no_change", "optional_unavailable"].includes(status)) {
        return status === "blocked" ? "blocked" : status === "optional_unavailable" ? "unavailable" : "skipped";
      }
      if (has("partial") || has("partial_failure")) return "partial";
      if (failed) return "failed";
      if ((blocked || skipped || unavailable) && mixed) return "partial";
      if (blocked) return "blocked";
      if (skipped) return "skipped";
      if (unavailable) return "unavailable";
      if (data.complete === false) return "partial";
      // Some services deliberately return ok=false for DRY_RUN. Only an
      // explicit simulation is exempt, never an executed or unlabelled row.
      if ((obs.ok === false && (executed || !dry.includes(status)))
          || rows.some((row, i) => row?.ok === false && (executed || !dry.includes(statuses[i])))) return "failed";
      if (["running", "pending", "unknown", "unverified"].includes(status)) return "unknown";
      if (key === "start_discovery") {
        if (executed && obs.ok === true && !dry.includes(status)) return "executed";
        return obs.execute === false && status === "dry_run" ? "preview" : "unknown";
      }
      if (operation) {
        if (report.truncated_sections?.some(section => ["results", "rows"].includes(section))) return "partial";
        if (obs.execute == null || (executed && (obs.dry_run || dry.includes(status)))) return "unknown";
        const actions = key === "prune_reports" ? rows.filter(row => code(row?.status) !== "keep") : rows;
        if (!actions.length) return "unknown";
        if (obs.matched != null && obs.matched !== actions.length) return "partial";
        if (executableServices.has(key) && (actions.length !== 1 || obs.matched !== 1)) return "partial";
        if (!executed) {
          if (status && !dry.includes(status) && !(key === "apply_ha_area_suggestions" && status === "ok")) return "unknown";
          return actions.every(row => dry.includes(code(row?.status))) ? "preview" : "unknown";
        }
        const confirmed = actions.every(row => row?.ok === true
          && (success.includes(code(row.status)) || /^2\d\d$/.test(String(row.status))));
        return confirmed && (!status || success.includes(status)) ? "executed" : "unknown";
      }
      if (workflow) {
        if (status !== "ok" || !rows.length || counts.steps !== rows.length || counts.ok !== counts.steps
            || statuses.some(value => value !== "ok")) return "unknown";
        return "complete";
      }
      if (key === "check_alexa_session" || key === "diff_inventory") {
        return ["ok", "success"].includes(status) || (!status && obs.ok === true) ? "complete" : "unknown";
      }
      if (executed) return obs.ok === true ? "executed" : "unknown";
      if (obs.dry_run || dry.includes(status)) return "preview";
      if (obs.execute === false) return "unknown";
      if (["build_attention_report", "build_voice_ready_report"].includes(key) && data.complete === true) return "complete";
      if (obs.ok === true || ["ok", "success", "ready", "complete"].includes(status)) return "complete";
      return !status && Object.keys(counts).length > 0 ? "complete" : "unknown";
    }

    function reportHasFailure(report) {
      return ["failed", "partial", "blocked", "skipped", "unavailable"].includes(reportOutcome(report));
    }

    function workflowSummary(report) {
      const c = report.counts || {};
      const n = value => Number.isInteger(value) && value >= 0 ? value : "—";
      return "Servizi terminati " + n(c.completed) + "/" + n(c.steps) + ". Passaggi riusciti " + n(c.ok)
        + ", errori " + n(c.errors) + ", bloccati " + n(c.blocked) + ", saltati " + n(c.skipped)
        + ", facoltativi non disponibili " + n(c.optional_unavailable) + ".";
    }

    function outcomeNotice(report, outcome) {
      const notes = {
        blocked: ["Operazione bloccata", "Controlla i prerequisiti prima di riprovare."],
        skipped: ["Operazione saltata", "Verifica quali condizioni hanno impedito il passaggio."],
        unavailable: ["Funzione facoltativa non disponibile", "I controlli indipendenti restano consultabili."],
        partial: ["Esito parziale", "Consulta le singole righe prima di ripetere l'operazione."],
        failed: ["Ultimo tentativo fallito", "L'esito riguarda quel tentativo e non dimostra lo stato attuale dei dispositivi."],
        unknown: ["Esito non verificato", "Controlla i report prima di procedere."]
      };
      if (!Object.hasOwn(notes, outcome)) return null;
      const [label, fallback] = notes[outcome];
      const reason = report?.observation?.reason;
      return {kind: outcome, label, detail: reason && Object.hasOwn(reasonDisplayNames, reason) ? reasonDisplayNames[reason] : fallback};
    }

    function functionalEvidence(data, key, now = Date.now()) {
      const report = overviewReport(data, key);
      const age = reportFreshness(report, now);
      const base = {key, timestamp: reportTimestamp(report), timestampSource: report.generated_at ? "Data nel report" : "Data dal nome del report", freshness: age.label, kind: age.kind};
      if (!report.available && report.reason) {
        const notice = outcomeNotice(null, {OPTIONAL_UNAVAILABLE:"unavailable", ERROR:"failed", FAILED:"failed", BLOCKED:"blocked", SKIPPED:"skipped"}[report.reason]);
        if (notice) return {...base, ...notice};
      }
      if (!report.available) return {...base, label: "Non verificata", detail: "Nessun esito disponibile per questa funzione."};
      if (key === "inventory" && (report.endpoints_complete === false || report.groups_complete === false))
        return {...base, kind:"partial", label:"Inventario incompleto", detail:"Aggiorna l’elenco prima di procedere."};
      const outcome = reportOutcome(report, key);
      const notice = outcomeNotice(report, outcome);
      if (notice && outcome !== "unknown") return {...base, ...notice};
      if ((key === "check_alexa_session" && data?.setup?.session_current === false)
          || (["inventory","audit_alexa_to_ha"].includes(key) && previousInventory(data))) {
        return {...base, kind:"stale", freshness:"Sessione precedente", label:"Lettura precedente",
          detail:"Ripeti la lettura per verificare l’account attuale."};
      }
      if (age.kind !== "fresh") return {...base, label: "Da verificare di nuovo", detail: "Il report non è abbastanza recente per descrivere lo stato attuale."};
      if (key === "start_discovery") {
        return {...base, label: "Adozione non verificata", detail: outcome === "executed"
          ? "Una richiesta inviata non prova che un dispositivo sia stato adottato. Serve un riscontro nell'inventario."
          : outcome === "preview" ? "È disponibile solo un'anteprima. Nessuna ricerca avviata." : "L'ultimo report non documenta una ricerca riuscita."};
      }
      if (notice) return {...base, ...notice};
      if (key.startsWith("build_native_")) return {...base, label: "Solo simulazione", detail: "La prova di compatibilità non verifica comandi reali sul dispositivo."};
      if (key === "check_alexa_session") {
        return {...base, label: "Accesso verificato", detail: "ASM ha potuto collegarsi ad Alexa. Il controllo non aziona i dispositivi."};
      }
      if (outcome === "preview") return {...base, label: "Anteprima disponibile", detail: "Proposta generata. Nessuna modifica applicata."};
      if (outcome === "executed") return {...base, label: "Applicazione registrata", detail: "Il report descrive l'operazione. Rileggi inventario e stato per verificarne l'effetto attuale."};
      if (key === "inventory") return {...base, label: "Elenco letto", detail: "Puoi cercare un dispositivo e vedere in quali stanze si trova."};
      return {...base, label: "Analisi disponibile", detail: "Report generato. La risposta ai comandi reali va verificata a parte."};
    }

    function guidedActionEffect(row) {
      const d = row.actionData || row.data || {};
      const object = readableAffectedObject({...row, target: "", name: row.name || d.name || row.raw?.source_endpoint?.name || row.raw?.source_group?.name || ""});
      const room = d.group_name || row.raw?.source_group?.name || row.room || d.group_id || "stanza da identificare";
      if (row.service === "add_endpoint_to_group") return "Aggiungerebbe «" + object + "» alla stanza «" + room + "». Le altre appartenenze restano invariate.";
      if (row.service === "remove_endpoint_from_group") return "Rimuoverebbe «" + object + "» dalla stanza «" + room + "».";
      if (["rename_endpoint", "rename_group"].includes(row.service)) return "Rinominerebbe «" + object + "» in «" + (d.new_name || "nome mancante") + "».";
      if (row.service === "yaml_remove_include_entity") return "Rimuoverebbe «" + object + "» dall'elenco delle entità esposte nel file di configurazione. Non elimina l'entità da Home Assistant.";
      if (row.service === "yaml_remove_entity_config") return "Rimuoverebbe la configurazione specifica di «" + object + "» dal file. Non elimina il dispositivo da Alexa né l'entità HA.";
      if (row.service === "yaml_add_exclude_entity") return "Escluderebbe «" + object + "» dall'esposizione configurata. L'inventario Alexa va verificato separatamente.";
      if (String(row.service).startsWith("yaml_")) return "Cambierebbe l'esposizione di «" + object + "» nel file di configurazione. L'adozione in Alexa richiede una verifica separata.";
      if (row.service === "policy_add_ignore_entry") return "Proporrebbe di escludere «" + object + "» dalle verifiche tramite una regola. Non elimina il dispositivo da Alexa.";
      if (row.service === "delete_endpoint") return "Solo servizio HA. Eliminerebbe «" + object + "» dal catalogo Alexa. ASM non può ripristinarlo.";
      if (row.service === "delete_group") return "Solo anteprima. Il servizio HA eliminerebbe il gruppo «" + room + "» da Alexa. ASM non può ripristinarlo.";
      if (row.service === "apply_ha_area_suggestions") return "Cambierebbe l'area assegnata in Home Assistant per «" + object + "».";
      return "Proposta per «" + object + "»: " + (readableActionName(row.service) || "intervento da esaminare nei dettagli") + ".";
    }

    function guidedActionRequiresHa(row) {
      const data = row.actionData || row.data || {};
      return ["yaml_add_include_entity", "yaml_add_entity_config"].includes(row.service)
        || (row.service === "add_endpoint_to_group" && Boolean(data.entity_id));
    }

    function guidedActionAvailability(row, data, now = Date.now()) {
      const report = overviewReport(data, row.reportKey);
      const age = reportFreshness(report, now);
      if (age.kind !== "fresh") return {available: false, reason: "Aggiorna l'analisi: il piano è assente, vecchio o senza una data verificabile."};
      if (row.bucket === "blocked_actions") return {available: false, reason: "Proposta bloccata: " + (readableReason(row.reason) || "risolvi il prerequisito nei dettagli.")};
      if (!row.queueable) return {available: false, reason: "Nessuna applicazione disponibile dal pannello per questa proposta."};
      if (reportHasFailure(report)) return {available: false, reason: "Il report contiene un errore: rigenera il piano prima di procedere."};
      const planStamp = Date.parse(reportTimestamp(report));
      const requiredSources = ["inventory", "audit_alexa_to_ha"];
      if (String(row.service).startsWith("yaml_") || String(row.reportKey).includes("yaml") || row.yamlPlanAction) requiredSources.push("audit_alexa_yaml");
      for (const key of requiredSources) {
        const source = overviewReport(data, key);
        if (reportFreshness(source, now).kind !== "fresh") return {available: false, reason: key === "audit_alexa_yaml"
          ? "Serve un audit recente dell'esposizione YAML prima dell'anteprima."
          : "Servono inventario e analisi recenti prima dell'anteprima."};
        if (Date.parse(reportTimestamp(source)) > planStamp + 1000) return {available: false, reason: key === "audit_alexa_yaml"
          ? "L'audit YAML è successivo al piano: rigenera la proposta."
          : "I dati sono cambiati dopo il piano: rigenera la proposta."};
      }
      const entity = (row.actionData || row.data || {}).entity_id;
      const yamlAudit = overviewReport(data, "audit_alexa_yaml");
      const observation = (Array.isArray(yamlAudit.data?.rows) ? yamlAudit.data.rows : []).find(source => source.entity_id === entity);
      if (guidedActionRequiresHa(row) && reportFreshness(yamlAudit, now).kind === "fresh" && observation?.issues?.includes("ha_entity_missing")) {
        return {available: false, reason: "Questa proposta richiede un'entità HA esistente. Risolvi il riferimento mancante e rigenera l'analisi."};
      }
      return {available: true, reason: row.bucket === "manual_review_actions"
        ? "Proposta da rivedere manualmente. L'anteprima non autorizza una modifica."
        : "Proposta generata automaticamente. Prima controlla oggetto ed effetto nell'anteprima."};
    }

    function guidedCause(row, fallback) {
      const raw = row.raw || {};
      const text = [row.section, row.status, row.reason, row.detail, ...(raw.issues || [])].join(" ");
      if (/ha_entity_missing|missing_ha_entity|entity_not_found_in_ha/.test(text)) return {label: "Entità non trovata in Home Assistant", rank: 0};
      if (/alexa_endpoint_missing|missing_alexa_endpoint/.test(text)) return {label: "Dispositivo non presente nell'inventario Alexa", rank: 1};
      if (/unsupported_domain_for_native_preview/.test(text)) return {label: "Dominio non supportato dall'anteprima nativa", rank: 2};
      if (/ha_area_mismatch|area_mismatch/.test(text)) return {label: "Stanza diversa dall'area Home Assistant", rank: 2};
      if (/homeless|no_room|roomless/.test(text)) return {label: "Dispositivo senza stanza Alexa", rank: 3};
      if (/excluded|exclude/.test(text)) return {label: "Esposizione del dispositivo da rivedere", rank: 4};
      return {label: fallback || "Proposta da rivedere", rank: 5};
    }

    function guidedProposalKey(row) {
      const stable = value => {
        if (Array.isArray(value)) return value.map(stable);
        if (value && typeof value === "object") return Object.fromEntries(Object.keys(value).sort().map(key => [key, stable(value[key])]));
        return value;
      };
      // Execution gates change approval state, not the proposed device effect.
      // Keep every selector, group ID and precondition in the effective key.
      const parameters = Object.fromEntries(Object.entries(row.actionData || row.data || {}).filter(([key]) => !["execute", "confirm"].includes(key)));
      return JSON.stringify([row.service, stable(parameters)]);
    }

    function preferGuidedProposal(candidate, current, data) {
      const stamp = row => Date.parse(reportTimestamp(overviewReport(data, row.reportKey))) || 0;
      const difference = stamp(candidate) - stamp(current);
      if (difference) return difference > 0;
      const caution = {blocked_actions: 3, manual_review_actions: 2, safe_actions: 1};
      const risk = (caution[candidate.bucket] || 0) - (caution[current.bucket] || 0);
      if (risk) return risk > 0;
      return String(candidate.reportKey).localeCompare(String(current.reportKey)) < 0;
    }

    function buildGuidedItems(source, data) {
      const groups = new Map();
      const entityPattern = /^[a-z_][a-z0-9_]*\.[a-z0-9_]+$/;
      const add = (row, group, reportKey, fallback, plan) => {
        const raw = row.raw || {};
        const ep = raw.endpoint || raw.source_endpoint || {};
        const d = row.actionData || row.data || {};
        const groupSource = raw.source_group || {};
        const entity = row.entity || ep.entity_id || d.entity_id;
        const endpoint = ep.endpoint_id_masked || raw.endpoint_id_masked || ep.endpoint_id || ep.id || raw.endpoint_id || d.endpoint_id;
        const groupIdentity = plan && row.service === "rename_group" ? groupSource.group_id_masked || raw.group_id_masked || groupSource.group_id || d.group_id : "";
        if (!entityPattern.test(entity || "") && !endpoint && !groupIdentity) return;
        const key = guidedIdentity({entity_id: entityPattern.test(entity || "") ? entity : "",
          endpoint_id_masked: endpoint, group_id_masked: groupIdentity});
        const object = readableAffectedObject({...row, target: "", name: row.name || ep.name || d.name || groupSource.name || ""});
        if (object === "Dispositivo non identificato") return;
        const cause = plan ? {label: "Proposta del piano da rivedere", rank: 5} : guidedCause(row, fallback);
        const observedAt = plan ? -1 : Date.parse(reportTimestamp(overviewReport(data, reportKey))) || 0;
        if (!groups.has(key)) groups.set(key, {id: key, object, entity: entity || "", group, causes: [], plans: [], reportKeys: [], diagnosticSources: [], primaryRank: 99, observationAt: -1, view: "rooms"});
        const item = groups.get(key);
        if (observedAt > item.observationAt) {
          item.causes = []; item.diagnosticSources = []; item.primaryRank = 99; item.observationAt = observedAt;
        }
        // A room-membership observation does not disprove an explicit HA-state
        // observation in the recent canonical YAML audit. Keep that dimension
        // until a subsequent canonical audit observes the entity again.
        const canonicalState = !plan && reportKey === "audit_alexa_yaml"
          && reportFreshness(overviewReport(data, reportKey)).kind === "fresh";
        const currentObservation = observedAt === item.observationAt || canonicalState;
        if (currentObservation && cause.rank < item.primaryRank) {item.primaryRank = cause.rank; item.primaryCause = cause.label; item.group = group; item.view = group === "rooms" ? "rooms" : group === "exposure" ? "yaml" : "native";}
        if (currentObservation && cause.label && !item.causes.includes(cause.label)) item.causes.push(cause.label);
        if (currentObservation && !plan && !item.diagnosticSources.includes(reportKey)) item.diagnosticSources.push(reportKey);
        if (!item.reportKeys.includes(reportKey)) item.reportKeys.push(reportKey);
        if (plan) {
          const identity = guidedProposalKey(plan);
          const index = item.plans.findIndex(current => guidedProposalKey(current) === identity);
          if (index < 0) item.plans.push(plan);
          else if (preferGuidedProposal(plan, item.plans[index], data)) item.plans[index] = plan;
        }
      };
      for (const row of source.rows || []) {
        if (["meta_groups", "ignored_homeless_endpoints", "allowed_external_endpoints_in_rooms", "empty_groups"].includes(row.section)) continue;
        add(row, "rooms", "audit_alexa_to_ha", auditProblemTitles[row.section] || "Stanza da verificare");
      }
      // Diagnose from the canonical audit, not older editors/rendered plans.
      // Their generation date does not establish a fresh HA state observation.
      const yamlAudit = overviewReport(data, "audit_alexa_yaml");
      const canonicalRows = Array.isArray(yamlAudit.data?.rows) ? yamlAudit.data.rows : null;
      if (canonicalRows) {
        for (const raw of canonicalRows) {
          if (!(raw.issues || []).length || !entityPattern.test(raw.entity_id || "")) continue;
          add({entity: raw.entity_id, name: raw.yaml_name || raw.ha_name || raw.alexa_names?.[0] || raw.entity_id,
            status: raw.status, raw}, "exposure", "audit_alexa_yaml", "Esposizione del dispositivo da rivedere");
        }
      } else {
        // Compatibility for older panel-data payloads, limited to audit rows.
        for (const row of source.insightRows || []) {
          if (priorityStatusIsOk(row.status) || row.category !== "yaml" || row.area !== "YAML" || !entityPattern.test(row.entity || "")) continue;
          add(row, "exposure", "audit_alexa_yaml", "Esposizione del dispositivo da rivedere");
        }
      }
      for (const row of source.planRows || []) {
        const key = String(row.reportKey || "");
        if (key.startsWith("build_native_")) continue;
        const group = key.includes("yaml") || key.includes("policy") ? "exposure" : key.includes("voice") || key.includes("rename") ? "voice" : "rooms";
        add(row, group, row.reportKey, readableReason(row.reason) || "Proposta da rivedere", row);
      }
      const native = overviewReport(data, "build_native_discovery_preview");
      for (const item of groups.values()) {
        const nativeAt = Date.parse(reportTimestamp(native)) || 0;
        const row = (Array.isArray(native.data?.rows) ? native.data.rows : []).find(row => row.entity_id === item.entity);
        if (!row || nativeAt < item.observationAt || reportFreshness(native).kind !== "fresh") continue;
        if ((row.warnings || []).includes("unsupported_domain_for_native_preview")) item.compatibility = "L'anteprima nativa non supporta questo dominio. Il supporto dello skill effettivo non è verificato da questa simulazione.";
        else if ((row.warnings || []).includes("unsupported_binary_sensor_device_class")) item.compatibility = "L'anteprima nativa non supporta questa classe di sensore. È un limite della simulazione, non una verifica del dispositivo reale.";
      }
      const canonical = canonicalAttention(data);
      if (canonical) return canonicalGuidedItems(groups, canonical, data);
      return Array.from(groups.values()).sort((a, b) => a.primaryRank - b.primaryRank || a.object.localeCompare(b.object, "it"));
    }

    function guidedText(tag, text, className = "") {
      const el = document.createElement(tag);
      el.textContent = text;
      if (className) el.className = className;
      return el;
    }

// Search all devices, including those which have no guided finding.
    function guidedDevices(report, query) {
      const inventory = deviceInventory();
      if (inventory) return {inventory, matches: filterDevices(inventory.devices, query, false)};
      // Old or incomplete reports are still useful for lookup, never for writes.
      const endpoints = report.available && Array.isArray(report.data?.endpoints)
        ? report.data.endpoints.filter(e => e?.name) : [];
      const devices = indexDevices(endpoints, new Map(endpoints.map(e => [e.endpoint_id_masked, new Set()])));
      return {inventory: null, matches: filterDevices(devices, query, false)};
    }

    function openGuidedDevice(device, query, revision) {
      const inventory = deviceInventory();
      if (!inventory || inventory.revision !== revision || queueBusy || state.deviceBusy
          || state.renameBusy || state.selectedActions.size) {
        setStatus("Elenco cambiato o coda in uso. Rivedi la coda e aggiorna la ricerca.", "bad");
        return;
      }
      const index = filterDevices(inventory.devices, query, false).findIndex(e =>
        !e.ambiguous && e.endpoint_id_masked === device.endpoint_id_masked);
      if (index < 0) return;
      state.editorOrigin = state.homeDevice ? {...state.homeDevice} : null;
      setView("actions");
      deviceField("search").value = query;
      deviceField("duplicates").checked = false;
      showDeviceEditor(true);
      state.devicePage = Math.floor(index / DEVICE_PAGE_SIZE);
      renderDeviceEditor();
      deviceField("endpoint").value = device.endpoint_id_masked;
      renderDeviceEditor();
      deviceField("pickers").hidden = true;
      deviceField("find").hidden = false;
      const operation = deviceField("operation");
      (operation.disabled ? deviceField("find") : operation).focus({preventScroll:true});
    }

    // A report saved before a restart or account switch is history, not a live check.
    function homeConnection() {
      const setup = state.data?.setup || {};
      const prior = overviewReport(state.data, "check_alexa_session");
      const session = setup.session_current === false ? "unknown" : setup.session || prior.session_state;
      const needsEntry = setup.amazon === "missing" && setup.has_config_entry === false;
      const instruction = needsEntry
        ? "ASM è configurato via YAML. Scegli Aggiungi integrazione e cerca Alexa Surface Manager. In Avanzate riporta la cartella dei report e le corrispondenze tra stanze, poi collega Amazon. Se la voce esiste già, riattivala e scegli Riconfigura."
        : setup.amazon === "missing"
        ? "Per leggere il catalogo, apri Alexa Surface Manager in Home Assistant e scegli Riconfigura per collegare Amazon."
        : "";
      const reasons = {
        expired: "Ricollega Amazon in Alexa Surface Manager, poi riprova la lettura.",
        rate_limited: "Lettura sospesa. Amazon ha limitato le richieste. Attendi prima di riprovare.",
        error: "Verifica dell’account non riuscita. Controlla l’accesso ad Amazon in ASM e riprova."
      };
      const problem = instruction || (Object.hasOwn(reasons, session) ? reasons[session] : "");
      const tested = session === "ok" && reportFreshness(prior).kind === "fresh" && !reportHasFailure(prior)
        && overviewReport(state.data, "inventory").reason !== "ERROR";
      return {instruction, needsEntry, problem, tested, session, historical:setup.inventory_current === false};
    }

    function homeButton(id, label, action, primary = false) {
      const el = guidedText("button", label, primary ? "primary" : "");
      el.type = "button";
      el.id = id;
      el.addEventListener("click", action);
      return el;
    }

    function homeReportCurrent(audit, inventory) {
      return reportFreshness(audit).kind === "fresh" && reportOutcome(audit, "audit_alexa_to_ha") === "complete"
        && Date.parse(reportTimestamp(audit)) >= Date.parse(reportTimestamp(inventory));
    }

    async function readHome(compare) {
      const connection = homeConnection();
      if (state.homeBusy || queueBusy || state.deviceBusy || state.renameBusy || connection.instruction) return;
      state.analysisNotice = "";
      if (compare && (connection.problem || connection.historical || !deviceInventory())) {
        state.homeNotice = "Rileggi dispositivi e stanze prima di ripetere il confronto.";
        renderHomeStart();
        renderGuidedWorklist();
        return;
      }
      const progress = message => {
        state.homeBusy = message;
        renderHomeStart();
      };
      let accessHint = "";
      const observed = async service => {
        const response = await runAction(service);
        if (["ha_session_expired", "alexa_session_expired"].includes(response?.error)) {
          accessHint = deviceErrors[response.error];
        }
        return response?.observed && response.outcome === "complete";
      };
      state.homeNotice = "";
      try {
        if (!compare && !connection.tested) {
          progress("Verifico l’accesso ad Alexa…");
          if (!await observed("check_alexa_session") || homeConnection().problem) {
            state.homeNotice = accessHint || "Accesso non verificato. Lettura interrotta.";
            return;
          }
        }
        progress(compare ? "Confronto le stanze con le aree di Home Assistant…" : "Leggo dispositivi, stanze e gruppi…");
        const service = compare ? "audit_alexa_to_ha" : "refresh_inventory";
        if (!await observed(service)) {
          state.homeNotice = accessHint || (compare ? "Confronto non verificato. Riprova dopo aver controllato l’accesso."
            : "Inventario non letto o incompleto. Riprova con «Leggi dispositivi e stanze».");
          return;
        }
        if (!compare) {
          await ensureInventoryPages();
          if (!deviceInventory() || homeConnection().historical) state.homeNotice = "Lettura incompleta. Aggiorna l’elenco per riprovare.";
        }
      } catch (error) {
        state.homeNotice = error instanceof PanelReadError ? error.message
          : "Operazione interrotta. Verifica la connessione e l’accesso a Home Assistant prima di riprovare.";
      } finally {
        state.homeBusy = "";
        renderHomeStart();
        renderGuidedWorklist();
      }
    }

    function renderHomeStart() {
      const box = document.getElementById("guided-start");
      if (!box) return;
      const inv = overviewReport(state.data, "inventory");
      const audit = overviewReport(state.data, "audit_alexa_to_ha");
      const connection = homeConnection();
      const available = !!inv.available;
      const old = available && (connection.historical || reportFreshness(inv).kind !== "fresh");
      const pending = editorPages.get(inv)?.pending;
      const complete = available && !old && !!deviceInventory();
      const compared = complete && homeReportCurrent(audit, inv);
      const blocked = !!(state.homeBusy || pending || queueBusy || state.deviceBusy || state.renameBusy);
      const first = !available && !inv.reason && !inv.history?.length;
      const history = inv.history?.[0];
      const last = available ? reportTimestamp(inv) : history?.generated_at;
      const steps = guidedText("ol", "", "start-track");
      steps.setAttribute("aria-label", "Primo avvio");
      const stages = [!!connection.tested && !connection.problem, complete, compared];
      for (const [index, label] of ["Accesso", "Dispositivi", "Confronto"].entries()) {
        const item = guidedText("li", label, stages[index] ? "done" : "");
        if (stages.indexOf(false) === index) item.setAttribute("aria-current", "step");
        steps.appendChild(item);
      }
      const title = connection.problem ? "Controlla il collegamento ad Alexa"
        : pending ? "Carico l’elenco dei dispositivi"
        : old ? "Aggiorna l’inventario precedente"
        : first ? "Cosa vede Alexa in casa?"
        : !available ? "Inventario non letto"
        : !complete ? "Inventario incompleto"
        : inv.counts.endpoints + (inv.counts.endpoints === 1 ? " dispositivo" : " dispositivi")
          + " in catalogo, " + inv.counts.groups + (inv.counts.groups === 1 ? " gruppo Alexa" : " gruppi Alexa");
      const heading = guidedText("h2", title);
      heading.id = "start-title";
      const body = guidedText("div", "", "start-body");
      const description = connection.problem || (first
        ? "Scopri quali dispositivi riconosce Alexa e in quali stanze si trovano. Il controllo salva un report in Home Assistant senza accendere o spostare nulla."
        : old ? "Questi dati provengono da una lettura precedente. Ripeti la lettura con l’account attuale."
        : inv.reason === "ERROR" ? "Premi «Leggi dispositivi e stanze» per ricontrollare l’accesso ad Alexa e ripetere la lettura. Le assegnazioni restano invariate."
        : !complete ? inventoryMessage() || "Ripeti la lettura prima di verificare le assegnazioni o preparare modifiche."
        : !compared ? "Ora puoi controllare se le stanze di Alexa corrispondono alle aree di Home Assistant. Il confronto non cambia le assegnazioni."
        : "Confronto con Home Assistant del " + formatShortDate(reportTimestamp(audit)) + ". Cerca un dispositivo per vedere le differenze.");
      body.append(heading, guidedText("p", description));
      if (last) body.appendChild(guidedText("p", "Ultima lettura del catalogo · " + formatShortDate(last), "muted"));
      const controls = guidedText("div", "", "home-actions");
      if (connection.instruction || (connection.problem && connection.session !== "rate_limited")) {
        const link = guidedText("a", connection.needsEntry ? "Apri Dispositivi e servizi" : "Apri Alexa Surface Manager");
        link.href = connection.needsEntry ? "/config/integrations" : "/config/integrations/integration/alexa_surface_manager";
        link.target = "_top";
        controls.appendChild(link);
      }
      if (!connection.instruction) {
        if (complete && !connection.problem) {
          const compare = homeButton("start-compare", compared ? "Ripeti confronto" : "Confronta con Home Assistant", () => readHome(true), !compared);
          compare.disabled = blocked;
          controls.appendChild(compare);
        }
        const read = homeButton("start-read", complete ? "Aggiorna elenco" : "Leggi dispositivi e stanze", () => readHome(false), !complete || !!connection.problem);
        read.disabled = blocked;
        controls.appendChild(read);
      } else {
        const check = homeButton("start-reload", "Ricontrolla configurazione", async () => {
          check.disabled = true;
          try { await loadData(); } catch (error) { setStatus(String(error), "bad"); }
          finally { check.disabled = false; }
        });
        check.disabled = blocked;
        controls.appendChild(check);
      }
      if (workspace.enabled && !workspace.devices && complete) {
        controls.appendChild(homeButton("start-devices", "Esplora dispositivi", () => openWorkspaceView("devices"), compared));
      }
      const note = guidedText("details", "", "home-info");
      note.append(guidedText("summary", "Come vengono usati i dati"),
        guidedText("p", "Collega Amazon direttamente in Alexa Surface Manager. ASM salva nomi e assegnazioni nella cartella dei report di Home Assistant. Puoi cambiarla nelle opzioni di ASM."),
        guidedText("p", "Per pubblicare nuove entità serve un collegamento Smart Home fra Home Assistant e Alexa. Il confronto rilegge Alexa e salva un report. Non pubblica dispositivi e non modifica le stanze."));
      if (!workspace.enabled && (connection.instruction || first)) note.open = true;
      box.replaceChildren();
      box.className = complete && !connection.problem ? "home-ready" : "home-setup";
      box.dataset.first = String(first && !overviewHasData(state.data));
      if (!complete || connection.problem || (!compared && connection.tested)) box.appendChild(steps);
      box.append(body, controls);
      if (state.homeBusy || state.homeNotice) box.appendChild(guidedText("p", state.homeBusy || state.homeNotice, state.homeBusy ? "muted" : "home-warning"));
      box.appendChild(note);
      const section = document.getElementById("device-browser");
      if (section) section.hidden = !available;
      const hero = document.getElementById("overview-hero");
      if (hero) {
        hero.hidden = first && !overviewHasData(state.data);
        if (hero.hidden) hero.replaceChildren();
        else renderOverviewHero(hero, blocked);
      }
    }


    function homeTypes(device) {
      const categories = {LIGHT:"Luce", SMARTPLUG:"Presa", SWITCH:"Interruttore", INTERIOR_BLIND:"Tapparella",
        EXTERIOR_BLIND:"Tapparella esterna", THERMOSTAT:"Termostato", TEMPERATURE_SENSOR:"Sensore di temperatura",
        DOOR:"Porta", CONTACT_SENSOR:"Sensore di apertura", MOTION_SENSOR:"Sensore di movimento", TV:"Televisore",
        ALEXA_VOICE_ENABLED:"Dispositivo con Alexa", SPEAKER:"Altoparlante", SCENE_TRIGGER:"Scena", OTHER:"Altro"};
      const values = Array.isArray(device.display_categories) && device.display_categories.length
        ? device.display_categories : device.appliance_types;
      return [...new Set((Array.isArray(values) ? values : []).filter(v => typeof v === "string")
        .map(v => Object.hasOwn(categories, v) ? categories[v] : v))].join(", ") || "Tipo non indicato";
    }

    function homeDetails(device, inventory, findings) {
      const ha = device.ha || {};
      const rooms = [...(inventory?.assignments.get(device.endpoint_id_masked) || [])];
      const source = findings.get(guidedIdentity(hasHomeEntity(device)
        ? device : {endpoint_id_masked:device.endpoint_id_masked}));
      const sources = source?.diagnosticSources || [];
      const since = Date.parse(reportTimestamp(overviewReport(state.data, "inventory")));
      // Older reports remain accessible in the worklist, never as current device warnings.
      const cause = inventory && !homeConnection().historical && sources.length && sources.every(key => {
        const report = overviewReport(state.data, key);
        return reportFreshness(report).kind === "fresh" && !reportHasFailure(report)
          && Date.parse(reportTimestamp(report)) >= since;
      }) ? source : null;
      const desired = ha.desired_room || ha.area;
      const isMissing = inventory && ha.status === "found" && desired &&
        !rooms.some(r => groupNameKey(r.name) === groupNameKey(desired));
      const warnings = [];
      if (device.ambiguous) warnings.push("Scelta ambigua. Alexa ha più voci che ASM non riesce a distinguere. Le modifiche sono bloccate.");
      else if (device.duplicate) warnings.push(device.sharedAlias ? "Un altro dispositivo usa uno degli stessi nomi. Controlla la stanza prima di scegliere." : "Due o più dispositivi hanno questo nome. Controlla la stanza prima di scegliere.");
      if (ha.status === "missing") warnings.push("Entità non trovata in Home Assistant");
      if (ha.status === "unavailable") warnings.push("Entità non disponibile in Home Assistant.");
      if (isMissing) warnings.push("Per quest’area la stanza Alexa prevista è «" + desired + "». Se la differenza è voluta, puoi lasciarla così.");
      if (ha.status === "found" && !ha.area) warnings.push("Nessuna area assegnata in Home Assistant.");
      if (inventory && !rooms.length && device.entity_id && !isMissing && ha.status === "found") warnings.push("Dispositivo senza stanza Alexa");
      for (const label of cause?.causes || []) {
        if (ha.status === "found" && desired && ["Stanza diversa dall'area Home Assistant", "Dispositivo senza stanza Alexa"].includes(label)) continue;
        warnings.push(label);
      }
      return {device, rooms, cause, warnings:[...new Set(warnings)], type:homeTypes(device)};
    }

    function homeEditAllowed(device, inventory) {
      const account = homeConnection();
      return inventory && !device.ambiguous && !account.problem && !account.historical && !state.homeBusy
        && !state.selectedActions.size && !queueBusy && !state.deviceBusy && !state.renameBusy;
    }

    function closeDeviceCard(restore = true) {
      const opened = state.homeDevice;
      state.homeDevice = null;
      const panel = document.getElementById("device-card");
      panel.hidden = true;
      panel.replaceChildren();
      document.getElementById("home-content").hidden = false;
      if (!opened || !restore) return;
      if (opened.roomOrigin) setView("rooms");
      else if (workspace.enabled) renderWorkspace();
      const target = document.getElementById(opened.returnId) || document.getElementById("guided-search");
      target?.focus?.({preventScroll:true});
      if (typeof window !== "undefined") window.scrollTo({top:opened.scroll, behavior:"instant"});
    }

    function homeAssistantType(ha) {
      const domains = {light:"Luce", switch:"Interruttore", cover:"Apertura", climate:"Climatizzazione",
        binary_sensor:"Sensore a due stati", sensor:"Sensore", fan:"Ventilatore", media_player:"Lettore multimediale", lock:"Serratura"};
      const covers = {shutter:"Tapparella", blind:"Veneziana", awning:"Tenda da sole", curtain:"Tenda",
        door:"Porta", garage:"Porta del garage", gate:"Cancello", window:"Finestra", shade:"Tenda oscurante"};
      if (ha.domain === "cover" && Object.hasOwn(covers, ha.device_class)) return covers[ha.device_class];
      if (ha.domain === "switch" && ha.device_class === "outlet") return "Presa";
      return Object.hasOwn(domains, ha.domain) ? domains[ha.domain] : ha.domain;
    }

    function speakerName(member, device) {
      if (member.voice_enabled !== true && !device?.display_categories?.includes("ALEXA_VOICE_ENABLED")) return "";
      return member.member_name || device?.name || "Assistente vocale senza nome";
    }

    function renderLightStatus(host, master = "", refreshed = false) {
      if (!host) return;
      const snap = state.data?.light_status;
      const rows = (snap?.rows || []).filter(row => !master || row.master_entity === master);
      host.replaceChildren();
      const container = master ? host : host.parentElement;
      // When a binding disappears during refresh, keep the explanation and retry
      // button on the previously visible card, without adding them to every device.
      container.hidden = !snap || (!refreshed && (master || snap.available) && !rows.length);
      if (container.hidden) return;
      const names = new Map((state.data?.light_candidates?.lights || []).map(x => [x.entity_id, x.name]));
      const moment = stamp => new Date(stamp * 1000).toLocaleString("it-IT", {
        day:"2-digit", month:"2-digit", hour:"2-digit", minute:"2-digit", second:"2-digit"
      });
      if (!snap.available) {
        host.appendChild(guidedText("p", "Stato non disponibile. Controlla le regole delle luci composte.", "home-warning"));
      } else if (!rows.length) {
        host.appendChild(guidedText("p", master ? "Questa luce non risulta più abbinata."
          : "Nessun abbinamento tra relè e lampadina disponibile.", "muted"));
      }
      for (const row of rows) {
        const item = guidedText("section", "", "light-observation");
        const value = row.bulb_state === "on" ? "Accesa" : row.bulb_state === "off" ? "Spenta" : "";
        const [title, reason] = ({
          power_off: ["Spenta", "Il relè ha interrotto l’alimentazione."],
          power_unknown: ["Alimentazione incerta", "Home Assistant non conferma lo stato del relè."],
          bulb_unavailable: ["Stato da verificare", "Il relè è acceso. La lampadina non comunica il suo stato."],
          waiting: ["In attesa di conferma", "Il relè è acceso. Manca un nuovo stato della lampadina dopo l’accensione."],
          estimated: ["Stato stimato", "Il relè è acceso. Home Assistant stima che la lampadina sia " + (row.estimate === "on" ? "accesa." : "spenta.")],
          reported: [value, "Il relè è acceso. Home Assistant ha ricevuto un aggiornamento della lampadina dopo il ritorno della corrente."]
        })[row.status] || ["Stato da verificare", ""];
        const name = master ? "Luce composta" : names.get(row.master_entity) || row.master_entity;
        item.append(guidedText("h3", name + " · " + title), guidedText("p", reason));
        const when = row.reported_at ? " · " + moment(row.reported_at) : "";
        item.appendChild(guidedText("p", row.status === "reported" ? "Ultimo riscontro HA" + when
          : value ? "Ultimo stato noto della lampadina · " + value.toLowerCase() + when
          : "Nessuno stato precedente disponibile", "muted"));
        host.appendChild(item);
      }
      const footer = guidedText("div", "", "light-reading");
      const note = guidedText("span", "Lettura HA · " + moment(snap.checked_at), "muted");
      note.setAttribute("role","status");
      const refresh = homeButton(master ? "refresh-light" : "refresh-lights", "Aggiorna stato", async () => {
        const data = state.data;
        refresh.disabled = true;
        note.textContent = "Lettura in corso…";
        try {
          const response = await authFetch("/api/alexa_surface_manager/panel-data?light_status=1");
          if (!response.ok) throw new Error();
          const next = await readJson(response);
          if (!Array.isArray(next?.rows) || typeof next.available !== "boolean" || !Number.isFinite(next.checked_at)) throw new Error();
          if (state.data !== data || data.light_status !== snap || !refresh.isConnected) return;
          data.light_status = next;
          renderLightStatus(host, master, true);
          if (master) renderLightStatus(document.getElementById("composite-list"));
        } catch {
          note.textContent = "Aggiornamento non riuscito. Dati precedenti del " + moment(snap.checked_at);
        } finally {
          refresh.disabled = false;
        }
      });
      footer.append(note, refresh);
      host.appendChild(footer);
    }

    function hasHomeEntity(device) {
      return !!device?.entity_id && device.ha?.status !== "unlinked"
        && (!device.manufacturer || device.manufacturer === "Home Assistant");
    }

    // A reference in the Alexa catalog can point at a different HA installation.
    function deviceLinkStatus(device) {
      if (!hasHomeEntity(device)) return "other";
      const status = device.ha?.status;
      if (status === "found") return "ha";
      return status === "missing" || status === "unavailable" ? status : "unknown";
    }

    function renderDeviceCard(detail, inventory) {
      const panel = document.getElementById("device-card");
      const opened = state.homeDevice;
      if (!opened || !panel) return;
      panel.hidden = false;
      document.getElementById("home-content").hidden = true;
      panel.replaceChildren(homeButton("device-back", opened.roomOrigin ? "Torna alla stanza" : "Torna ai risultati", () => closeDeviceCard()));
      const device = detail?.device;
      if (!inventory || inventory.revision !== opened.revision || device?.endpoint_id_masked !== opened.id) {
        panel.appendChild(guidedText("h2", "L’elenco è cambiato. " + (opened.roomOrigin ? "Torna alla stanza" : "Torna ai risultati") + " e scegli di nuovo il dispositivo."));
        return;
      }
      const {rooms, type, warnings, cause} = detail;
      const report = editorInventoryReport();
      const ha = device.ha || {};
      const title = guidedText("h2", device.name);
      title.id = "device-card-title";
      title.tabIndex = -1;
      panel.append(title, guidedText("p", "Elenco Alexa letto il " + resolveReportDate(report), "muted"));
      const comparison = guidedText("div", "", "device-comparison");
      const column = (heading, values) => {
        const col = guidedText("section", "");
        const table = guidedText("dl", "");
        for (const [label, value] of values) {
          if (value) table.append(guidedText("dt", label), guidedText("dd", value));
        }
        col.append(guidedText("h3", heading), table);
        comparison.appendChild(col);
      };
      const aliases = [...new Set([device.endpoint_name, device.legacy_name].filter(n => n && n !== device.name))];
      const devices = new Map(inventory.devices.map(d => [d.endpoint_id_masked, d]));
      const voices = rooms.map(g => {
        const names = report.data.members.filter(m => m.group_id_masked === g.group_id_masked && m.member_id_masked !== device.endpoint_id_masked)
          .map(m => speakerName(m, devices.get(m.member_id_masked))).filter(Boolean);
        return names.length ? names.join(", ") + " (" + g.name + ")" : "";
      }).filter(Boolean);
      column("Alexa", [["Nome", device.name], ["Tipo", type], ["Stanze e gruppi", rooms.map(g => g.name).join(", ") || "Nessuna assegnazione"],
        ["Echo e altri assistenti nello stesso gruppo", voices.join(" · ") || "Nessuno identificato"],
        ["Altri nomi nel catalogo", aliases.join(", ")], ["Produttore", device.manufacturer]]);
      const status = {ha:"Entità trovata",missing:"Entità non trovata",unavailable:"Entità non disponibile",
        other:"Nessun riferimento HA",unknown:"Collegamento da verificare"};
      const haState = deviceLinkStatus(device);
      column("Home Assistant", [["Nome", ha.name], ["Tipo", homeAssistantType(ha)],
        ["Area", ha.area || (haState === "ha" ? "Non assegnata" : "")],
        ["Piano", device.ha_floor], ["Stanza Alexa prevista", ha.desired_room !== ha.area ? ha.desired_room : ""],
        ["Entità", hasHomeEntity(device) ? device.entity_id : ""], ["Collegamento", status[haState]]]);
      panel.appendChild(comparison);
      if (hasHomeEntity(device) && device.manufacturer === "Home Assistant") {
        const light = guidedText("div", "");
        panel.appendChild(light);
        renderLightStatus(light, device.entity_id);
      }
      if (workspace.enabled) workspacePeers(panel, device, inventory);
      if (voices.length) panel.appendChild(guidedText("p", "Controlla se tra gli assistenti compare l’Echo a cui parli. L’elenco non indica quale ha sentito la frase.", "muted"));
      const controls = {PowerController:"Accensione e spegnimento", BrightnessController:"Luminosità", ColorController:"Colore",
        ColorTemperatureController:"Temperatura del bianco", RangeController:"Regolazione intervallo", PercentageController:"Percentuale",
        ThermostatController:"Temperatura", ModeController:"Modalità"};
      const caps = (Array.isArray(device.capabilities) ? device.capabilities : []).filter(v => typeof v === "string");
      const readable = caps.map(v => v.replace(/^Alexa\./,"")).filter(v => Object.hasOwn(controls,v)).map(v => controls[v]);
      if (readable.length) panel.appendChild(guidedText("p", "Funzioni indicate da Alexa, da provare con l’Echo · " + [...new Set(readable)].join(", ")));
      if (caps.length || ha.device_class) {
        const technical = guidedText("details", "", "home-info");
        technical.append(guidedText("summary","Dettagli tecnici"));
        if (caps.length) technical.append(guidedText("p", "Interfacce Alexa · " + caps.join(", ")));
        if (ha.device_class) technical.append(guidedText("p", "Classe in Home Assistant · " + ha.device_class));
        panel.appendChild(technical);
      }
      for (const warning of warnings) panel.appendChild(guidedText("p", warning, "home-warning"));
      const account = homeConnection();
      if (account.problem || account.historical) panel.appendChild(guidedText("p", "Dati precedenti. Ripeti la lettura prima di modificare il dispositivo.", "home-warning"));
      else if (state.selectedActions.size) panel.appendChild(guidedText("p", "Hai già una bozza in coda. Rivedila prima di preparare altre modifiche.", "muted"));
      const actions = guidedText("div", "", "home-actions");
      if (homeEditAllowed(device, inventory)) {
        actions.appendChild(homeButton("device-edit", "Modifica nome o stanza su Alexa", () => {
          if (!homeEditAllowed(device, deviceInventory())) return setStatus("Aggiorna l’elenco e controlla la coda prima di continuare.", "bad");
          openGuidedDevice(device, "", opened.revision);
        }, true));
        panel.appendChild(guidedText("p", "Puoi preparare una bozza e controllarla prima di confermare. Il nome e l’area in Home Assistant restano invariati.", "muted"));
      }
      if (workspace.enabled && (/^(light|switch)[.]/.test(device.entity_id || "") || (device.display_categories || []).includes("LIGHT"))) {
        actions.appendChild(homeButton("device-light", "Prepara una luce composta", openLightPlan));
      }
      if (state.selectedActions.size) actions.appendChild(homeButton("device-review-queue", "Rivedi la coda", openQueueReview));
      if (cause) actions.appendChild(homeButton("device-findings", "Vedi cosa controllare", () => {
        closeDeviceCard(false);
        workspace.devices = false;
        if (workspace.enabled) renderWorkspace();
        state.guidedSelection = cause.id;
        state.guidedPreview = null;
        state.guidedShowAll = true;
        renderGuidedWorklist();
        document.getElementById("overview-recs").querySelector(".guided-object-detail")?.scrollIntoView({block:"start"});
      }));
      panel.appendChild(actions);
    }

    function clearDeviceFilters() {
      resetWorkspaceFilters();
      state.deviceSearchOffset = 0;
      state.guidedSearch = "";
      state.deviceReviewOnly = false;
      state.guidedShowAll = false;
      const input = document.getElementById("guided-search");
      input.value = "";
      renderGuidedWorklist();
      if (!globalThis.matchMedia?.("(pointer: coarse)")?.matches) input.focus?.();
    }

    function renderGuidedDevices(items = []) {
      const box = document.getElementById("guided-devices");
      if (!box) return;
      const query = String(state.guidedSearch || "").trim();
      document.getElementById("device-browser")?.toggleAttribute?.("data-searching", !!query || !!state.deviceReviewOnly);
      box.replaceChildren();
      const report = overviewReport(state.data, "inventory");
      box.hidden = !query && !report.available;
      if (needsInventoryPages(report) && !editorPages.has(report)) {
        state.catalogRequested = true;
        ensureInventoryPages()?.then(() => {
          if (report === overviewReport(state.data, "inventory")) {
            renderHomeStart();
            renderGuidedWorklist();
          }
        });
      }
      const {inventory, matches} = guidedDevices(report, query);
      const note = inventoryMessage();
      const findings = new Map(items.map(item => [item.id, item]));
      const results = workspaceFilter(matches.map(d => homeDetails(d, inventory, findings)), inventory);
      const flagged = results.filter(r => r.warnings.length);
      const filtered = state.deviceReviewOnly ? flagged : results;
      const check = document.getElementById("device-review-only");
      if (check) check.checked = !!state.deviceReviewOnly;
      const count = document.getElementById("device-review-count");
      if (count) count.textContent = "(" + flagged.length + ")";
      const clear = document.getElementById("device-clear-filters");
      const narrowed = query || (workspace.enabled && workspace.devices && (workspace.source || workspace.type || workspace.duplicates));
      if (clear) clear.disabled = !narrowed && !state.deviceReviewOnly;
      const size = 10;
      const offset = Math.min(state.deviceSearchOffset || 0, Math.max(0, Math.ceil(filtered.length / size) - 1) * size);
      const summary = guidedText("h2", (state.deviceReviewOnly ? "Da esaminare" : narrowed ? "Risultati" : inventory ? "Tutti i dispositivi" : "Dati disponibili")
        + " · " + filtered.length);
      summary.setAttribute("role", "status");
      box.appendChild(summary);
      if (!inventory) box.appendChild(guidedText("p", note || (report.available
        ? "Elenco incompleto o scaduto. Aggiorna l’elenco per verificare tutti i dispositivi e le stanze."
        : "Inventario non letto. Aggiorna l’elenco per cercare i dispositivi."), "muted"));
      if (!filtered.length && inventory) box.appendChild(guidedText("p", !inventory.devices.length ? "Nessun dispositivo in catalogo."
        : state.deviceReviewOnly ? "Nessun dispositivo da esaminare con questi filtri. Usa «Azzera filtri» per vedere anche gli altri."
        : !query && narrowed ? "Nessun dispositivo con questi filtri. Usa «Azzera filtri» per vedere tutti i dispositivi."
        : "Nessun dispositivo corrisponde alla ricerca. Prova con una parte del nome o azzera i filtri."));
      for (const [index, detail] of filtered.slice(offset,offset+size).entries()) {
        const {device, rooms, warnings, type} = detail;
        const row = guidedText(inventory ? "button" : "div", "", "guided-object");
        row.id = "home-row-" + (offset + index);
        const info = [type, rooms.map(g => g.name).join(", "), hasHomeEntity(device) ? device.entity_id : device.manufacturer].filter(Boolean);
        row.append(guidedText("strong", device.name), guidedText("span", info.join(" · "), "device-info"));
        if (warnings.length) row.appendChild(guidedText("span", warnings[0], "device-warning"));
        if (inventory) {
          row.type = "button";
          row.appendChild(guidedText("span", "Apri dispositivo", "device-open"));
          row.addEventListener("click", () => {
            if (inventory.revision !== deviceInventory()?.revision) {
              setStatus("Inventario cambiato o scaduto. Ripeti la lettura.", "bad");
              return;
            }
            state.homeDevice = {id:device.endpoint_id_masked, returnId:row.id, revision:inventory.revision,
              scroll:typeof window === "undefined" ? 0 : window.scrollY};
            renderDeviceCard(detail, inventory);
            if (workspace.enabled) renderWorkspace();
            document.getElementById("device-card-title")?.focus?.({preventScroll:true});
            document.getElementById("device-card").scrollIntoView({block:"start"});
          });
        }
        box.appendChild(row);
      }
      if (filtered.length > size) {
        const pager = guidedText("div", "", "home-actions");
        for (const [label, step] of [["Precedenti", -size], ["Successivi", size]]) {
          const b = guidedText("button", label);
          b.disabled = offset + step < 0 || offset + step >= filtered.length;
          b.addEventListener("click", () => {
            state.deviceSearchOffset = offset + step;
            renderGuidedWorklist();
            box.scrollIntoView({block:"start"});
          });
          pager.appendChild(b);
        }
        pager.appendChild(guidedText("span", (offset + 1) + "–" + Math.min(filtered.length, offset + size) + " di " + filtered.length));
        box.appendChild(pager);
      }
      if (state.homeDevice) {
        const d = inventory?.devices.find(d => d.endpoint_id_masked === state.homeDevice.id);
        renderDeviceCard(d && homeDetails(d, inventory, findings), inventory);
      }
    }


    // Store only the layout preference. Searches and device identifiers stay in memory.
    const workspacePreference = "alexaSurfaceManager.workspace.v1";
    function preferredWorkspace() {
      try { return localStorage.getItem(workspacePreference) !== "classic"; }
      catch { return true; }
    }
    const workspace = {enabled:false, devices:false, source:"", type:"", duplicates:false, editorOpen:false};
    function workspacePage() {
      if (state.view === "dashboard") return workspace.devices || state.homeDevice ? "devices" : "home";
      if (state.view === "actions" && workspace.editorOpen) return "devices";
      return ({inventory:"devices", actions:"history", rooms:"rooms", history:"history"})[state.view] || "tools";
    }

    function openWorkspaceView(view) {
      if (state.homeDevice) closeDeviceCard(false);
      workspace.devices = view === "devices";
      setView(workspace.devices || view === "home" ? "dashboard" : view);
      window.scrollTo({top:0});
      const touch = globalThis.matchMedia?.("(pointer: coarse)")?.matches;
      const focus = workspace.devices && !touch && !document.getElementById("device-browser").hidden
        ? document.getElementById("guided-search") : document.querySelector('#workspace-nav [aria-current="page"]');
      if (workspace.enabled) focus?.focus({preventScroll:true});
    }

    function openWorkspaceDevice(mask, returnElement) {
      const inventory = deviceInventory();
      if (!inventory?.devices.some(e => e.endpoint_id_masked === mask)) {
        setStatus("Il dispositivo non è più in elenco. Aggiorna il catalogo.", "bad");
        return;
      }
      state.homeDevice = {id:mask, revision:inventory.revision, roomOrigin:true,
        returnId:returnElement.id, scroll:window.scrollY};
      setView("dashboard");
      document.getElementById("device-card-title")?.focus({preventScroll:true});
      document.getElementById("device-card").scrollIntoView({block:"start"});
    }

    function workspaceFilter(results, inventory) {
      if (!workspace.enabled || !workspace.devices) return results;
      const types = document.getElementById("workspace-type");
      const values = [...new Set((inventory?.devices || results.map(r => r.device)).map(homeTypes))];
      if (workspace.type && !values.includes(workspace.type)) values.push(workspace.type);
      types.replaceChildren(new Option("Tutti i tipi",""), ...values.sort((a,b) => a.localeCompare(b,"it")).map(v => new Option(v,v)));
      types.value = workspace.type;
      document.getElementById("workspace-source").value = workspace.source;
      document.getElementById("workspace-duplicates").checked = workspace.duplicates;
      return results.filter(({device, type}) => (!workspace.type || type === workspace.type)
        && (!workspace.source || workspace.source === deviceLinkStatus(device))
        && (!workspace.duplicates || device.duplicate));
    }

    function workspacePeers(panel, device, inventory) {
      if (!device.duplicate) return;
      const aliases = d => [d.name, d.endpoint_name, d.legacy_name].filter(Boolean).map(groupNameKey);
      const names = new Set(aliases(device));
      const peers = inventory.devices.filter(d => aliases(d).some(n => names.has(n)));
      if (peers.length < 2) return;
      const list = guidedText("div", "", "device-comparison");
      panel.append(guidedText("h3", "Nome o alias in comune"),
        guidedText("p", "Controlla tipo, stanza e origine. Due voci con lo stesso nome possono essere dispositivi diversi."), list);
      for (const d of peers) {
        const rooms = [...inventory.assignments.get(d.endpoint_id_masked)].map(g => g.name).join(", ");
        const row = guidedText("section", "");
        row.append(guidedText("strong", d.name + (d === device ? " · in esame" : "")),
          guidedText("p", [homeTypes(d), rooms || "Senza stanza", d.manufacturer].filter(Boolean).join(" · ")),
          guidedText("code", hasHomeEntity(d) ? d.entity_id : "Senza riferimento HA"), guidedText("p", "ID Alexa mascherato · " + d.endpoint_id_masked, "muted"));
        if (d !== device) {
          const choose = guidedText("button", "Apri " + d.name);
          choose.type = "button";
          choose.addEventListener("click", () => {
            if (inventory.revision !== deviceInventory()?.revision) return setStatus("Ripeti la lettura del catalogo.", "bad");
            state.homeDevice.id = d.endpoint_id_masked;
            renderGuidedWorklist();
            document.getElementById("device-card-title")?.focus();
          });
          row.append(choose);
        }
        list.append(row);
      }
    }

    function toolKey(entry) {
      return entry.service + "/" + (entry.format || entry.preset || "");
    }

    function openWorkspaceTool(service, variant = "") {
      const entry = toolCatalog.find(item => toolKey(item) === service + "/" + variant);
      if (!entry) return setStatus("Strumento non disponibile.", "bad");
      state.toolCategory = state.toolRisk = "all";
      state.toolSearch = entry.task;
      document.getElementById("tool-search").value = entry.task;
      document.getElementById("workspace-directory").open = false;
      openWorkspaceView("tools");
      const card = [...document.querySelectorAll("#tool-cards .tool-card")].find(el => el.dataset.tool === toolKey(entry));
      if (!card) return;
      card.focus({preventScroll:true});
      card.scrollIntoView({block:"center"});
    }

    function toolRequirement(entry) {
      if (entry.availability) return entry.availability;
      if (entry.format) return "Prima esegui «Confronta con Home Assistant» nella pagina iniziale.";
      const needs = {
        start_discovery:"Nel modulo indica l’identificativo della skill e la versione da provare.",
        build_master_feature_create_plan:"Scegli il relè e la lampadina. Il codice YAML va installato separatamente.",
        build_approved_policy_plan:"Se la lista è vuota, prova «Rivedi le regole di esclusione».",
        rollback_apply_report:"Scegli un report di correzione o di assegnazione delle aree.",
        diff_inventory:"Se hai una sola lettura, aggiorna l’elenco e riprova.",
        build_post_discovery_drift:"Servono una ricerca eseguita e il confronto tra due elenchi.",
        run_voice_ready_check:"Se manca il file alexa.yaml, i controlli che lo usano restano esclusi.",
        build_voice_ready_report:"Per aggiornare anche i dati di partenza, avvia l’analisi completa.",
        apply_ha_area_suggestions:"Prepara prima i suggerimenti per le aree di Home Assistant.",
        render_alexa_yaml:"Prima verifica la configurazione dei dispositivi esposti ad Alexa.",
        apply_alexa_yaml_plan:"Prepara prima un piano di esposizione.",
        apply_policy:"Prepara l’anteprima delle regole o il piano delle regole scelte.",
        apply_semantic_policy:"Prepara l’anteprima delle regole dei dispositivi composti.",
        apply_repair_plan:"Prepara prima il piano di correzione.",
        build_autofix_plan:"Parti dal piano di correzione.",
        apply_autofix_plan:"Prepara prima il piano delle correzioni automatiche.",
        build_native_discovery_preview:"Serve il file alexa.yaml. La prova resta in Home Assistant.",
        build_native_handler_fixtures:"Prima prepara la simulazione dei comandi.",
        build_native_dispatch_dry_run:"Prima genera i dati di prova per la compatibilità."
      };
      if (needs[entry.service]) return needs[entry.service];
      if (entry.service.startsWith("build_native_")) return "Prima genera l’anteprima dei dispositivi per Alexa.";
      if (entry.category === "esposizione") return "Questa verifica usa il file alexa.yaml di Home Assistant.";
      if (entry.risk === "dry") return "Puoi esaminare la proposta senza applicarla.";
      return "Trovi il risultato in " + (workspace.enabled ? "Attività." : "Storico.");
    }

    function renderWorkspaceIndex(entries) {
      const host = document.getElementById("workspace-index");
      document.getElementById("tool-reset").hidden = !state.toolSearch && state.toolCategory === "all" && state.toolRisk === "all";
      if (!host || !workspace.enabled) return;
      host.replaceChildren();
      const routes = new Set(["Casa","Dispositivi","Stanze e gruppi","Attività","Strumenti", ...entries.map(e => e.route.split(" / ")[0])]);
      for (const route of routes) {
        const groupEntries = entries.filter(e => e.route.split(" / ")[0] === route);
        if (!groupEntries.length) continue;
        const group = guidedText("section","");
        group.append(guidedText("h3", route));
        for (const entry of groupEntries) {
          const row = guidedText("button", entry.task);
          row.type = "button";
          row.dataset.tool = toolKey(entry);
          const hint = entry.service === "delete_endpoint" ? "Solo da Home Assistant"
            : entry.service === "delete_group" ? "Solo anteprima dal piano"
            : entry.service === "build_approved_yaml_plan" ? "Dalla coda"
            : entry.service === "rename_group" ? "Da Stanze"
            : entry.availability ? "Dalla scheda del dispositivo"
            : entry.simulation ? "Simulazione" : entry.action;
          row.append(guidedText("small",hint));
          row.addEventListener("click", () => openWorkspaceTool(entry.service, entry.format || entry.preset));
          group.append(row);
        }
        host.append(group);
      }
      if (!entries.length) host.append(guidedText("p","Nessun comando con questi filtri."));
    }

    function renderWorkspace() {
      const active = workspace.enabled, page = workspacePage();
      const nav = document.getElementById("workspace-nav");
      if (!nav) return;
      nav.hidden = !active;
      document.getElementById("workspace-toggle").textContent = active ? "Vista classica" : "Vista guidata";
      document.body.dataset.space = active ? page : "";
      renderLightStatus(document.getElementById("composite-list"));
      document.getElementById("guided-search-label").textContent = active && workspace.devices
        ? "Cerca un dispositivo" : "Cerca un dispositivo o un problema";
      document.getElementById("device-return").textContent = active ? "Torna ai dispositivi" : "Torna all’editor";
      document.getElementById("mode-bar").hidden = active;
      for (const btn of nav.querySelectorAll("button")) {
        if (btn.dataset.space === page) btn.setAttribute("aria-current","page");
        else btn.removeAttribute("aria-current");
      }
      for (const id of ["workspace-device-tools","workspace-filters"]) {
        document.getElementById(id).hidden = !active || !workspace.devices;
      }
      for (const id of ["workspace-directory","workspace-shortcuts"]) document.getElementById(id).hidden = !active;
      if (state.view === "rooms") renderRoomStudio();
      if (state.view === "history") renderActivityStudio();
    }

    function initWorkspace() {
      workspace.enabled = preferredWorkspace();
      document.getElementById("workspace-toggle").addEventListener("click", () => {
        workspace.enabled = !workspace.enabled;
        try { localStorage.setItem(workspacePreference, workspace.enabled ? "guided" : "classic"); } catch {}
        if (!workspace.enabled) resetWorkspaceFilters();
        openWorkspaceView("home");
      });
      for (const btn of document.querySelectorAll("button[data-space], button[data-jump]")) {
        btn.addEventListener("click", () => openWorkspaceView(btn.dataset.space || btn.dataset.jump));
      }
      for (const btn of document.querySelectorAll("button[data-lookup]")) {
        btn.addEventListener("click", () => openWorkspaceTool(btn.dataset.lookup));
      }
      document.getElementById("tool-reset").addEventListener("click", () => {
        state.toolCategory = state.toolRisk = "all";
        const search = document.getElementById("tool-search");
        search.value = state.toolSearch = "";
        renderToolControls();
        renderToolCards();
        search.focus();
      });
      document.getElementById("workspace-light").addEventListener("click", () => openLightPlan());
      for (const key of ["type","source","duplicates"]) {
        document.getElementById("workspace-" + key).addEventListener("change", event => {
          workspace[key] = key === "duplicates" ? event.target.checked : event.target.value;
          state.deviceSearchOffset = 0;
          renderGuidedWorklist();
        });
      }
    }

    function resetWorkspaceFilters() {
      workspace.type = workspace.source = "";
      workspace.duplicates = false;
    }

    // The server classifies each endpoint with the same rules as the voice report.
    const studioCommands = [
      ["lights_power", "Alexa, spegni le luci", "Luce con comando di accensione e spegnimento"],
      ["room_power", "Alexa, spegni la stanza", "Luce, presa, ventilatore o dispositivo esterno con comando di accensione e spegnimento"],
      ["covers", "Alexa, alza le tapparelle", "Tapparella con regolazione della posizione o della modalità"],
      ["color", "Alexa, metti le luci sul rosso", "Luce con regolazione del colore"],
      ["color_temperature", "Alexa, metti le luci sul bianco caldo", "Luce con regolazione del bianco"]
    ];
    const studioSelection = {room:"", command:"lights_power", preview:false, revision:""};

    function studioScope(inventory, members, root) {
      const groups = new Map(inventory.rooms.map(g => [g.group_id_masked, g]));
      const devices = new Map(inventory.devices.map(d => [d.endpoint_id_masked, d]));
      const byRoom = new Map(), rows = new Map(), speakers = new Map(), issues = new Set();
      for (const m of members) {
        if (!byRoom.has(m.group_id_masked)) byRoom.set(m.group_id_masked, []);
        byRoom.get(m.group_id_masked).push(m);
      }
      const queue = [{group:root, path:[root]}], seen = new Set([root.group_id_masked]);
      for (const {group, path} of queue) {
        const key = group.group_id_masked, list = byRoom.get(key) || [];
        const children = group.child_group_ids_masked || [];
        if (group.children_incomplete || children.length !== (group.child_group_count ?? children.length)
            || group.member_count !== list.length || new Set(list.map(m => m.member_id_masked)).size !== list.length) {
          issues.add("Composizione incompleta per " + group.name + ".");
        }
        for (const id of children) {
          const child = groups.get(id);
          if (!child) issues.add("Manca un gruppo collegato a " + group.name + ".");
          else if (seen.has(id)) issues.add("Più collegamenti a " + child.name + ". Ogni stanza è mostrata una sola volta.");
          else {
            seen.add(id);
            queue.push({group:child, path:[...path, child]});
          }
        }
        for (const m of list) {
          const id = m.member_id_masked, device = devices.get(id);
          const route = path.length === 1 ? "Diretto" : path.slice(1).map(g => g.name).join(" → ");
          const speaker = speakerName(m, device);
          if (speaker) {
            if (!speakers.has(id)) speakers.set(id, {name:speaker, routes:[]});
            speakers.get(id).routes.push(route);
          }
          if (!device && speakers.has(id)) continue;
          if (!rows.has(id)) rows.set(id, {id, device, name:device?.name || m.member_name || "Membro senza nome", routes:[]});
          rows.get(id).routes.push(route);
          if (device?.ha_children_incomplete) issues.add("Home Assistant mostra solo parte dei dispositivi del gruppo «" + device.name + "».");
        }
      }
      const expected = new Set(queue.map(item => groupNameKey(item.group.name)));
      const desired = device => device?.ha?.desired_room || device?.ha?.area || "";
      const extra = [];
      for (const device of inventory.devices) {
        if (!rows.has(device.endpoint_id_masked) && expected.has(groupNameKey(desired(device)))) extra.push(device);
      }
      for (const row of rows.values()) {
        const d = row.device;
        const direct = [...(inventory.assignments.get(row.id) || [])];
        row.rooms = direct.map(g => g.name);
        row.expected = desired(d);
        row.mismatch = !!row.expected && !direct.some(g => groupNameKey(g.name) === groupNameKey(row.expected));
      }
      return {rows:[...rows.values()], speakers:[...speakers.values()], issues:[...issues],
        groups:queue.slice(1).map(item => item.group), extra};
    }

    function studioPredict(scope, command) {
      const possible = [], excluded = [], unknown = [], through = new Map();
      for (const row of scope.rows) {
        const rules = row.device?.voice_commands;
        if (!Array.isArray(rules)) unknown.push(row);
        else if (!rules.includes(command)) excluded.push(row);
        else {
          possible.push(row);
          for (const id of row.device.ha_children_masked || []) {
            if (!through.has(id)) through.set(id, []);
            through.get(id).push(row.name);
          }
        }
      }
      return {possible, excluded, unknown, through};
    }

    function studioExclusion(device, command) {
      const domain = device.entity_id?.split(".")[0];
      const categories = Array.isArray(device.display_categories) ? device.display_categories : [];
      const light = domain === "light" || categories.includes("LIGHT");
      if (command === "covers") {
        return domain === "cover" || categories.some(c => ["INTERIOR_BLIND","EXTERIOR_BLIND"].includes(c))
          ? "Alexa non indica come regolare questa apertura." : "Questo dispositivo non risulta una tapparella.";
      }
      if (command !== "room_power" && !light) return "Questo dispositivo non risulta una luce.";
      if (command === "color") return "Alexa non indica il cambio di colore per questa luce.";
      if (command === "color_temperature") return "Alexa non indica la regolazione del bianco per questa luce.";
      if (command === "room_power" && domain && !["light","switch","fan"].includes(domain))
        return "Il comando di stanza non include questo tipo di dispositivo nella simulazione.";
      return "Il catalogo non indica un comando di spegnimento adatto.";
    }

    function renderRoomStudio() {
      const host = document.getElementById("room-studio");
      if (!host) return;
      const inventory = deviceInventory();
      host.replaceChildren(guidedText("h2", "Stanze e gruppi"));
      if (!inventory || homeConnection().historical) {
        studioSelection.preview = false;
        host.append(guidedText("p", inventoryMessage() || "Per simulare i comandi serve il catalogo completo e aggiornato dell’account selezionato. Aggiorna l’elenco dalla pagina iniziale."));
        host.append(homeButton("studio-home", "Vai alla lettura del catalogo", () => openWorkspaceView("home")));
        return;
      }
      if (!inventory.rooms.length) {
        host.append(guidedText("p", "Il catalogo Alexa non contiene stanze o gruppi. Crea un gruppo nell’app Alexa e aggiungi i dispositivi, poi aggiorna l’elenco."));
        host.append(homeButton("studio-home", "Vai alla lettura del catalogo", () => openWorkspaceView("home")));
        return;
      }
      const controls = guidedText("div", "", "studio-controls");
      function select(id, label, options, value) {
        const wrapper = guidedText("label", label), input = guidedText("select", "");
        input.id = id;
        for (const [key, name] of options) {
          const option = guidedText("option", name);
          option.value = key;
          input.append(option);
        }
        input.value = options.some(([key]) => key === value) ? value : options[0][0];
        wrapper.append(input);
        controls.append(wrapper);
        return input;
      }
      const rooms = select("studio-room", "Stanza o gruppo Alexa", inventory.rooms.map(g => [
        g.group_id_masked, g.name + (inventory.roomCounts.get(groupNameKey(g.name)) > 1 ? " · " + g.group_id_masked.slice(-6) : "")
      ]), studioSelection.room);
      const commands = select("studio-command", "Comando da simulare", studioCommands, studioSelection.command);
      const results = guidedText("div", "");
      results.id = "studio-results";
      results.setAttribute("aria-live", "polite");
      function update(preview) {
        if (deviceInventory() !== inventory || homeConnection().historical) return renderRoomStudio();
        const root = inventory.rooms.find(g => g.group_id_masked === rooms.value);
        if (!root) return;
        const command = studioCommands.find(c => c[0] === commands.value);
        Object.assign(studioSelection, {room:rooms.value, command:command[0], preview, revision:inventory.revision});
        const scope = studioScope(inventory, editorInventoryReport().data.members, root);
        const prediction = studioPredict(scope, command[0]);
        const warn = text => guidedText("p", text, "studio-warning");
        const small = text => guidedText("div", text, "studio-note");
        results.replaceChildren();
        const names = groups => groups.map(g => g.name).join(", ");
        const parents = inventory.rooms.filter(g => g.child_group_ids_masked?.includes(rooms.value));
        if (parents.length) results.append(small("Fa parte di " + names(parents)));
        if (scope.groups.length) results.append(small("Stanze e gruppi inclusi · " + names(scope.groups)));
        results.append(guidedText("p", "Echo e assistenti vocali · " + (scope.speakers.map(s =>
          s.name + " (" + s.routes.join(", ") + ")").join(" · ") || "Nessuno identificato nel catalogo")));
        if (!scope.speakers.length) results.append(small("Se usi un Echo in questa stanza, controlla il suo gruppo nell’app Alexa."));
        if (inventory.roomCounts.get(groupNameKey(root.name)) > 1) results.append(warn("Più gruppi hanno questo nome. Controlla i dispositivi del gruppo che hai scelto."));
        for (const issue of scope.issues) results.append(warn(issue));
        if (preview) {
          results.append(guidedText("h3", command[1]), small("Cosa cerca ASM · " + command[2]));
          if (scope.issues.length || prediction.unknown.length) results.append(warn("Stima parziale. Mancano dati su alcuni dispositivi o gruppi. Aggiorna l’elenco per riprovare."));
          if (!prediction.possible.length) results.append(small("Nessun dispositivo risulta adatto al comando. Controlla il gruppo scelto e le funzioni indicate nella scheda."));
        }
        let buttonIndex = 0;
        function section(title, rows) {
          results.append(guidedText("h3", title + " · " + rows.length));
          for (const row of rows) {
            const d = row.device, ha = d?.ha || {}, line = guidedText("div", "", "studio-line");
            const detail = guidedText("div", "");
            detail.append(guidedText("strong", row.name), small(d ? homeTypes(d) : "Fuori dall’elenco dei dispositivi"));
            if (row.routes.length) detail.append(small("Percorso · " + row.routes.join(" / ")));
            if (row.rooms.length > 1 || !row.routes.length) detail.append(small("Stanze Alexa · " + (row.rooms.join(", ") || "Nessuna")));
            if (ha.domain) detail.append(small(["Home Assistant", ha.name || d.entity_id || row.name, ha.area || "Senza area", d.ha_floor, homeAssistantType(ha)].filter(Boolean).join(" · ")));
            if (row.mismatch) detail.append(warn("In base all’area di Home Assistant la stanza prevista è «" + row.expected + "»."));
            if (ha.status === "missing") detail.append(warn("Entità non trovata in Home Assistant."));
            if (ha.status === "unavailable") detail.append(warn("Dispositivo non disponibile in Home Assistant. Verifica che risponda da lì."));
            if (ha.status === "unknown") detail.append(warn("Non sappiamo se il dispositivo è disponibile in Home Assistant."));
            if (d?.duplicate) detail.append(warn("Un altro dispositivo usa lo stesso nome. Controlla la scheda."));
            if (preview && rows === prediction.excluded) detail.append(small(studioExclusion(d, command[0])));
            const via = preview && prediction.through.get(d?.ha_id_masked);
            if (via) detail.append(warn("Potrebbe rispondere tramite il gruppo HA " + via.join(", ") + "."));
            if (row.routes.length > 1 || (via && rows === prediction.possible)) detail.append(warn("Il dispositivo compare più volte. Questo non significa che riceverà due comandi."));
            if (d?.capabilities?.length) {
              const info = guidedText("details", "");
              info.append(guidedText("summary", "Dettagli tecnici Alexa"), small(d.capabilities.join(", ")));
              detail.append(info);
            }
            line.append(detail);
            if (d) {
              const open = homeButton("studio-device-" + buttonIndex++, "Scheda", () => openWorkspaceDevice(d.endpoint_id_masked, open));
              open.setAttribute("aria-label", "Apri scheda di " + d.name);
              line.append(open);
            }
            results.append(line);
          }
        }
        if (preview) {
          section("Possibili destinatari", prediction.possible);
          section("Esclusi dal comando diretto", prediction.excluded);
          if (prediction.unknown.length) section("Dati insufficienti", prediction.unknown);
        } else section("Dispositivi nella stanza e nei gruppi inclusi", scope.rows);
        if (scope.extra.length) section("Previsti dall’area di Home Assistant ma assenti dal gruppo Alexa", scope.extra.map(d => ({
          device:d, name:d.name, routes:[], rooms:[...inventory.assignments.get(d.endpoint_id_masked)].map(g => g.name)
        })));
      }
      rooms.addEventListener("change", () => update(false));
      commands.addEventListener("change", () => update(false));
      controls.append(homeButton("studio-simulate", "Simula", () => update(true), true));
      host.append(controls, guidedText("p", "Scegli una stanza e una frase, poi premi «Simula». ASM usa l’elenco salvato e non invia comandi. Solo una prova con l’Echo può confermare quali dispositivi rispondono.", "studio-note"), results);
      update(studioSelection.preview && studioSelection.room === rooms.value && studioSelection.revision === inventory.revision);
    }

    function activityCounts(key, counts = {}, outcome = "") {
      // Skipped comparisons also contain a full set of zero counters.
      if (key === "diff_inventory" && outcome !== "complete") return "";
      if (key === "run_voice_ready_check") return workflowSummary({counts});
      const diff = {
        endpoints_added:"Dispositivi aggiunti", endpoints_removed:"Dispositivi rimossi",
        endpoints_renamed:"Dispositivi rinominati", endpoints_changed:"Dispositivi modificati",
        groups_added:"Gruppi aggiunti", groups_removed:"Gruppi rimossi", groups_renamed:"Gruppi rinominati",
        groups_changed:"Gruppi modificati", memberships_added:"Assegnazioni aggiunte",
        memberships_removed:"Assegnazioni rimosse", endpoint_room_changes:"Cambi di stanza"
      };
      const labels = key === "diff_inventory" ? diff : {
        endpoints:"Dispositivi", groups:"Gruppi", safe_actions:"Proposte sicure", manual_review_actions:"Da rivedere",
        blocked_actions:"Proposte bloccate", applied:"Applicate", skipped:"Saltate", failed:"Fallite", errors:"Errori"
      };
      if (key === "diff_inventory" && Object.keys(diff).every(name => counts[name] === 0)) return "Nessuna differenza rilevata.";
      return Object.entries(labels).filter(([name]) => Number.isInteger(counts[name])
          && (counts[name] > 0 || (key === "inventory" && counts[name] === 0 && ["endpoints","groups"].includes(name))))
        .map(([name,label]) => label + " " + counts[name]).join(" · ");
    }

    // Only the latest payload of each type carries full evidence. Older history
    // rows contain counters, never enough to infer a successful write.
    function activityEvents() {
      const events = [];
      const queue = state.lastQueueResult;
      if (queue) {
        const moves = queue.moves || [];
        const linked = new Set(moves.flatMap(move => [move.addId, move.removeId]));
        const rows = (queue.results || []).filter(row => !linked.has(row.action?.id));
        // A later observation confirms the location, never the original request.
        const observed = moves.filter(move => queue.execute && !move.ok && move.membership === "destination");
        const checked = rows.find(row => queue.execute && row.readback && !row.ok);
        const items = [...rows, ...moves];
        const unresolved = items.filter(item => item !== checked && !observed.includes(item) &&
          (!item.ok || item.skipped || item.outcome === "unknown")).length;
        const needsReview = !items.length || unresolved > 0;
        const summary = checked ? deviceReadbackMessage(checked.action.deviceChange)
          : observed.length
          ? (observed.length === 1 ? "Una destinazione verificata alla rilettura." : observed.length + " destinazioni verificate alla rilettura.")
            + " Mantieni questi spostamenti senza ripeterli."
          : (items.length - unresolved) + " su " + items.length + " con riscontro.";
        const detail = [
          ...moves.map(describeQueueMove),
          ...rows.map(row => {
            const action = row.action || {};
            const name = readableActionName(action.service) || "Operazione";
            const result = row === checked ? "risposta iniziale incerta" : row.skipped ? "saltata" : row.ok && row.outcome !== "unknown"
              ? (queue.execute ? "con riscontro" : "anteprima verificata")
              : outcomeNotice(null, row.outcome)?.label || "da verificare";
            return [name, action.target, result].filter(Boolean).join(" · ");
          })
        ];
        events.push({
          title: queue.execute ? "Ultima esecuzione della coda" : "Ultima anteprima della coda",
          when: queue.generated_at, category: needsReview ? "review" : queue.execute ? "changes" : "preview",
          label: needsReview ? "Da verificare" : checked ? "Stato ricontrollato" : observed.length ? "Stanze ricontrollate" : queue.execute ? "Con riscontro" : "Simulazione",
          detail: summary
            + (!queue.execute ? " Nessuna modifica applicata." : "")
            + (needsReview ? " Controlla gli esiti incerti prima di intervenire." : ""),
          lines: detail
        });
      }
      const sources = rollbackCandidates();
      for (const [key, report] of Object.entries(state.data?.reports || {})) {
        const row = state.historyRows.find(entry => entry.reportKey === key);
        const title = (row && row.reportName !== key && row.reportName)
          || readableActionName(key) || toolCatalog.find(entry => entry.service === key)?.task
          || (key === "inventory" ? "Elenco dispositivi" : "Report");
        const when = reportTimestamp(report);
        if (!report.available && !["ERROR", "FAILED", "BLOCKED", "SKIPPED", "OPTIONAL_UNAVAILABLE"].includes(report.reason)) continue;
        const outcome = reportOutcome(report, key);
        const evidence = functionalEvidence(state.data, key);
        const event = {key, title, when, label: evidence.label, detail: evidence.detail, category: "reports",
          summary: report.available ? activityCounts(key, report.counts || {}, outcome) : ""};
        if (key === "diff_inventory" && outcome === "complete" && evidence.kind === "fresh") {
          event.label = "Inventari confrontati";
          event.detail = "Il confronto riguarda due letture salvate del catalogo Alexa.";
        }
        if (!report.available || outcomeNotice(report, outcome) || evidence.kind !== "fresh") {
          event.category = "review";
        } else if (outcome === "preview" || key.startsWith("build_native_")) {
          event.category = "preview";
        } else if (outcome === "executed" && key !== "start_discovery") {
          event.category = "changes";
        }
        const source = sources.find(item => item.reportKey === key && item.path === report.path && item.file === report.file);
        if (source && report.available) event.source = source;
        events.push(event);
      }
      const time = entry => Number.isFinite(Date.parse(entry.when)) ? Date.parse(entry.when) : -Infinity;
      return events.sort((a, b) => time(b) - time(a));
    }

    function activityFocus(id) {
      const el = document.getElementById(id);
      if (!el) return;
      for (let parent = el.closest?.("details"); parent; parent = parent.parentElement?.closest("details")) parent.open = true;
      el.scrollIntoView({block:"center"});
      if (el.tabIndex < 0) el.tabIndex = -1;
      el.focus?.({preventScroll:true});
    }

    function renderActivityStudio() {
      const host = document.getElementById("activity-studio");
      if (!host) return;
      const button = (label, onClick) => {
        const btn = guidedText("button", label);
        btn.type = "button";
        btn.addEventListener("click", onClick);
        return btn;
      };
      const recover = source => {
        if (source) {
          const select = document.getElementById("rollback-report");
          rollbackRequest++;
          select.value = rollbackCandidates().includes(source) ? source.path : "";
          document.getElementById("rollback-status").textContent = select.value ? ""
            : "Il report è cambiato o non è più disponibile. Scegli di nuovo il report di origine.";
          document.getElementById("rollback-preview").disabled = !select.value;
        }
        activityFocus("rollback-report");
      };
      const events = activityEvents();
      const home = workspace.enabled ? "Casa" : "Panoramica";
      const pane = document.createElement("div");
      const heading = guidedText("div", "", "activity-actions");
      const filter = document.createElement("select");
      filter.setAttribute("aria-label", "Filtra le attività");
      for (const [value, label] of [["all","Tutte"], ["review","Da verificare"], ["changes","Modifiche"], ["preview","Simulazioni"], ["reports","Report"]]) {
        const option = guidedText("option", label + " (" + (value === "all" ? events.length : events.filter(event => event.category === value).length) + ")");
        option.value = value;
        filter.appendChild(option);
      }
      filter.value = state.activityFilter || "all";
      heading.append(guidedText("h2", "Ultime attività"), filter);
      pane.append(heading, guidedText("p", "Qui trovi l’ultimo risultato di ogni controllo e l’ultima operazione di questa sessione. Apri lo storico per vedere i report precedenti.", "muted"));
      const draft = state.selectedActions.size, held = state.heldSelections.length;
      const actions = guidedText("div", "", "activity-actions");
      if (draft || held) {
        const amounts = [draft && "In bozza · " + draft, held && "In sospeso " + held].filter(Boolean);
        actions.append(button("Rivedi la coda", openQueueReview), guidedText("span", amounts.join(" · ")));
      } else if (state.lastQueueResult?.execute && state.lastQueueResult.results?.length) {
        actions.append(button("Vedi ultimo esito", openQueueReview));
      }
      actions.append(button("Vai allo storico", () => activityFocus("history-summary")));
      const feed = document.createElement("ol");
      const count = guidedText("p", "", "muted");
      count.setAttribute("role", "status");
      const more = button("Mostra tutte", () => {
        expanded = !expanded;
        draw();
      });
      let expanded = false;
      function draw() {
        feed.replaceChildren();
        const matches = events.filter(event => filter.value === "all" || event.category === filter.value);
        const visible = expanded ? matches : matches.slice(0, 5);
        more.hidden = matches.length <= 5;
        more.textContent = expanded ? "Mostra meno" : "Mostra tutte";
        count.textContent = !events.length ? "Ancora nessuna attività. Apri " + home + " per leggere dispositivi e stanze."
          : !matches.length ? "Nessuna attività con questo filtro." : visible.length + " di " + matches.length + " attività";
        for (const event of visible) {
          const li = document.createElement("li");
          li.dataset.category = event.category;
          const time = Number.isFinite(Date.parse(event.when)) ? formatShortDate(event.when) : "Data non disponibile";
          li.append(guidedText("small", time + " · " + event.label), guidedText("strong", event.title));
          if (event.summary) li.appendChild(guidedText("div", event.summary));
          li.appendChild(guidedText("div", event.detail, "muted"));
          if (event.lines?.length) {
            const details = document.createElement("details");
            details.appendChild(guidedText("summary", "Risultati della coda"));
            for (const line of event.lines) details.appendChild(guidedText("p", line));
            li.appendChild(details);
          }
          if (event.source) li.appendChild(button("Prepara il ripristino · " + event.source.recoverable, () => recover(event.source)));
          feed.appendChild(li);
        }
      }
      filter.addEventListener("change", () => {
        state.activityFilter = filter.value;
        expanded = false;
        draw();
      });
      draw();
      pane.append(actions, count, feed, more);

      const aside = document.createElement("aside");
      const group = (title, hint, ...controls) => {
        const row = guidedText("div", "", "activity-actions");
        row.append(...controls);
        aside.append(guidedText("h3", title), guidedText("p", hint, "muted"), row);
      };
      const tool = (label, service, variant = "") => button(label, () => openWorkspaceTool(service, variant));
      const compare = button("Scegli le versioni", () => activityFocus("history-diff-before"));
      compare.disabled = new Set(state.inventoryHistory.map(item => item.path)).size < 2;
      const restore = button("Scegli il report", () => recover());
      restore.disabled = !rollbackCandidates().length;
      const diff = events.find(event => event.key === "diff_inventory");
      const comparisons = [compare];
      if (diff?.summary && state.insightRows.some(row => row.category === "diff")) {
        comparisons.push(button("Vedi le differenze", () => openResolveItem({
          view:"inventory", reportId:"detail-insights", scope:"insight", insightFilter:"diff"
        })));
      }
      group("Cosa è cambiato su Alexa?", compare.disabled
        ? "Servono due letture diverse. Apri " + home + " per aggiornare l’elenco."
        : "Scegli due letture salvate per verificare cosa è cambiato.", ...comparisons);
      group("Esporta il confronto con Home Assistant", "Scegli CSV per un foglio di calcolo o Markdown per un testo leggibile. Il pulsante apre la scheda per creare il file.",
        tool("Esporta CSV", "export_report", "csv"), tool("Esporta Markdown", "export_report", "markdown"));
      group("Piani di correzione", "Apri lo strumento per vedere quali modifiche propone. Una simulazione lascia tutto invariato.",
        tool("Prepara le correzioni", "build_repair_plan"), tool("Simula il piano", "apply_repair_plan"),
        tool("Raggruppa le correzioni", "build_autofix_plan"), tool("Simula la selezione", "apply_autofix_plan"));
      group("Recupero e pulizia", (restore.disabled ? "Nessun report recuperabile. " : "Puoi simulare il ripristino di correzioni o aree. ")
        + "Per tornare indietro dopo una modifica su Alexa, prepara e conferma la modifica inversa. L’anteprima di pulizia elenca i report senza eliminarli.",
        restore, tool("Anteprima pulizia", "prune_reports"));
      host.replaceChildren(pane, aside);
    }

    function renderRoomRead() {
      const box = document.getElementById("room-read-list");
      if (!box) return;
      box.replaceChildren();
      const report = overviewReport(state.data, "list_rooms");
      const groups = report.data?.groups;
      if (report.available && !reportHasFailure(report) && Array.isArray(groups)) {
        const total = report.counts?.groups;
        box.appendChild(guidedText("p", "Stanze e gruppi mostrati · " + groups.length
          + (Number.isInteger(total) ? " di " + total : "") + " · " + reportFreshness(report).label));
        const list = document.createElement("ul");
        for (const group of groups) {
          const counts = [Number.isInteger(group.member_count) ? "membri " + group.member_count : "",
            Number.isInteger(group.child_group_count) ? "sottogruppi " + group.child_group_count : ""];
          list.appendChild(guidedText("li", [group.name || "Senza nome", ...counts].filter(Boolean).join(" · ")));
        }
        box.appendChild(list);
        if (report.truncated_sections?.includes("groups")) box.appendChild(guidedText("p", "Elenco parziale. Consulta il report completo per le altre stanze."));
      } else {
        box.appendChild(guidedText("p", "Elenco stanze non letto. Il controllo salva un report senza modificare i gruppi."));
      }
      const button = guidedText("button", "Aggiorna stanze e gruppi");
      button.addEventListener("click", async () => {
        button.disabled = true;
        try { await runAction("list_rooms"); }
        catch (err) { setStatus(String(err), "bad"); }
        finally { button.disabled = false; }
      });
      box.appendChild(button);
    }

    function renderGuidedWorklist() {
      const allItems = buildGuidedItems(state, state.data);
      renderGuidedDevices(allItems);
      const wrap = document.getElementById("overview-recs");
      if (!wrap) return;
      wrap.replaceChildren();
      const search = document.getElementById("device-browser")?.hidden ? ""
        : String(state.guidedSearch || "").trim().toLocaleLowerCase("it");
      const items = allItems.filter(item => item.id === state.guidedSelection || !search || [item.object, item.entity, ...item.causes].join(" ").toLocaleLowerCase("it").includes(search));
      wrap.hidden = !items.length && !search;
      wrap.appendChild(guidedText("h2", "Cosa controllare"));
      if (items.length) wrap.appendChild(guidedText("p", items.length === 1
        ? "Un risultato. Selezionalo per leggere cause e proposte."
        : items.length + " risultati. Seleziona un oggetto per leggere cause e proposte.", "muted"));
      if (!items.length) {
        wrap.appendChild(guidedText("p", search ? "Nessun rilievo corrisponde alla ricerca." : overviewHasData(state.data)
          ? "Nessun rilievo per singolo oggetto disponibile. I report generali e le funzioni non verificate sono indicati sotto; questo non prova che tutti i comandi funzionino."
          : "Aggiorna l'analisi per ottenere i primi rilievi."));
        return;
      }
      const layout = document.createElement("div"); layout.className = "guided-worklist";
      const list = document.createElement("div"); list.className = "guided-object-list";
      const visible = state.guidedShowAll ? items : items.slice(0, 8);
      for (const item of visible) {
        const b = document.createElement("button"); b.className = "guided-object";
        b.setAttribute("aria-pressed", String(item.id === state.guidedSelection));
        b.append(guidedText("strong", item.object), guidedText("span", item.primaryCause || "Proposta da rivedere"));
        b.addEventListener("click", () => {
          state.guidedSelection = item.id; state.guidedPreview = null; renderGuidedWorklist();
          if (typeof window !== "undefined" && window.innerWidth <= 760) {
            wrap.querySelector(".guided-object-detail")?.scrollIntoView({block: "start"});
          }
        });
        list.appendChild(b);
      }
      if (items.length > 8) {
        const more = guidedText("button", state.guidedShowAll ? "Mostra i primi 8 oggetti" : "Mostra altri oggetti");
        more.addEventListener("click", () => {state.guidedShowAll = !state.guidedShowAll; renderGuidedWorklist();}); list.appendChild(more);
      }
      const detail = document.createElement("article"); detail.className = "guided-object-detail";
      const selected = items.find(item => item.id === state.guidedSelection);
      if (!selected) detail.append(guidedText("h3", "Cosa posso fare?"), guidedText("p", "Scegli una segnalazione per leggere il motivo e vedere se puoi correggerla."));
      else {
        detail.append(guidedText("h3", selected.object), guidedText("p", selected.causes.join(" · ")));
        if (selected.compatibility) detail.appendChild(guidedText("p", selected.compatibility, "muted"));
        const sourceNames = {audit_alexa_to_ha: "Controllo di dispositivi e stanze", audit_alexa_yaml: "Controllo dei dispositivi esposti ad Alexa"};
        const stamps = selected.diagnosticSources.map(key => {
          const report = overviewReport(state.data, key);
          const timestamp = reportTimestamp(report);
          return (sourceNames[key] || "Ultimo controllo") + " · " + (timestamp ? formatShortDate(timestamp) : "data non disponibile") + " · " + reportFreshness(report).label;
        });
        detail.appendChild(guidedText("p", stamps.length ? stamps.join(" • ") : "Manca un controllo recente. Aggiorna i dati prima di decidere.", "muted"));
        if (!selected.plans.length) detail.appendChild(guidedText("p", "Nessuna modifica disponibile per questo rilievo. Apri i dettagli per controllare la causa."));
        for (const row of selected.plans) {
          const action = document.createElement("div"); action.className = "guided-proposal";
          const availability = selected.primaryRank === 0 && guidedActionRequiresHa(row)
            ? {available: false, reason: "Prima risolvi l'entità mancante in Home Assistant e rigenera l'analisi."}
            : guidedActionAvailability(row, state.data);
          action.append(guidedText("h4", readableActionName(row.service) || "Proposta da esaminare"), guidedText("p", guidedActionEffect(row)), guidedText("p", availability.reason, "muted"));
          const proposalReport = overviewReport(state.data, row.reportKey);
          const proposalDate = reportTimestamp(proposalReport);
          action.appendChild(guidedText("p", "Fonte della proposta: " + (row.planName || "piano") + " · " + (proposalDate ? formatShortDate(proposalDate) : "data non disponibile"), "muted"));
          const preview = guidedText("button", "Vedi anteprima per «" + selected.object + "»");
          preview.disabled = !availability.available;
          preview.addEventListener("click", async () => {
            if (queueBusy) return;
            preview.disabled = true;
            try {
              const entry = queuePayload(row);
              if (JSON.stringify(currentQueueRows().get(entry.selection)) !== JSON.stringify(entry)) throw new Error("Proposta assente o ambigua. Rigenera il piano.");
              queuePreviews.delete(entry.selection);
              const result = await runAction(entry.service, entry.data, {planKey: entry.executeAllowed ? entry.planKey : null});
              const verified = row.executeAllowed ? rememberPreview(entry, result) : result.operation_ok === true;
              state.guidedPreview = {id: row.id, verified, at: Date.now()};
              if (typeof scheduleQueueExpiry === "function") scheduleQueueExpiry();
              renderGuidedWorklist();
            } catch (err) {setStatus(String(err), "bad"); preview.disabled = false;}
          });
          action.appendChild(preview);
          const verified = state.guidedPreview?.id === row.id && state.guidedPreview.verified && (!row.executeAllowed || validQueuePreview(queuePayload(row))) && Date.now() - state.guidedPreview.at < 300000;
          if (state.guidedPreview?.id === row.id) action.appendChild(guidedText("p", verified
            ? "Anteprima verificata. Nessuna modifica applicata."
            : "Non ho potuto verificare l’anteprima. Controlla l’ultimo risultato prima di procedere."));
          const entry = queuePayload(row);
          const draft = Array.from(state.selectedActions.values());
          const other = draft.filter(a => a.id !== entry.id);
          const ready = availability.available && verified && row.executeAllowed;
          if (ready && other.length) {
            action.appendChild(guidedText("p", "Hai già in coda altre proposte."));
            const list = document.createElement("ul");
            for (const a of other) list.appendChild(guidedText("li", queueReviewLabel(a)));
            action.appendChild(list);
            const review = guidedText("button", "Rivedi la coda esistente");
            review.addEventListener("click", () => openQueueReview());
            action.appendChild(review);
          }
          const separate = other.length && !state.selectedActions.has(entry.id);
          const linked = ready && separate && guidedQueueLinked(entry, other);
          const scope = (label, alone) => {
            const button = guidedText("button", label);
            button.disabled = !ready;
            button.addEventListener("click", () => {
              if (ready && prepareGuidedQueue(entry, draft, alone)) openQueueReview();
            });
            action.appendChild(button);
          };
          if (ready && !other.length) scope("Rivedi la modifica per «" + selected.object + "»", false);
          else if (ready && !state.heldSelections.length) {
            if (separate && !linked && !entry.deviceChange)
              scope("Rivedi solo «" + selected.object + "» e conserva la bozza", true);
            if (separate && !entry.deviceChange && other.every(a => a.executeAllowed && !a.deviceChange))
              scope("Rivedi insieme tutte le " + (other.length + 1) + " proposte", false);
          }
          if (availability.available) action.appendChild(guidedText("p", row.executeAllowed
            ? ready ? "Aprire il riepilogo non invia modifiche. Puoi ancora annullare."
              : "Verifica l’anteprima per poter rivedere la modifica prima dell’invio."
            : "Qui puoi solo simulare la modifica. Apri i dettagli per controllare il piano e il servizio richiesto in Home Assistant.", "muted"));
          detail.appendChild(action);
        }
        const open = guidedText("button", "Apri i dettagli di " + selected.object, "link-button");
        open.addEventListener("click", () => {
          if (selected.plans.length) openResolveItem(proposalTarget(selected.plans, selected.findingIds, selected.sourceLinks));
          else if (selected.sourceLinks?.length) openResolveItem({...canonicalSourceTarget(selected.sourceLinks[0]),
            findingIds: selected.findingIds, sourceObject: selected.sourceObject || {entity_id: selected.entity}});
          else setView(selected.view);
        });
        detail.appendChild(open);
      }
      layout.append(list, detail); wrap.appendChild(layout);
    }

    function latestEvidenceKey(data, keys) {
      return keys.filter(key => overviewReport(data, key).available).sort((a, b) =>
        (Date.parse(reportTimestamp(overviewReport(data, b))) || 0) - (Date.parse(reportTimestamp(overviewReport(data, a))) || 0)
      )[0] || keys[0];
    }

    function renderFunctionalEvidence() {
      const wrap = document.getElementById("functional-evidence");
      if (!wrap) return;
      wrap.replaceChildren();
      wrap.append(guidedText("h2", "Cosa è stato osservato"), guidedText("p", "Gli esiti provengono dagli ultimi report disponibili. Un'analisi completata o un test locale passato non dimostrano che un comando Alexa funzioni dal vivo.", "muted"));
      const list = document.createElement("div"); list.className = "functional-evidence-list";
      for (const [key, title] of [["check_alexa_session", "Accesso alla sessione Alexa"], ["inventory", "Lettura dei dispositivi Alexa"], ["audit_alexa_to_ha", "Confronto stanze Alexa / Home Assistant"], ["sync_rooms_from_ha_areas", "Modifica appartenenza alle stanze"], ["apply_alexa_yaml_plan", "Anteprima delle modifiche al file Alexa"], ["start_discovery", "Discovery privata Amazon"], ["build_native_dispatch_dry_run", "Compatibilità dei comandi (simulazione)"]]) {
        const observedKey = key === "sync_rooms_from_ha_areas"
          ? latestEvidenceKey(state.data, [key, "add_endpoint_to_group", "remove_endpoint_from_group"])
          : key;
        const evidence = functionalEvidence(state.data, observedKey);
        const row = document.createElement("article"); row.className = "functional-evidence-row " + evidence.kind;
        const name = document.createElement("div"); name.append(guidedText("strong", title), guidedText("small", evidence.timestamp ? formatShortDate(evidence.timestamp) + " · " + evidence.timestampSource + " · " + evidence.freshness : "Nessuna data disponibile"));
        const result = document.createElement("div"); result.append(guidedText("strong", evidence.label), guidedText("p", evidence.detail));
        row.append(name, result); list.appendChild(row);
      }
      wrap.appendChild(list);
    }

    function homeReadingStage(data, status) {
      if (!["stale", "ok", "attenzione"].includes(status.level)) return "";
      const inv = overviewReport(data, "inventory");
      if (reportFreshness(inv).kind !== "fresh" || reportHasFailure(inv)
          || !inv.endpoints_complete || !inv.groups_complete || data?.setup?.inventory_current === false) return "";
      const seen = report => report.available || report.reason || report.history?.length;
      if (["build_attention_report", "build_voice_ready_report", "run_voice_ready_check"]
          .some(key => seen(overviewReport(data, key)))) return "";
      const audit = overviewReport(data, "audit_alexa_to_ha");
      if (overviewIssueCount(data) > overviewMismatch(data) + overviewHomeless(data)) return "";
      if (homeReportCurrent(audit, inv) && status.level !== "stale") return "compared";
      return !seen(audit) && status.level === "stale" && !status.timestamp ? "read" : "";
    }

    async function runHomeAnalysis() {
      if (state.homeBusy || queueBusy || state.deviceBusy || state.renameBusy) return;
      state.homeBusy = "Analisi completa in corso…";
      state.homeNotice = state.analysisNotice = "";
      try {
        renderHomeStart();
        const result = await runAction("run_voice_ready_check");
        state.analysisNotice = result.message;
      } catch (error) {
        state.analysisNotice = error instanceof PanelReadError ? error.message
          : "Analisi interrotta. Verifica la connessione a Home Assistant e riprova.";
        setStatus(state.analysisNotice, "bad");
      } finally {
        state.homeBusy = "";
        renderHomeStart();
        renderGuidedWorklist();
      }
    }

    function renderOverviewHero(heroEl, blocked) {
      heroEl.replaceChildren();
      const st = deriveOverviewStatus(state.data);
      const hero = document.createElement("div");
      hero.className = "overview-hero " + st.level;
      const badge = document.createElement("span");
      badge.className = "overview-badge " + st.level;
      badge.textContent = "Ultimi controlli";
      const h = document.createElement("h2"); h.className = "overview-title"; h.textContent = st.title;
      const p = document.createElement("p"); p.className = "overview-sentence"; p.textContent = st.sentence;
      const meta = document.createElement("div"); meta.className = "overview-meta";
      meta.textContent = st.timestamp ? ("Ultima analisi: " + formatShortDate(st.timestamp)) : "Nessuna analisi recente";
      const actions = document.createElement("div"); actions.className = "overview-hero-actions";
      const refresh = document.createElement("button"); refresh.className = "primary"; refresh.textContent = "Aggiorna analisi · 35 passaggi";
      refresh.disabled = blocked;
      refresh.addEventListener("click", runHomeAnalysis);
      const seeAll = document.createElement("button"); seeAll.className = "link-button"; seeAll.textContent = "Apri i report e le proposte";
      seeAll.addEventListener("click", () => openWorkspaceView("actions"));
      const stage = homeReadingStage(state.data, st);
      if (stage === "read") {
        hero.className = "overview-help";
        refresh.className = "";
        refresh.textContent = "Avvia analisi completa";
        p.textContent = "Vuoi controllare anche nomi, gruppi e comandi vocali? L’analisi salva report senza azionare i dispositivi.";
        hero.append(p, refresh);
      } else {
        if (stage === "compared") {
          const count = overviewMismatch(state.data);
          const missing = overviewHomeless(state.data) || overviewCounts(state.data, "audit_alexa_to_ha").ha_area_missing;
          badge.textContent = "Confronto stanze";
          h.textContent = count ? (count === 1 ? "Una differenza tra stanza e area" : count + " differenze tra stanze e aree")
            : missing ? "Mancano alcune stanze o aree" : "Confronto terminato";
          p.textContent = count || missing
            ? "Apri un dispositivo per confrontare la stanza Alexa e l’area di Home Assistant. «Solo da esaminare» include anche altri avvisi, come i nomi duplicati."
            : "Per capire quali dispositivi potrebbero rispondere insieme, apri Stanze e simula un comando.";
          meta.textContent = "Il confronto non verifica la risposta ai comandi vocali.";
          hero.className = "overview-hero" + (count || missing ? " attenzione" : "");
          badge.className = "overview-badge" + (count || missing ? " attenzione" : "");
          refresh.textContent = "Avvia analisi completa";
          refresh.className = "";
        }
        actions.append(refresh, seeAll);
        hero.append(badge, h, p, meta, actions);
      }
      if (state.homeBusy) refresh.textContent = state.homeBusy;
      if (state.analysisNotice) hero.appendChild(guidedText("p", state.analysisNotice));
      heroEl.appendChild(hero);
    }

    function renderOverview() {
      const metEl = document.getElementById("overview-metrics");
      if (!metEl) return;
      metEl.replaceChildren();
      renderHomeStart();
      renderGuidedWorklist();
      renderFunctionalEvidence();
      for (const mt of buildOverviewMetrics(state.data)) {
        const tile = document.createElement("div"); tile.className = "overview-metric " + (mt.tone || "ok");
        const l = document.createElement("div"); l.className = "label"; l.textContent = mt.label;
        const v = document.createElement("div"); v.className = "value"; v.textContent = String(mt.value);
        tile.append(l, v); metEl.appendChild(tile);
      }
    }

    function render() {
      renderAttentionBanner();
      document.querySelector(".quick-actions").hidden = state.view !== "tools";
      renderOverview();
      renderRoomRead();
      renderLandingStatus();
      renderModeBar();
      renderViewTabs();
      renderVoiceReadyOverview();
      renderDashboardFocus();
      renderMasterDetail();
      renderResolveGroups();
      renderMetrics();
      renderToolControls();
      renderToolCards();
      renderFilters();
      renderRows();
      renderInsightSummary();
      renderInsightFilters();
      renderInsightRows();
      renderSyncSummary();
      renderSyncFilters();
      renderSyncRows();
      renderPlanSummary();
      renderPlanFilters();
      renderGroupRename();
      renderDeviceEditor();
      renderActionQueue();
      renderPlanRows();
      renderApplySummary();
      renderApplyRows();
      renderHistorySummary();
      renderHistoryActions();
      renderHistoryDiffControls();
      renderHistoryRows();
      renderDetailCounts();
      annotateTables();
      applyViewVisibility();
      renderWorkspace();
      { const _dash = state.view === "dashboard"; const _hide = ["#attention-banner", ".quick-actions", ".section-nav"]; for (const _s of _hide) { const _el = document.querySelector(_s); if (_el) _el.classList.toggle("view-hidden", _dash); } }
    }

    function renderMasterDetail() {
      const wrap = document.getElementById("workbench");
      if (!wrap) return;
      wrap.replaceChildren();
      const config = masterDetailConfig(state.view);
      if (!config) return;
      const items = masterDetailItems(state.view);
      const master = document.createElement("div");
      master.className = "workbench-master";
      const title = document.createElement("h2");
      title.className = "workbench-title";
      title.textContent = config.title;
      const copy = document.createElement("p");
      copy.className = "workbench-copy";
      copy.textContent = config.copy;
      const count = document.createElement("div");
      count.className = "workbench-count";
      const countValue = document.createElement("strong");
      countValue.textContent = String(items.length);
      const countLabel = document.createElement("span");
      countLabel.className = "muted";
      countLabel.textContent = items.length === 1 ? "problema attivo" : "problemi attivi";
      count.append(countValue, countLabel);
      const hint = document.createElement("div");
      hint.className = "muted";
      hint.textContent = items.length > MASTER_DETAIL_LIMIT
        ? "Mostro i " + MASTER_DETAIL_LIMIT + " piu urgenti. I report completi sono sotto."
        : "Apri una riga solo quando serve il dettaglio.";
      master.append(title, copy, count, hint);

      const list = document.createElement("div");
      list.className = "priority-list";
      const visibleItems = items.slice(0, MASTER_DETAIL_LIMIT);
      if (!visibleItems.length) {
        const empty = document.createElement("div");
        empty.className = "workbench-empty";
        empty.textContent = config.empty;
        list.appendChild(empty);
      }
      visibleItems.forEach((item, index) => list.appendChild(priorityItem(item, index)));
      wrap.append(master, list);
    }

    function masterDetailConfig(view) {
      const configs = {
        rooms: {
          title: "Stanze da sistemare",
          copy: "Prima mismatch e gruppi incoerenti, poi assegnazioni e sync.",
          empty: "Nessuna anomalia prioritaria nelle stanze."
        },
        yaml: {
          title: "YAML da revisionare",
          copy: "Configurazione HAASKA e azioni ordinate per rischio.",
          empty: "Nessuna anomalia YAML prioritaria."
        },
        native: {
          title: "Compatibilità Alexa",
          copy: "Errori e mapping incompleti prima delle righe diagnostiche.",
          empty: "Nessun blocco prioritario nella compatibilità Alexa."
        },
        actions: {
          title: "Coda decisionale",
          copy: "Azioni bloccate e review prima delle operazioni sicure.",
          empty: "Nessuna azione in attesa."
        }
      };
      return configs[view] || null;
    }

    function masterDetailItems(view) {
      let items = [];
      if (view === "rooms") {
        items = state.rows
          .filter(row => !["meta_groups", "ignored_homeless_endpoints", "allowed_external_endpoints_in_rooms"].includes(row.section))
          .map(row => ({
            status: row.status,
            title: row.name || row.room || sectionNames[row.section] || row.section,
            meta: [sectionNames[row.section] || row.section, row.room].filter(Boolean).join(" - "),
            detail: row.reason || "Verifica appartenenza alla stanza Alexa.",
            entity: row.entity,
            reportId: "detail-room-audit",
            scope: "audit"
          }))
          .concat(state.syncRows
            .filter(row => !["ok", "skipped"].includes(row.status) || row.hasOperation)
            .map(row => ({
              status: row.status,
              title: row.name || row.entity,
              meta: [row.direction, row.room].filter(Boolean).join(" - "),
              detail: row.detail || "Verifica sincronizzazione ambiente.",
              entity: row.entity,
              reportId: "detail-room-sync",
              scope: "sync"
            })))
          .concat(planRowsForCurrentView().map(planPriorityItem));
      } else if (view === "yaml") {
        items = state.insightRows
          .filter(row => row.category === "yaml" && !priorityStatusIsOk(row.status))
          .map(row => ({
            status: row.status,
            title: row.name || row.entity || row.area,
            meta: [row.area, row.manufacturer].filter(Boolean).join(" - "),
            detail: row.detail || "Verifica configurazione Alexa YAML.",
            entity: row.entity,
            reportId: "detail-insights",
            scope: "insight"
          }))
          .concat(planRowsForCurrentView().map(planPriorityItem));
      } else if (view === "native") {
        items = state.insightRows
          .filter(row => row.category === "native" && !priorityStatusIsOk(row.status))
          .map(row => ({
            status: row.status,
            title: row.name || row.entity || row.area,
            meta: [row.area, row.manufacturer].filter(Boolean).join(" - "),
            detail: row.detail || "Verifica mapping o handler nativo.",
            entity: row.entity,
            reportId: "detail-insights",
            scope: "insight"
          }));
      } else if (view === "actions") {
        items = state.applyRows
          .filter(row => row.status === "ERROR" || row.ok === "no")
          .map(row => ({
            status: row.status || "ERROR",
            title: row.target || row.entity || row.service,
            meta: [row.reportName, row.service].filter(Boolean).join(" - "),
            detail: row.reason || "Operazione non completata.",
            entity: row.entity,
            reportId: "detail-apply",
            scope: "apply"
          }))
          .concat(state.planRows.map(planPriorityItem));
      }
      const seen = new Set();
      return items
        .filter(item => {
          const key = [item.reportId, item.title, item.entity, item.detail].join("|");
          if (seen.has(key)) return false;
          seen.add(key);
          return true;
        })
        .sort((left, right) => priorityScore(left.status) - priorityScore(right.status));
    }

    function planPriorityItem(row) {
      return {
        status: bucketNames[row.bucket] || row.bucket,
        title: row.target || row.entity || row.service,
        meta: [row.planName, row.service].filter(Boolean).join(" - "),
        detail: row.reason || "Azione in attesa di revisione.",
        entity: row.entity,
        planIds: [row.id], reportKey: row.reportKey,
        reportId: "detail-plans",
        scope: "plan"
      };
    }

    function priorityStatusIsOk(status) {
      const normalized = String(status || "").toLowerCase();
      return ["ok", "ready", "pass", "implemented", "resolved", "supported", "not_applicable", "preferred_voice_wrapper"].includes(normalized);
    }

    function priorityScore(status) {
      const value = String(status || "").toLowerCase();
      if (/(critical|error|fail|blocked|blocc|missing|mismatch|invalid|orphan|conflict|duplicate)/.test(value)) return 0;
      if (/(warning|warn|review|homeless|unknown|todo)/.test(value)) return 1;
      if (/(manual|action|planned|safe)/.test(value)) return 2;
      return 3;
    }

    function priorityItem(item, index) {
      const detail = document.createElement("details");
      detail.className = "priority-item";
      const summary = document.createElement("summary");
      const rank = document.createElement("span");
      rank.className = "priority-rank";
      rank.textContent = String(index + 1).padStart(2, "0");
      const heading = document.createElement("span");
      heading.className = "priority-heading";
      const title = document.createElement("span");
      title.className = "priority-title";
      title.textContent = item.title || "Elemento senza nome";
      const meta = document.createElement("span");
      meta.className = "priority-meta";
      meta.textContent = item.meta || "Dettaglio diagnostico";
      heading.append(title, meta);
      const tag = document.createElement("span");
      tag.className = "tag " + tagClass(item.status);
      tag.textContent = item.status || "review";
      summary.append(rank, heading, tag);
      const body = document.createElement("div");
      body.className = "priority-body";
      const description = document.createElement("div");
      description.className = "priority-detail";
      description.textContent = item.detail || "Nessun dettaglio aggiuntivo.";
      body.appendChild(description);
      if (item.entity) {
        const entity = document.createElement("code");
        entity.className = "priority-entity";
        entity.textContent = item.entity;
        body.appendChild(entity);
      }
      const open = document.createElement("button");
      open.textContent = "Apri report completo";
      open.addEventListener("click", event => {
        event.preventDefault();
        event.stopPropagation();
        openReportDetail(item.reportId, item.scope, item.insightFilter, item);
      });
      body.appendChild(open);
      detail.append(summary, body);
      return detail;
    }

    function proposalTarget(rows, findingIds = [], sourceLinks = []) {
      const views = new Set(rows.map(row => planView(row.reportKey)));
      const planIds = [...new Set(rows.map(row => row.id).filter(Boolean))];
      const plans = new Set(rows.map(row => row.reportKey));
      const refs = sourceLinks.filter(ref => plans.has(ref.report_key));
      return {view: views.size === 1 ? [...views][0] : "actions", reportId: "detail-plans", scope: "plan",
        planIds, findingIds, sourceLinks: refs.length ? refs : sourceLinks};
    }

    function linkedPlanRows(item) {
      // Canonical findings may embed actions from several reports. Match
      // the complete payload, never just a display name or service.
      const key = value => JSON.stringify(value, (_, obj) => obj && typeof obj === "object" && !Array.isArray(obj)
        ? Object.fromEntries(Object.keys(obj).sort().map(k => [k, obj[k]])) : obj);
      const refs = new Set((item.sourceLinks || []).map(ref => ref.report_key));
      return state.planRows.filter(row => (item.linkedActions || []).some(action => {
        if (!action || !row.id || !action.service || row.service !== action.service) return false;
        if (action.id && row.raw?.id) return action.id === row.raw.id && (!refs.size || refs.has(row.reportKey));
        const data = action.data;
        return data && Object.keys(data).length > 0 && key(data) === key(row.actionData)
          && (!action.report_key || action.report_key === row.reportKey);
      }));
    }

    function openReportDetail(reportId, scope, insightFilter, target = {}) {
      if (scope === "audit") state.filter = "problems";
      if (scope === "sync") state.syncFilter = "needs_action";
      if (scope === "insight") state.insightFilter = insightFilter || (state.view === "native" ? "native" : state.view === "yaml" ? "yaml" : "needs_action");
      if (scope === "plan") {
        state.linkedPlanIds = target.planIds || [];
        state.planFilter = target.planIds ? "linked" : target.reportKey || "all";
        state.linkedFindingIds = target.findingIds || [];
        if (target.planIds) for (const row of planRowsForFilter()) state.planGroupExpanded[resolveGroupForPlanRow(row)] = true;
      }
      const entity = target.sourceObject?.entity_id;
      const rows = scope === "audit" ? rowsForFilter() : scope === "sync" ? syncRowsForFilter()
        : scope === "insight" ? insightRowsForFilter() : [];
      const rowIndex = entity ? rows.findIndex(row => row.entity === entity) : -1;
      if (scope === "insight" && rowIndex >= RESOLVE_GROUP_LIMIT) state.advExpanded.insights = true;
      render();
      const report = document.getElementById(reportId);
      if (!report) return;
      report.open = true;
      requestAnimationFrame(() => {
        const tableId = {audit: "rows", sync: "sync-rows", insight: "insight-rows"}[scope];
        const focus = rowIndex >= 0 ? document.getElementById(tableId)?.children[rowIndex] : null;
        if (focus) {focus.tabIndex = -1; focus.focus?.({preventScroll: true});}
        (focus || report).scrollIntoView({behavior: "smooth", block: focus ? "center" : "start"});
      });
    }

    function openResolveItem(item) {
      const refs = item.sourceRef ? [item.sourceRef] : item.sourceLinks || [];
      const changed = refs.find(ref => {
        const report = overviewReport(state.data, ref.report_key);
        return ref.file && (String(ref.file).split(/[\\/]/).pop() !== report.file
          || (ref.generated_at && report.generated_at && ref.generated_at !== report.generated_at));
      });
      if (changed) {
        const latest = overviewReport(state.data, changed.report_key);
        if (!latest.available || !latest.file) {
          if (state.view === "dashboard") setView("actions");
          setStatus("La fonte indicata non è disponibile. Aggiorna l'analisi prima di procedere.", "bad");
          return;
        }
        if (!window.confirm("Il report originale non è più quello corrente. Aprire l'ultima versione disponibile? Le righe potrebbero essere diverse.")) return;
      }
      if (item.view && item.view !== state.view) setView(item.view);
      openReportDetail(item.reportId, item.scope, item.insightFilter, item);
    }

    function techDetailsList(pairs) {
      const list = document.createElement("dl");
      list.className = "tech-details-list";
      for (const [label, value] of pairs) {
        const dt = document.createElement("dt");
        dt.textContent = label;
        const dd = document.createElement("dd");
        const code = document.createElement("code");
        code.textContent = String(value);
        dd.appendChild(code);
        list.append(dt, dd);
      }
      return list;
    }

    function resolveFocusedDetail(item) {
      const detail = document.createElement("details");
      detail.className = "resolve-focused";
      detail.open = state.resolveFocusedKey === item.key;
      const summary = document.createElement("summary");
      summary.textContent = "Esito e prossimi passi";
      detail.appendChild(summary);
      const list = document.createElement("dl");
      list.className = "tech-details-list";
      for (const [label, value] of item.focus || [["Esito", item.desc], ["Data", item.evidence], ["Prossimo passo", item.action]]) {
        const term = document.createElement("dt");
        term.textContent = label;
        const description = document.createElement("dd");
        description.textContent = value;
        list.append(term, description);
      }
      detail.appendChild(list);
      const technical = document.createElement("button");
      technical.textContent = "Apri report tecnico";
      technical.addEventListener("click", () => openResolveItem(item));
      detail.appendChild(technical);
      for (const ref of item.sourceLinks || []) {
        const source = document.createElement("button");
        source.textContent = "Apri fonte: " + (readableActionName(ref.report_key) || ref.report_key || "report")
          + " · " + resolveReportDate({generated_at: ref.generated_at, file: ref.file});
        source.addEventListener("click", () => openResolveItem({...canonicalSourceTarget(ref),
          findingIds: item.findingIds, sourceObject: item.sourceObject}));
        detail.appendChild(source);
      }
      if (item.linkedActions?.length) {
        const proposal = document.createElement("button");
        proposal.textContent = "Apri le proposte collegate";
        proposal.addEventListener("click", () => openResolveItem(proposalTarget(linkedPlanRows(item), item.findingIds, item.sourceLinks)));
        detail.appendChild(proposal);
      }
      return detail;
    }

    function resolveRowNode(item) {
      const row = document.createElement("div");
      row.className = "resolve-row";
      const head = document.createElement("div");
      head.className = "resolve-row-head";
      const title = document.createElement("h3");
      title.className = "resolve-row-title";
      title.textContent = item.title;
      const badge = document.createElement("span");
      badge.className = "risk-badge " + item.risk.cls;
      badge.textContent = item.risk.label;
      head.append(title, badge);
      const object = document.createElement("div");
      object.className = "resolve-row-object";
      object.textContent = item.object;
      const desc = document.createElement("p");
      desc.className = "resolve-row-desc";
      desc.textContent = item.desc;
      const action = document.createElement("p");
      action.className = "resolve-row-action";
      action.textContent = "Consigliato: " + item.action;
      const controls = document.createElement("div");
      controls.className = "resolve-row-controls";
      const openBtn = document.createElement("button");
      openBtn.className = "primary";
      openBtn.textContent = item.open;
      const focused = item.kind ? resolveFocusedDetail(item) : null;
      openBtn.addEventListener("click", () => {
        if (!focused) {openResolveItem(item); return;}
        state.resolveFocusedKey = item.key;
        focused.open = true;
        focused.scrollIntoView({behavior: "smooth", block: "nearest"});
      });
      controls.appendChild(openBtn);
      // This extra control is deliberately restricted to the local report
      // comparison; it cannot invoke discovery, device control or mutation.
      if (item.readService === "build_post_discovery_drift") {
        const recalc = document.createElement("button");
        recalc.textContent = item.readLabel;
        recalc.addEventListener("click", async () => {
          recalc.disabled = true;
          state.resolveFocusedKey = item.key;
          try {
            await runAction("build_post_discovery_drift", {});
            if (focused) focused.open = true;
          } catch (err) {
            setStatus("Ricalcolo non riuscito: consulta l'esito dell'analisi.", "bad");
          } finally {
            recalc.disabled = false;
          }
        });
        controls.appendChild(recalc);
      }
      row.append(head, object, desc);
      if (item.evidence) {
        const evidence = document.createElement("p");
        evidence.className = "muted";
        evidence.textContent = item.evidence;
        row.appendChild(evidence);
      }
      row.append(action, controls);
      if (focused) row.appendChild(focused);
      if (item.tech && item.tech.length) {
        const tech = document.createElement("details");
        tech.className = "tech-details";
        const summary = document.createElement("summary");
        summary.textContent = "Dettagli tecnici";
        tech.appendChild(summary);
        tech.appendChild(techDetailsList(item.tech));
        row.appendChild(tech);
      }
      return row;
    }

    function renderResolveGroups() {
      const wrap = document.getElementById("resolve-groups");
      if (!wrap) return;
      wrap.replaceChildren();
      if (state.mode !== "risolvi") return;
      const canonical = canonicalAttention(state.data);
      if (canonical) {renderCanonicalResolveGroups(wrap, canonical); return;}
      const intro = document.createElement("p");
      intro.className = "resolve-intro";
      intro.textContent = "Prima verrà mostrata un'anteprima. Nessuna modifica sarà applicata finché non confermi esplicitamente.";
      wrap.appendChild(intro);
      if (!state.data) {
        const unavailable = document.createElement("div");
        unavailable.className = "resolve-empty";
        unavailable.textContent = "Dati non disponibili al momento. Riprova tra poco.";
        wrap.appendChild(unavailable);
        return;
      }
      const groups = buildResolveGroupItems(state);
      for (const def of resolveGroupDefs) {
        const items = groups[def.key] || [];
        const card = document.createElement("section");
        card.className = "resolve-group";
        const title = document.createElement("h2");
        title.textContent = def.title;
        const copy = document.createElement("p");
        copy.className = "muted resolve-copy";
        copy.textContent = def.copy;
        const count = document.createElement("div");
        count.className = "resolve-count";
        if (def.key === "voice") {
          const phrases = items.filter(item => item.kind === "simulation").length;
          const operations = items.filter(item => item.kind === "operation").length;
          const proposals = items.length - phrases - operations;
          const voiceReport = state.data?.reports?.build_voice_command_report;
          const voiceAvailable = voiceReport?.available && Array.isArray(voiceReport?.data?.rows);
          const incomplete = voiceAvailable && (Number(voiceReport.counts?.rows_with_warnings || 0) > phrases
            || Number(voiceReport.counts?.rows || 0) > voiceReport.data.rows.length);
          const phraseCount = !voiceAvailable ? "Frasi non ancora verificate"
            : (incomplete ? "Dati parziali: " : reportFreshness(voiceReport).kind !== "fresh" ? "Nel report da aggiornare: " : "")
              + phrases + (phrases === 1 ? " frase simulata da verificare" : " frasi simulate da verificare");
          count.textContent = phraseCount
            + " · " + operations + (operations === 1 ? " esito operativo da esaminare" : " esiti operativi da esaminare")
            + (proposals ? " · " + proposals + (proposals === 1 ? " proposta da rivedere" : " proposte da rivedere") : "");
        } else {
          count.textContent = items.length === 1 ? "1 verifica da esaminare" : items.length + " verifiche da esaminare";
        }
        card.append(title, copy, count);
        if (def.key === "voice") {
          const explanation = document.createElement("p");
          explanation.className = "muted";
          explanation.textContent = "Le simulazioni tecniche, i riepiloghi e le proprietà dei dispositivi restano negli strumenti avanzati; non sono conteggiati come guasti.";
          card.appendChild(explanation);
          for (const notice of resolveVoiceNotices(state.data?.reports)) {
            const message = document.createElement("p");
            message.className = "status warn";
            message.textContent = notice;
            card.appendChild(message);
          }
        }
        if (!items.length) {
          const empty = document.createElement("div");
          empty.className = "resolve-empty";
          empty.textContent = def.key === "voice"
            ? (resolveVoiceNotices(state.data?.reports).length ? "Esamina i limiti dell'analisi indicati sopra." : "Nessun avviso nelle frasi analizzate. Il controllo non sostituisce una prova vocale reale.")
            : resolveGroupMissingMessage(def.key, state.data?.reports) || "Non risultano problemi in questa sezione.";
          card.appendChild(empty);
        } else {
          const expanded = Boolean(state.resolveExpanded[def.key]);
          const visible = expanded ? items : items.slice(0, RESOLVE_GROUP_LIMIT);
          visible.forEach(item => card.appendChild(resolveRowNode(item)));
          if (items.length > RESOLVE_GROUP_LIMIT) {
            const toggle = document.createElement("button");
            toggle.className = "resolve-toggle";
            toggle.textContent = expanded ? "Mostra meno" : "Mostra tutti (" + items.length + ")";
            toggle.addEventListener("click", () => {
              state.resolveExpanded[def.key] = !expanded;
              renderResolveGroups();
            });
            card.appendChild(toggle);
          }
        }
        wrap.appendChild(card);
      }
    }

    function renderDetailCounts() {
      const title = document.getElementById("insight-title");
      const help = document.getElementById("insight-help");
      const context = {
        yaml:["Dispositivi esposti ad Alexa", "Controlla quali voci di alexa.yaml mancano in Home Assistant o nel catalogo Alexa."],
        native:["Compatibilità Alexa", "Queste prove simulano i comandi senza azionare i dispositivi."],
        inventory:["Inventario e regole", "Scegli un filtro per vedere cosa ha trovato ciascun controllo."]
      }[state.view];
      if (title) title.textContent = context?.[0] || "Inventario e regole";
      if (help) help.textContent = context?.[1] || "";
      const insightCount = state.view === "native"
        ? state.insightRows.filter(row => row.category === "native").length
        : state.view === "yaml"
          ? state.insightRows.filter(row => row.category === "yaml").length
          : state.insightRows.length;
      const counts = {
        "detail-room-audit-count": rowsForProblemsCount(),
        "detail-insights-count": insightCount,
        "detail-room-sync-count": syncRowsForNeedsCount(),
        "detail-plans-count": planRowsForCurrentView().length,
        "detail-apply-count": state.applyRows.length
      };
      for (const [id, count] of Object.entries(counts)) {
        const element = document.getElementById(id);
        if (element) element.textContent = count + (count === 1 ? " riga" : " righe");
      }
    }

    function viewCount(view) {
      if (view === "dashboard") return null;
      if (view === "actions") return state.planRows.length;
      if (view === "rooms") return state.syncRows.length + state.rows.length;
      if (view === "yaml") return state.insightRows.filter(row => row.category === "yaml").length + state.planRows.filter(row => String(row.reportKey || "").includes("yaml")).length;
      if (view === "native") return state.insightRows.filter(row => row.category === "native").length;
      if (view === "inventory") return state.insightRows.length;
      if (view === "history") return state.historyRows.length;
      if (view === "tools") return toolCatalog.length;
      return state.rows.length + state.insightRows.length + state.syncRows.length + state.planRows.length + state.applyRows.length + state.historyRows.length;
    }

    function setView(view) {
      state.queueFocused = false;
      const confirmation = document.getElementById("queue-confirm");
      if (confirmation && !queueBusy) confirmation.value = "";
      if (state.view !== view && document.getElementById("status")) setStatus("");
      if (state.homeDevice && view !== "dashboard") closeDeviceCard(false);
      if (view !== "actions" && workspace.editorOpen) {
        showDeviceEditor(false);
      }
      state.view = view;
      state.mode = modeOfView(view);
      if (view === "rooms") {
        requestEditorInventory();
        state.insightFilter = "rooms";
        state.syncFilter = "needs_action";
        state.filter = "problems";
      } else if (view === "yaml") {
        state.insightFilter = "yaml";
        state.planFilter = "build_yaml_editor";
      } else if (view === "native") {
        state.insightFilter = "native";
        state.planFilter = "all";
      } else if (view === "inventory") {
        state.insightFilter = "needs_action";
      } else if (view === "actions") {
        state.planFilter = "manual_review_actions";
      }
      if (["inventory","native","yaml"].includes(view)) {
        const insights = document.getElementById("detail-insights");
        if (insights) insights.open = true;
      }
      render();
    }

    function setMode(mode) {
      setView(defaultViewForMode(mode));
    }

    function renderModeBar() {
      const wrap = document.getElementById("mode-bar");
      if (!wrap) return;
      wrap.replaceChildren();
      for (const m of viewModes) {
        const button = document.createElement("button");
        button.type = "button";
        button.dataset.mode = m[0];
        button.textContent = m[1];
        button.setAttribute("role", "tab");
        button.setAttribute("aria-selected", String(state.mode === m[0]));
        if (state.mode === m[0]) button.className = "primary";
        button.addEventListener("click", () => {setMode(m[0]); window.scrollTo({top: 0});});
        wrap.appendChild(button);
      }
    }

    function renderViewTabs() {
      const wrap = document.getElementById("view-tabs");
      wrap.replaceChildren();
      const modeViews = (viewModes.find(m => m[0] === state.mode) || [null, null, []])[2];
      for (const [key, label] of viewTabs) {
        if (!modeViews.includes(key)) continue;
        const button = document.createElement("button");
        const count = viewCount(key);
        const labelEl = document.createElement("span");
        labelEl.textContent = label;
        button.appendChild(labelEl);
        if (count) {
          const countEl = document.createElement("span");
          countEl.className = "tab-count";
          countEl.textContent = String(count);
          button.appendChild(countEl);
        }
        if (count) button.title = count + " righe nei report; possono riferirsi allo stesso oggetto";
        if (state.view === key) button.className = "primary";
        button.addEventListener("click", () => setView(key));
        wrap.appendChild(button);
      }
    }

    function applyViewVisibility() {
      document.querySelector?.("main")?.toggleAttribute("data-insights", ["native","yaml"].includes(state.view));
      document.querySelectorAll("[data-views]").forEach(section => {
        const views = String(section.dataset.views || "").split(/\s+/).filter(Boolean);
        const visible = views.includes(state.view) || (state.view === "all" && views.includes("all"));
        section.classList.toggle("view-hidden", !visible);
      });
    }

    function metricTile(label, value, cls, rawKey) {
      const item = document.createElement("div");
      item.className = "metric " + cls;
      if (rawKey) item.title = rawKey;
      const labelEl = document.createElement("div");
      labelEl.className = "label";
      labelEl.textContent = label;
      const valueEl = document.createElement("div");
      valueEl.className = "value";
      valueEl.textContent = value;
      item.append(labelEl, valueEl);
      return item;
    }

    function renderMetrics() {
      const report = state.data?.reports?.audit_alexa_to_ha;
      const counts = report?.counts || {};
      const wrap = document.getElementById("metrics");
      wrap.replaceChildren();
      wrap.classList.toggle("metrics-stacked", !report || state.view !== "dashboard");
      if (!report) {
        const empty = document.createElement("p");
        empty.className = "muted";
        empty.textContent = "I dati tecnici non sono disponibili. Aggiorna l'analisi.";
        wrap.appendChild(empty);
        document.getElementById("audit-file").textContent = "";
        return;
      }
      if (state.view === "dashboard") {
        const metrics = [
          ["Alexa OK", counts.ok ?? 0, "ok"],
          ["Mismatch", counts.area_mismatch ?? 0, counts.area_mismatch ? "bad" : "ok"],
          ["Senza area", counts.ha_area_missing ?? 0, counts.ha_area_missing ? "warn" : "ok"],
          ["Gruppi vuoti", counts.empty_groups ?? 0, counts.empty_groups ? "warn" : "ok"]
        ];
        for (const [label, value, cls] of metrics) wrap.appendChild(metricTile(label, value, cls));
      } else {
        const primary = [
          ["Dispositivi allineati", counts.ok ?? 0, "ok", "ok"],
          ["Stanza non allineata", counts.area_mismatch ?? 0, counts.area_mismatch ? "bad" : "ok", "area_mismatch"],
          ["Senza area", counts.ha_area_missing ?? 0, counts.ha_area_missing ? "warn" : "ok", "ha_area_missing"],
          ["HA senza stanza", overviewHomeless(state.data), overviewHomeless(state.data) ? "warn" : "ok", "homeless_endpoints"],
          ["Gruppi vuoti", counts.empty_groups ?? 0, counts.empty_groups ? "warn" : "ok", "empty_groups"]
        ];
        const technical = [
          ["Dispositivi esterni nelle stanze", counts.external_endpoints_in_rooms ?? 0, counts.external_endpoints_in_rooms ? "warn" : "ok", "external_endpoints_in_rooms"],
          ["Esterni OK", counts.allowed_external_endpoints_in_rooms ?? 0, "ok", "allowed_external_endpoints_in_rooms"],
          ["Ignorati dalle verifiche", counts.ignored_homeless_endpoints ?? 0, "ok", "ignored_homeless_endpoints"]
        ];
        const grid = document.createElement("div");
        grid.className = "metrics-grid";
        for (const [label, value, cls, rawKey] of primary) grid.appendChild(metricTile(label, value, cls, rawKey));
        wrap.appendChild(grid);
        const tech = document.createElement("details");
        tech.className = "metrics-tech";
        tech.open = state.metricsTechOpen;
        tech.addEventListener("toggle", () => { state.metricsTechOpen = tech.open; });
        const summary = document.createElement("summary");
        summary.textContent = "Mostra metriche tecniche";
        const techGrid = document.createElement("div");
        techGrid.className = "metrics-grid";
        for (const [label, value, cls, rawKey] of technical) techGrid.appendChild(metricTile(label, value, cls, rawKey));
        tech.append(summary, techGrid);
        wrap.appendChild(tech);
      }
      document.getElementById("audit-file").textContent = report.file ? report.file + " - " + (report.path || "") : "";
    }

    function renderDashboardFocus() {
      const wrap = document.getElementById("dashboard-focus");
      if (!wrap) return;
      wrap.replaceChildren();
      const auditCounts = state.data?.reports?.audit_alexa_to_ha?.counts || {};
      const yamlCounts = state.data?.reports?.audit_alexa_yaml?.counts || {};
      const nativeCounts = state.data?.reports?.build_native_dispatch_dry_run?.counts || {};
      const voiceCounts = state.data?.reports?.build_voice_ready_report?.counts || {};
      const attentionCounts = state.data?.reports?.build_attention_report?.counts || {};
      const roomIssues =
        Number(auditCounts.homeless_endpoints || 0) +
        Number(auditCounts.empty_groups || 0) +
        Number(auditCounts.ha_area_mismatches || auditCounts.area_mismatch || 0) +
        Number(auditCounts.ha_area_missing || 0);
      const yamlIssues = [
        "entity_config_missing",
        "entity_config_orphans",
        "ha_entity_missing",
        "alexa_endpoint_missing",
        "name_mismatches",
        "display_category_mismatches",
        "duplicate_include_entities",
        "excluded_included_entities"
      ].reduce((total, key) => total + Number(yamlCounts[key] || 0), 0);
      const nativeIssues =
        Number(nativeCounts.errors || 0) +
        Number(nativeCounts.payload_errors || 0) +
        Number(nativeCounts.unresolved_ha_data_fields || 0);
      const voiceIssues = Number(voiceCounts.critical || 0) + Number(voiceCounts.warnings || 0);
      const cards = [
        {
          title: "Comandi vocali",
          value: voiceIssues,
          state: voiceIssues ? (Number(voiceCounts.critical || 0) ? "critico" : "avviso") : "ok",
          tone: Number(voiceCounts.critical || 0) ? "bad" : voiceIssues ? "warn" : "ok",
          detail: "Critiche " + Number(voiceCounts.critical || 0) + ", avvisi " + Number(voiceCounts.warnings || 0) + ", azioni " + Number(attentionCounts.quick_actions || 0),
          view: "actions",
          service: "run_voice_ready_check",
          actionLabel: "Verifica"
        },
        {
          title: "Stanze e gruppi",
          value: roomIssues,
          state: roomIssues ? "da ordinare" : "ok",
          tone: roomIssues ? "warn" : "ok",
          detail: "Senza stanza " + Number(auditCounts.homeless_endpoints || 0) + ", gruppi vuoti " + Number(auditCounts.empty_groups || 0) + ", non allineati " + Number(auditCounts.ha_area_mismatches || auditCounts.area_mismatch || 0),
          view: "rooms",
          service: "build_room_assignment_editor",
          actionLabel: "Editor"
        },
        {
          title: "Dispositivi esposti ad Alexa",
          value: yamlIssues,
          state: yamlIssues ? "da verificare" : "ok",
          tone: yamlIssues ? "warn" : "ok",
          detail: "Config mancanti/orfane, nomi e categorie esposte ad Alexa",
          view: "yaml",
          service: "audit_alexa_yaml",
          actionLabel: "Audit"
        },
        {
          title: "Compatibilità Alexa",
          value: nativeIssues,
          state: nativeIssues ? "avviso" : "pronto",
          tone: nativeIssues ? "warn" : "ok",
          detail: "Instradamenti " + Number(nativeCounts.dispatch_rows || 0) + ", pronti " + Number(nativeCounts.ready || 0) + ", non risolti " + Number(nativeCounts.unresolved_ha_data_fields || 0),
          view: "native",
          service: "build_native_dispatch_dry_run",
          actionLabel: "Anteprima"
        }
      ];
      for (const card of cards) {
        const item = document.createElement("article");
        item.className = "workflow-card " + card.tone;
        const head = document.createElement("div");
        head.className = "workflow-card-head";
        const title = document.createElement("h2");
        title.className = "workflow-card-title";
        title.textContent = card.title;
        const stateEl = document.createElement("div");
        stateEl.className = "workflow-card-state";
        stateEl.textContent = card.state;
        head.append(title, stateEl);
        const value = document.createElement("div");
        value.className = "workflow-card-value";
        value.textContent = String(card.value);
        const detail = document.createElement("div");
        detail.className = "workflow-card-detail";
        detail.textContent = card.detail;
        const actions = document.createElement("div");
        actions.className = "workflow-card-actions";
        const openButton = document.createElement("button");
        openButton.className = "primary";
        openButton.textContent = "Apri";
        openButton.addEventListener("click", () => setView(card.view));
        const runButton = document.createElement("button");
        runButton.textContent = card.actionLabel;
        runButton.addEventListener("click", () => runAction(card.service).catch(err => setStatus(String(err), "bad")));
        actions.append(openButton, runButton);
        item.append(head, value, detail, actions);
        wrap.appendChild(item);
      }
    }

    function renderVoiceReadyOverview() {
      const wrap = document.getElementById("voice-ready-overview");
      wrap.replaceChildren();
      const compact = state.view === "dashboard";
      wrap.className = compact ? "voice-overview dashboard-mode" : "voice-overview";
      const report = state.data?.reports?.build_voice_ready_report || {};
      const runner = state.data?.reports?.run_voice_ready_check || {};
      const attention = state.data?.reports?.build_attention_report || {};
      const counts = report.counts || {};
      const attentionCounts = attention.counts || {};
      const canonical = canonicalAttention(state.data);
      const critical = canonical ? canonical.totals.critical : Number(counts.critical || 0);
      const warnings = canonical ? canonical.totals.warnings : Number(counts.warnings || 0);
      const ready = Number(counts.ready_actions || 0);
      const quickActions = Number(attentionCounts.quick_actions || 0);
      const needsReview = (canonical ? !canonical.complete : !report.available || reportHasFailure(report))
        || (runner.available && reportOutcome(runner, "run_voice_ready_check") !== "complete");
      const status = critical ? "bad" : warnings || needsReview ? "warn" : "ok";
      const statusText = needsReview ? "ANALISI DA COMPLETARE" : canonical ? canonical.totals.current ? "PROBLEMI ATTUALI" : "NESSUN PROBLEMA ATTUALE"
        : critical ? "CRITICO" : warnings ? "AVVISO" : "OK";

      const head = document.createElement("div");
      head.className = "voice-overview-head";
      const titleWrap = document.createElement("div");
      const title = document.createElement("h2");
      title.className = "voice-title";
      title.textContent = "Stato comandi vocali";
      const file = document.createElement("div");
      file.className = "voice-file";
      const fileParts = [];
      if (report.file) fileParts.push(report.file);
      if (runner.file) fileParts.push("check: " + runner.file);
      if (attention.file) fileParts.push("next: " + attention.file);
      const generatedAt = report.generated_at || runner.generated_at || attention.generated_at || "";
      file.textContent = compact
        ? (generatedAt ? "Aggiornato " + formatShortDate(generatedAt) : "Report da aggiornare")
        : (fileParts.join(" | ") || "Nessun report disponibile");
      titleWrap.append(title, file);
      const stateEl = document.createElement("div");
      stateEl.className = "voice-state " + status;
      stateEl.textContent = statusText;
      const actionWrap = document.createElement("div");
      actionWrap.className = "voice-actions";
      const runButton = document.createElement("button");
      runButton.textContent = "Analisi completa · 35 passaggi";
      runButton.addEventListener("click", () => runAction("run_voice_ready_check").catch(err => setStatus(String(err), "bad")));
      actionWrap.append(stateEl, runButton);
      head.append(titleWrap, actionWrap);
      wrap.appendChild(head);
      if (runner.available) wrap.appendChild(guidedText("p", workflowSummary(runner), "muted"));

      const grid = document.createElement("div");
      grid.className = "voice-overview-grid";
      const statRows = compact
        ? [
            ["Critiche", critical, critical ? "bad" : "ok"],
            ["Avvisi", warnings, warnings ? "warn" : "ok"],
            ["Azioni", quickActions, quickActions ? "warn" : "ok"],
            ["Pronte", ready, "ok"],
            ["HA senza stanza", overviewHomeless(state.data), overviewHomeless(state.data) ? "warn" : "ok"],
            ["Doppioni", state.data?.reports?.list_rooms?.counts?.duplicate_group_names ?? 0, (state.data?.reports?.list_rooms?.counts?.duplicate_group_names ?? 0) ? "bad" : "ok"]
          ]
        : [
            ["Critiche", critical, critical ? "bad" : "ok"],
            ["Avvisi", warnings, warnings ? "warn" : "ok"],
            ["Pronte", ready, "ok"],
            ["Prossime", quickActions, quickActions ? "warn" : "ok"],
            ["Passaggi riusciti", runner.counts?.ok ?? "—", needsReview ? "warn" : "ok"]
          ];
      for (const [label, value, cls] of statRows) {
        const item = document.createElement("div");
        item.className = "voice-stat " + cls;
        const labelEl = document.createElement("div");
        labelEl.className = "label";
        labelEl.textContent = label;
        const valueEl = document.createElement("div");
        valueEl.className = "value";
        valueEl.textContent = value;
        item.append(labelEl, valueEl);
        grid.appendChild(item);
      }
      wrap.appendChild(grid);

      if (!compact) {
        const focus = document.createElement("div");
        focus.className = "voice-focus";
        const severityRank = {critical: 0, warning: 1, ready: 2, ok: 3};
        const rows = (canonical ? canonical.current : report.data?.rows || [])
          .filter(row => canonical || Number(row.count || 0) > 0)
          .sort((left, right) => (severityRank[left.severity] ?? 9) - (severityRank[right.severity] ?? 9))
          .slice(0, 5);
        if (!rows.length) {
          const empty = document.createElement("div");
          empty.className = "muted";
          empty.textContent = canonical ? canonical.complete
            ? "Nessun problema attuale nei dati analizzati. Il funzionamento dei comandi reali resta da verificare."
            : "L’analisi è incompleta. Controlla nei report quali dati mancano."
            : report.available === false ? "Esegui la verifica comandi vocali" : "Nessuna anomalia nel report corrente";
          focus.appendChild(empty);
        }
        for (const row of rows) {
          const item = document.createElement("div");
          item.className = "voice-focus-row";
          const statusTag = document.createElement("span");
          statusTag.className = "tag " + tagClass(row.severity || row.status);
          statusTag.textContent = canonical ? canonicalFindingText(row).title : row.status || row.severity || "";
          const detail = document.createElement("div");
          detail.className = "detail";
          detail.textContent = canonical ? [row.object?.name || row.object?.entity_id, canonicalFindingText(row).description].filter(Boolean).join(" · ")
            : [row.source, row.detail].filter(Boolean).join(" - ");
          const count = document.createElement("div");
          count.className = "count";
          count.textContent = String(canonical ? 1 : row.count ?? 0);
          item.append(statusTag, detail, count);
          focus.appendChild(item);
        }
        wrap.appendChild(focus);
      }

      const runnableServices = new Set([
        "check_alexa_session",
        "run_voice_ready_check",
        "audit_alexa_to_ha",
        "build_post_discovery_drift",
        "diff_inventory",
        "build_yaml_cleanup_plan",
        "build_alexa_yaml_plan",
        "build_yaml_editor",
        "apply_alexa_yaml_plan",
        "build_room_sync_plan",
        "build_room_membership_editor",
        "build_room_assignment_editor",
        "build_homeless_triage",
        "list_rooms",
        "validate_policy",
        "build_policy_editor",
        "build_approved_policy_plan",
        "validate_semantic_policy",
        "build_semantic_device_model",
        "build_master_feature_wizard",
        "build_master_feature_create_plan",
        "build_native_discovery_preview",
        "build_native_state_report_preview",
        "build_native_readiness_report",
        "build_native_directive_plan",
        "build_native_handler_fixtures",
        "build_native_dispatch_dry_run",
        "build_voice_command_report"
      ]);
      const nextActions = (attention.data?.quick_actions || [])
        .filter(action => action.service && runnableServices.has(action.service))
        .slice(0, 3);
      const nextWrap = document.createElement("div");
      nextWrap.className = "voice-next";
      const nextTitle = document.createElement("div");
      nextTitle.className = "voice-next-title";
      nextTitle.textContent = compact ? "Prossime mosse" : "Prossime azioni";
      const nextButtons = document.createElement("div");
      nextButtons.className = "voice-next-actions";
      if (!nextActions.length) {
        const empty = document.createElement("div");
        empty.className = "muted";
        empty.textContent = attention.available === false ? "Esegui la verifica comandi vocali" : "Nessuna azione rapida eseguibile";
        nextButtons.appendChild(empty);
      }
      for (const action of nextActions) {
        const button = document.createElement("button");
        button.textContent = action.label || action.service;
        button.title = [action.service, action.first_status].filter(Boolean).join(" - ");
        button.addEventListener("click", () => runAction(action.service).catch(err => setStatus(String(err), "bad")));
        nextButtons.appendChild(button);
      }
      nextWrap.append(nextTitle, nextButtons);
      wrap.appendChild(nextWrap);
    }

    function renderInsightSummary() {
      const diffCounts = state.data?.reports?.diff_inventory?.counts || {};
      const postDiscoveryCounts = state.data?.reports?.build_post_discovery_drift?.counts || {};
      const voiceReadyCounts = state.data?.reports?.build_voice_ready_report?.counts || {};
      const roomCounts = state.data?.reports?.list_rooms?.counts || {};
      const complexCounts = state.data?.reports?.audit_complex_devices?.counts || {};
      const voiceCounts = state.data?.reports?.build_voice_surface_report?.counts || {};
      const voiceCommandCounts = state.data?.reports?.build_voice_command_report?.counts || {};
      const homelessCounts = state.data?.reports?.build_homeless_triage?.counts || {};
      const renameCounts = state.data?.reports?.build_rename_advisor?.counts || {};
      const policyEditorCounts = state.data?.reports?.build_policy_editor?.counts || {};
      const yamlCounts = state.data?.reports?.audit_alexa_yaml?.counts || {};
      const yamlEditorCounts = state.data?.reports?.build_yaml_editor?.counts || {};
      const yamlPlanCounts = state.data?.reports?.build_alexa_yaml_plan?.counts || {};
      const yamlCleanupPlanCounts = state.data?.reports?.build_yaml_cleanup_plan?.counts || {};
      const semanticPolicyCounts = state.data?.reports?.validate_semantic_policy?.counts || {};
      const masterWizardCounts = state.data?.reports?.build_master_feature_wizard?.counts || {};
      const masterCreateCounts = state.data?.reports?.build_master_feature_create_plan?.counts || {};
      const nativePreviewCounts = state.data?.reports?.build_native_discovery_preview?.counts || {};
      const nativeStateCounts = state.data?.reports?.build_native_state_report_preview?.counts || {};
      const nativeReadinessCounts = state.data?.reports?.build_native_readiness_report?.counts || {};
      const nativeDirectiveCounts = state.data?.reports?.build_native_directive_plan?.counts || {};
      const nativeFixtureCounts = state.data?.reports?.build_native_handler_fixtures?.counts || {};
      const nativeDispatchCounts = state.data?.reports?.build_native_dispatch_dry_run?.counts || {};
      const semanticYamlPlanCounts = state.data?.reports?.build_semantic_yaml_plan?.counts || {};
      const approvedYamlPlanCounts = state.data?.reports?.build_approved_yaml_plan?.counts || {};
      // Missing measurements must not appear as successful zeroes.
      const total = (...values) => {
        const measured = values.filter(value => Number.isSafeInteger(value) && value >= 0);
        return measured.length ? measured.reduce((a, b) => a + b, 0) : undefined;
      };
      const diffTotal = total(...Object.values(diffCounts));
      const metrics = [
        ["Problemi critici", voiceReadyCounts.critical, voiceReadyCounts.critical ? "bad" : "ok"],
        ["Avvisi sui dispositivi", voiceReadyCounts.warnings, voiceReadyCounts.warnings ? "warn" : "ok"],
        ["Azioni pronte", voiceReadyCounts.ready_actions, "ok"],
        ["Differenze tra gli elenchi", diffTotal, diffTotal ? "warn" : "ok"],
        ["Differenze dopo la ricerca", postDiscoveryCounts.drift_total, postDiscoveryCounts.drift_total ? "warn" : "ok"],
        ["Confronti ancora da eseguire", postDiscoveryCounts.needs_diff_after_discovery, postDiscoveryCounts.needs_diff_after_discovery ? "warn" : "ok"],
        ["Ricerche non riuscite", postDiscoveryCounts.discovery_failed, postDiscoveryCounts.discovery_failed ? "warn" : "ok"],
        ["Gruppi vuoti", roomCounts.empty_groups, roomCounts.empty_groups ? "warn" : "ok"],
        ["Stanze con lo stesso nome", roomCounts.duplicate_group_names, roomCounts.duplicate_group_names ? "bad" : "ok"],
        ["Possibili duplicati", complexCounts.duplicate_logical_devices, complexCounts.duplicate_logical_devices ? "warn" : "ok"],
        ["Luci a colori esterne", complexCounts.external_color_capable_lights, complexCounts.external_color_capable_lights ? "warn" : "ok"],
        ["Stanze", voiceCounts.rooms, "ok"],
        ["Frasi da controllare", voiceCommandCounts.rows_with_warnings, voiceCommandCounts.rows_with_warnings ? "warn" : "ok"],
        ["Proposte per dispositivi senza stanza", homelessCounts.suggested_actions, homelessCounts.suggested_actions ? "warn" : "ok"],
        ["Nomi esaminati", renameCounts.endpoint_rows, "ok"],
      ];
      const policyMetrics = [
        ["Modifiche alle regole", total(policyEditorCounts.stale_entries, policyEditorCounts.suggested_new_entries, policyEditorCounts.invalid_values), (policyEditorCounts.invalid_values || policyEditorCounts.stale_entries || policyEditorCounts.suggested_new_entries) ? "warn" : "ok"],
        ["Problemi nelle regole di abbinamento", total(semanticPolicyCounts.errors, semanticPolicyCounts.warnings), semanticPolicyCounts.errors ? "bad" : semanticPolicyCounts.warnings ? "warn" : "ok"],
        ["Abbinamenti esaminati", masterWizardCounts.devices, (masterWizardCounts.needs_fix || masterWizardCounts.review || masterWizardCounts.next_actions) ? "warn" : "ok"],
        ["Piani per luci composte pronti", masterCreateCounts.ready, (masterCreateCounts.blocked || masterCreateCounts.warnings || masterCreateCounts.suggested_actions) ? "warn" : "ok"],
      ];
      const nativeMetrics = [
        ["Dispositivi simulati", nativePreviewCounts.endpoints, (nativePreviewCounts.blocked || nativePreviewCounts.review || nativePreviewCounts.warnings) ? "warn" : "ok"],
        ["Stati simulati pronti", nativeStateCounts.ready, (nativeStateCounts.error || nativeStateCounts.warning) ? "warn" : "ok"],
        ["Dispositivi pronti nella simulazione", nativeReadinessCounts.ready, (nativeReadinessCounts.blocked || nativeReadinessCounts.review || nativeReadinessCounts.warnings) ? "warn" : "ok"],
        ["Gestori da implementare", nativeReadinessCounts.directive_handlers_todo, nativeReadinessCounts.directive_handlers_todo ? "warn" : "ok"],
        ["Gestori previsti", nativeDirectiveCounts.handlers, nativeDirectiveCounts.needs_manual_mapping ? "warn" : "ok"],
        ["Dati di test", nativeFixtureCounts.fixtures, nativeFixtureCounts.skipped ? "warn" : "ok"],
        ["Instradamenti simulati pronti", nativeDispatchCounts.ready, (nativeDispatchCounts.errors || nativeDispatchCounts.warnings) ? "warn" : "ok"],
        ["Payload · errori nei dati del comando", nativeDispatchCounts.payload_errors, nativeDispatchCounts.payload_errors ? "warn" : "ok"],
        ["Dati HA risolti", nativeDispatchCounts.resolved_ha_data_fields, nativeDispatchCounts.unresolved_ha_data_fields ? "warn" : "ok"],
        ["Contesto · proprietà dello stato", nativeDispatchCounts.state_context_properties, nativeDispatchCounts.placeholder_context_properties ? "warn" : "ok"]
      ];
      const yamlMetrics = [
        ["Avvisi in alexa.yaml", yamlCounts.warnings, yamlCounts.warnings ? "warn" : "ok"],
        ["Voci da controllare", total(yamlEditorCounts.needs_edit, yamlEditorCounts.missing_ha_entity, yamlEditorCounts.config_orphan), (yamlEditorCounts.needs_edit || yamlEditorCounts.missing_ha_entity || yamlEditorCounts.config_orphan) ? "warn" : "ok"],
        ["Modifiche proposte", yamlPlanCounts.actions, yamlPlanCounts.actions ? "warn" : "ok"],
        ["Voci da ripulire", yamlCleanupPlanCounts.actions, yamlCleanupPlanCounts.actions ? "warn" : "ok"],
        ["Modifiche per dispositivi composti", semanticYamlPlanCounts.actions, semanticYamlPlanCounts.actions ? "warn" : "ok"],
        ["Modifiche selezionate", approvedYamlPlanCounts.actions, approvedYamlPlanCounts.actions ? "warn" : "ok"]
      ];
      const visibleMetrics = state.view === "native" ? nativeMetrics
        : state.view === "yaml" ? yamlMetrics
        : [...metrics, ...policyMetrics, ...nativeMetrics, ...yamlMetrics];
      const wrap = document.getElementById("insight-summary");
      wrap.replaceChildren();
      for (const [label, value, cls] of visibleMetrics) {
        if (Number.isSafeInteger(value) && value >= 0) wrap.appendChild(metricTile(label, value, cls));
      }
      if (!wrap.children.length && !insightRowsForFilter().length) {
        const next = {
          native:["Manca una simulazione di compatibilità.", "Apri la simulazione", "build_native_discovery_preview"],
          yaml:["Nessun controllo del file alexa.yaml disponibile.", "Apri il controllo del file", "audit_alexa_yaml"]
        }[state.view];
        wrap.appendChild(guidedText("p", next?.[0] || "Non ci sono ancora dati da mostrare. Inizia dalla lettura dei dispositivi.", "muted"));
        if (next) wrap.appendChild(homeButton("insight-open-tool", next[1], () => openWorkspaceTool(next[2])));
      }
      const diff = state.data?.reports?.diff_inventory || {};
      const postDiscovery = state.data?.reports?.build_post_discovery_drift || {};
      const voiceReady = state.data?.reports?.build_voice_ready_report || {};
      const voiceRunner = state.data?.reports?.run_voice_ready_check || {};
      const rooms = state.data?.reports?.list_rooms || {};
      const complex = state.data?.reports?.audit_complex_devices || {};
      const semantic = state.data?.reports?.build_semantic_device_model || {};
      const masterWizard = state.data?.reports?.build_master_feature_wizard || {};
      const masterCreate = state.data?.reports?.build_master_feature_create_plan || {};
      const nativePreview = state.data?.reports?.build_native_discovery_preview || {};
      const nativeState = state.data?.reports?.build_native_state_report_preview || {};
      const nativeReadiness = state.data?.reports?.build_native_readiness_report || {};
      const nativeDirectives = state.data?.reports?.build_native_directive_plan || {};
      const nativeFixtures = state.data?.reports?.build_native_handler_fixtures || {};
      const nativeDispatch = state.data?.reports?.build_native_dispatch_dry_run || {};
      const voice = state.data?.reports?.build_voice_surface_report || {};
      const voiceCommands = state.data?.reports?.build_voice_command_report || {};
      const homeless = state.data?.reports?.build_homeless_triage || {};
      const rename = state.data?.reports?.build_rename_advisor || {};
      const policyEditor = state.data?.reports?.build_policy_editor || {};
      const approvedPolicyPlan = state.data?.reports?.build_approved_policy_plan || {};
      const semanticPolicy = state.data?.reports?.validate_semantic_policy || {};
      const semanticPolicyRender = state.data?.reports?.render_semantic_policy || {};
      const yaml = state.data?.reports?.audit_alexa_yaml || {};
      const yamlEditor = state.data?.reports?.build_yaml_editor || {};
      const yamlPlan = state.data?.reports?.build_alexa_yaml_plan || {};
      const yamlCleanupPlan = state.data?.reports?.build_yaml_cleanup_plan || {};
      const semanticYamlPlan = state.data?.reports?.build_semantic_yaml_plan || {};
      const approvedYamlPlan = state.data?.reports?.build_approved_yaml_plan || {};
      const files = [];
      if (voiceReady.file) files.push("Voice ready: " + voiceReady.file);
      if (voiceRunner.file) files.push("Voice check: " + voiceRunner.file);
      if (diff.file) files.push("Diff: " + diff.file);
      if (postDiscovery.file) files.push("Post-discovery: " + postDiscovery.file);
      if (rooms.file) files.push("Stanze: " + rooms.file);
      if (complex.file) files.push("Policy: " + complex.file);
      if (semantic.file) files.push("Semantic: " + semantic.file);
      if (masterWizard.file) files.push("Master wizard: " + masterWizard.file);
      if (masterCreate.file) files.push("Create master: " + masterCreate.file);
      if (nativePreview.file) files.push("Native: " + nativePreview.file);
      if (nativeState.file) files.push("Native state: " + nativeState.file);
      if (nativeReadiness.file) files.push("Native readiness: " + nativeReadiness.file);
      if (nativeDirectives.file) files.push("Native directives: " + nativeDirectives.file);
      if (nativeFixtures.file) files.push("Native fixtures: " + nativeFixtures.file);
      if (nativeDispatch.file) files.push("Native dispatch: " + nativeDispatch.file);
      if (voice.file) files.push("Voice: " + voice.file);
      if (voiceCommands.file) files.push("Voice commands: " + voiceCommands.file);
      if (homeless.file) files.push("Homeless: " + homeless.file);
      if (rename.file) files.push("Rename: " + rename.file);
      if (policyEditor.file) files.push("Policy editor: " + policyEditor.file);
      if (approvedPolicyPlan.file) files.push("Approved policy: " + approvedPolicyPlan.file);
      if (semanticPolicy.file) files.push("Semantic policy: " + semanticPolicy.file);
      if (semanticPolicyRender.file) files.push("Semantic policy YAML: " + semanticPolicyRender.file);
      if (yaml.file) files.push("YAML: " + yaml.file);
      if (yamlEditor.file) files.push("YAML editor: " + yamlEditor.file);
      if (yamlPlan.file) files.push("YAML plan: " + yamlPlan.file);
      if (yamlCleanupPlan.file) files.push("YAML cleanup: " + yamlCleanupPlan.file);
      if (semanticYamlPlan.file) files.push("Semantic YAML: " + semanticYamlPlan.file);
      if (approvedYamlPlan.file) files.push("Approved YAML: " + approvedYamlPlan.file);
      document.getElementById("insight-file").textContent = files.join(" | ");
    }

    function renderSyncSummary() {
      const counts = {
        needs: syncRowsForNeedsCount(),
        operations: state.syncRows.filter(row => row.hasOperation).length,
        haToAlexa: state.syncRows.filter(row => row.reportKey === "sync_rooms_from_ha_areas").length,
        alexaToHa: state.syncRows.filter(row => row.reportKey === "suggest_ha_areas_from_alexa").length,
        ok: state.syncRows.filter(row => row.status === "ok").length
      };
      const metrics = [
        ["Da guardare", counts.needs, counts.needs ? "warn" : "ok"],
        ["Operazioni", counts.operations, counts.operations ? "warn" : "ok"],
        ["Da Home Assistant ad Alexa", counts.haToAlexa, "ok"],
        ["Da Alexa a Home Assistant", counts.alexaToHa, "ok"],
        ["OK", counts.ok, "ok"]
      ];
      const wrap = document.getElementById("sync-summary");
      wrap.replaceChildren();
      for (const [label, value, cls] of metrics) {
        const item = document.createElement("div");
        item.className = "metric " + cls;
        const labelEl = document.createElement("div");
        labelEl.className = "label";
        labelEl.textContent = label;
        const valueEl = document.createElement("div");
        valueEl.className = "value";
        valueEl.textContent = value;
        item.append(labelEl, valueEl);
        wrap.appendChild(item);
      }
      const sync = state.data?.reports?.sync_rooms_from_ha_areas || {};
      const suggest = state.data?.reports?.suggest_ha_areas_from_alexa || {};
      const files = [];
      if (sync.file) files.push("HA->Alexa: " + sync.file);
      if (suggest.file) files.push("Alexa->HA: " + suggest.file);
      document.getElementById("sync-file").textContent = files.join(" | ");
    }

    function renderPlanSummary() {
      const rows = planRowsForCurrentView();
      const counts = {
        total: rows.length,
        safe_actions: rows.filter(row => row.bucket === "safe_actions").length,
        manual_review_actions: rows.filter(row => row.bucket === "manual_review_actions").length,
        blocked_actions: rows.filter(row => row.bucket === "blocked_actions").length,
        queued: rows.filter(row => state.selectedActions.has(row.id)).length
      };
      const metrics = [
        ["Totale", counts.total, counts.total ? "warn" : "ok"],
        ["Proposte automatiche", counts.safe_actions, "ok"],
        ["Da verificare", counts.manual_review_actions, counts.manual_review_actions ? "warn" : "ok"],
        ["Bloccate", counts.blocked_actions, counts.blocked_actions ? "bad" : "ok"],
        ["In coda", counts.queued, counts.queued ? "warn" : "ok"]
      ];
      const wrap = document.getElementById("plan-summary");
      wrap.replaceChildren();
      for (const [label, value, cls] of metrics) {
        const item = document.createElement("div");
        item.className = "metric " + cls;
        const labelEl = document.createElement("div");
        labelEl.className = "label";
        labelEl.textContent = label;
        const valueEl = document.createElement("div");
        valueEl.className = "value";
        valueEl.textContent = value;
        item.append(labelEl, valueEl);
        wrap.appendChild(item);
      }
      const room = state.data?.reports?.build_room_sync_plan || {};
      const membership = state.data?.reports?.build_room_membership_editor || {};
      const assignment = state.data?.reports?.build_room_assignment_editor || {};
      const policy = state.data?.reports?.audit_complex_devices || {};
      const policyEditor = state.data?.reports?.build_policy_editor || {};
      const homeless = state.data?.reports?.build_homeless_triage || {};
      const rename = state.data?.reports?.build_rename_advisor || {};
      const voiceCommands = state.data?.reports?.build_voice_command_report || {};
      const masterWizard = state.data?.reports?.build_master_feature_wizard || {};
      const masterCreate = state.data?.reports?.build_master_feature_create_plan || {};
      const yamlEditor = state.data?.reports?.build_yaml_editor || {};
      const yamlCleanup = state.data?.reports?.build_yaml_cleanup_plan || {};
      const semanticYaml = state.data?.reports?.build_semantic_yaml_plan || {};
      const approvedYaml = state.data?.reports?.build_approved_yaml_plan || {};
      const autofix = state.data?.reports?.build_autofix_plan || {};
      const files = [];
      if (room.file) files.push("Room: " + room.file);
      if (membership.file) files.push("Membership: " + membership.file);
      if (assignment.file) files.push("Assignment: " + assignment.file);
      if (policy.file) files.push("Policy: " + policy.file);
      if (policyEditor.file) files.push("Policy editor: " + policyEditor.file);
      if (homeless.file) files.push("Homeless: " + homeless.file);
      if (rename.file) files.push("Rename: " + rename.file);
      if (voiceCommands.file) files.push("Voice commands: " + voiceCommands.file);
      if (masterWizard.file) files.push("Master wizard: " + masterWizard.file);
      if (masterCreate.file) files.push("Create master: " + masterCreate.file);
      if (yamlEditor.file) files.push("YAML editor: " + yamlEditor.file);
      if (yamlCleanup.file) files.push("YAML cleanup: " + yamlCleanup.file);
      if (semanticYaml.file) files.push("Semantic YAML: " + semanticYaml.file);
      if (approvedYaml.file) files.push("Approved YAML: " + approvedYaml.file);
      if (autofix.file) files.push("Autofix: " + autofix.file);
      document.getElementById("plan-file").textContent = files.join(" | ");
    }

    function renderApplySummary() {
      const inventoryDiffs = applyReportSpecs.reduce((acc, [reportKey]) => {
        const counts = state.data?.reports?.[reportKey]?.data?.inventory_change?.diff?.counts || {};
        return acc + Object.values(counts).reduce((inner, value) => inner + (Number(value) || 0), 0);
      }, 0);
      const counts = {
        total: state.applyRows.length,
        dryRun: state.applyRows.filter(row => row.status === "DRY_RUN").length,
        executed: state.applyRows.filter(row => row.status === "EXECUTED").length,
        skipped: state.applyRows.filter(row => row.status === "SKIPPED").length,
        errors: state.applyRows.filter(row => row.status === "ERROR" || row.ok === "no").length,
        inventoryDiffs
      };
      const metrics = [
        ["Risultati", counts.total, counts.total ? "warn" : "ok"],
        ["Anteprima", counts.dryRun, counts.dryRun ? "warn" : "ok"],
        ["Applica", counts.executed, counts.executed ? "warn" : "ok"],
        ["Saltate", counts.skipped, counts.skipped ? "warn" : "ok"],
        ["Errori", counts.errors, counts.errors ? "bad" : "ok"],
        ["Diff inv.", counts.inventoryDiffs, counts.inventoryDiffs ? "warn" : "ok"]
      ];
      const wrap = document.getElementById("apply-summary");
      wrap.replaceChildren();
      for (const [label, value, cls] of metrics) {
        const item = document.createElement("div");
        item.className = "metric " + cls;
        const labelEl = document.createElement("div");
        labelEl.className = "label";
        labelEl.textContent = label;
        const valueEl = document.createElement("div");
        valueEl.className = "value";
        valueEl.textContent = value;
        item.append(labelEl, valueEl);
        wrap.appendChild(item);
      }
      const files = [];
      for (const [reportKey, reportName] of applyReportSpecs) {
        const report = state.data?.reports?.[reportKey] || {};
        if (report.file) files.push(reportName + ": " + report.file);
      }
      document.getElementById("apply-file").textContent = files.join(" | ");
      const hashes = [];
      for (const [reportKey, reportName] of applyReportSpecs) {
        const h = state.data?.reports?.[reportKey]?.data?.recommended_expected_source_hash;
        if (h) hashes.push(reportName + ": " + h);
      }
      const hashEl = document.getElementById("apply-source-hash");
      if (hashEl) {
        hashEl.textContent = hashes.length
          ? "Impronta per il servizio Home Assistant (expected_source_hash) · " + hashes.join("  |  ")
          : "";
      }
    }

    function renderHistorySummary() {
      const uniqueReports = new Set(state.historyRows.map(row => row.reportKey));
      const metrics = [
        ["Tipi di report", uniqueReports.size, uniqueReports.size ? "ok" : "warn"],
        ["Versioni caricate · fino a 8 per tipo", state.historyRows.length, state.historyRows.length ? "ok" : "warn"],
        ["Elenchi dispositivi", (state.data?.reports?.inventory?.history || []).length, "ok"],
        ["Comandi vocali", (state.data?.reports?.build_voice_ready_report?.history || []).length, "ok"],
        ["Prossime azioni", (state.data?.reports?.build_attention_report?.history || []).length, "ok"],
        ["Esposizione", (state.data?.reports?.audit_alexa_yaml?.history || []).length, "ok"]
      ];
      const wrap = document.getElementById("history-summary");
      wrap.replaceChildren();
      for (const [label, value, cls] of metrics) {
        const item = document.createElement("div");
        item.className = "metric " + cls;
        const labelEl = document.createElement("div");
        labelEl.className = "label";
        labelEl.textContent = label;
        const valueEl = document.createElement("div");
        valueEl.className = "value";
        valueEl.textContent = value;
        item.append(labelEl, valueEl);
        wrap.appendChild(item);
      }
    }

    function renderHistoryDiffControls() {
      const beforeSelect = document.getElementById("history-diff-before");
      const afterSelect = document.getElementById("history-diff-after");
      const before = beforeSelect.value;
      const after = afterSelect.value;
      beforeSelect.replaceChildren();
      afterSelect.replaceChildren();
      const versions = new Map(state.inventoryHistory.filter(item => item.path).map(item => [item.path, item]));
      const snapshots = [...versions.values()];
      for (const snapshot of snapshots) {
        beforeSelect.appendChild(inventorySnapshotOption(snapshot));
        afterSelect.appendChild(inventorySnapshotOption(snapshot));
      }
      if (snapshots.length >= 2) {
        const keep = before !== after && versions.has(before) && versions.has(after);
        afterSelect.value = keep ? after : snapshots[0].path;
        beforeSelect.value = keep ? before : snapshots[1].path;
      }
      const status = document.getElementById("history-diff-status");
      status.className = "status";
      status.textContent = snapshots.length >= 2 ? "" : "Servono due letture del catalogo. Aggiorna l’elenco da "
        + (workspace.enabled ? "Casa." : "Panoramica.");
      document.getElementById("history-diff-selected").disabled = snapshots.length < 2;
      beforeSelect.disabled = afterSelect.disabled = snapshots.length < 2;
    }

    function rollbackCandidates() {
      return state.historyRows.filter(row => ["apply_repair_plan", "apply_ha_area_suggestions"].includes(row.reportKey)
        && row.file && row.path && row.recoverable > 0);
    }

    let rollbackRequest = 0;
    function renderHistoryActions() {
      const last = overviewReport(state.data, "export_report");
      const artifact = document.getElementById("export-artifact");
      if (artifact) artifact.textContent = last.available && last.data?.artifact_name && !reportHasFailure(last)
        ? "Ultima esportazione · " + last.data.artifact_name : "";
      const select = document.getElementById("rollback-report");
      const preview = document.getElementById("rollback-preview");
      if (!select || !preview) return;
      const previous = select.value;
      const choices = rollbackCandidates();
      const empty = document.createElement("option");
      empty.value = "";
      empty.textContent = choices.length ? "Scegli un report" : "Nessun report con operazioni recuperabili";
      select.replaceChildren(empty);
      for (const row of choices) {
        const option = document.createElement("option");
        option.value = row.path;
        option.textContent = row.reportName + " · " + row.file + " · recuperabili " + row.recoverable;
        select.appendChild(option);
      }
      select.disabled = !choices.length;
      select.value = choices.some(row => row.path === previous) ? previous : "";
      if (previous && !select.value) {
        rollbackRequest++;
        document.getElementById("rollback-status").textContent = "";
      }
      preview.disabled = !select.value;
    }

    async function previewRollback() {
      const request = ++rollbackRequest;
      const status = document.getElementById("rollback-status");
      const select = document.getElementById("rollback-report");
      const path = select.value;
      const source = rollbackCandidates().find(row => row.path === path);
      if (!source) {
        status.textContent = "Scegli un report con operazioni recuperabili.";
        return;
      }
      status.textContent = "Controllo quali modifiche si possono annullare…";
      const current = () => request === rollbackRequest && select.value === path
        && rollbackCandidates().some(row => row.path === path && row.file === source.file);
      let result;
      try {
        result = await runAction("rollback_apply_report", {report_path: path});
      } catch (error) {
        if (current()) status.textContent = "Simulazione interrotta. Controlla il collegamento e riprova.";
        return;
      }
      if (!current()) return;
      const report = overviewReport(state.data, "rollback_apply_report");
      if (result.observed && (report.file !== result.report_file ||
          (result.report_revision && report.revision !== result.report_revision))) {
        status.textContent = "Il risultato è cambiato. Ripeti la simulazione per il report scelto.";
        return;
      }
      status.textContent = source.file + " · " + result.message;
      if (!result.observed) return;
      const rows = report.data?.results;
      for (const row of Array.isArray(rows) ? rows : []) {
        if (row?.status !== "DRY_RUN" || !row.service || row.service.startsWith("delete_")
            || row.errors?.length || row.error) continue;
        const data = row.data || {};
        const subject = data.entity_id || data.name || data.endpoint_id || data.group_name || data.group_id;
        const target = data.new_name || data.group_name || data.area_id;
        const details = [readableActionName(row.service) || row.service, subject, target].filter(Boolean).join(" · ");
        status.appendChild(guidedText("p", details));
      }
    }

    function inventorySnapshotOption(snapshot) {
      const option = document.createElement("option");
      option.value = snapshot.path;
      option.textContent = [snapshot.generatedAt, snapshot.file].filter(Boolean).join(" - ");
      return option;
    }

    function formatAge(value) {
      if (!value) return "";
      const date = new Date(value);
      if (Number.isNaN(date.getTime())) return "";
      const minutes = Math.round((Date.now() - date.getTime()) / 60000);
      if (minutes < 0) return "";
      if (minutes < 60) return minutes + " min fa";
      const hours = Math.round(minutes / 60);
      if (hours < 48) return hours + " ore fa";
      return Math.round(hours / 24) + " giorni fa";
    }

    function renderHistoryRows() {
      const body = document.getElementById("history-rows");
      body.replaceChildren();
      if (!state.historyRows.length) {
        const tr = document.createElement("tr");
        const td = document.createElement("td");
        td.colSpan = 4;
        td.className = "muted";
        td.textContent = "Non sono ancora disponibili report.";
        tr.appendChild(td);
        body.appendChild(tr);
        return;
      }
      const rows = state.historyRows;
      const size = 25;
      const page = Math.min(state.historyPage, Math.ceil(rows.length / size) - 1);
      const start = page * size;
      const visible = state.historyExpanded ? rows.slice(start, start + size) : rows.slice(0, RESOLVE_GROUP_LIMIT);
      for (const row of visible) {
        const tr = document.createElement("tr");
        const generated = [formatShortDate(row.generatedAt), formatAge(row.generatedAt)].filter(Boolean).join(" · ");
        const actionTd = historyActionCell(row);
        tr.append(
          cell(row.reportName),
          cell(generated),
          cell(formatCounts(row.counts, row.statusCounts)),
          actionTd
        );
        body.appendChild(tr);
        body.appendChild(techDetailsRow(actionTd, [
          ["File", row.file],
          ["Percorso", row.path],
          ["Report interno", row.reportKey]
        ], 4));
      }
      if (rows.length > RESOLVE_GROUP_LIMIT) {
        const tr = document.createElement("tr");
        tr.className = "plan-group-toggle";
        const td = document.createElement("td");
        td.colSpan = 4;
        const showPage = (expanded, index) => {
          state.historyExpanded = expanded;
          state.historyPage = index;
          renderHistoryRows();
          annotateTables();
          body.firstElementChild?.scrollIntoView?.({block:"start"});
        };
        const control = (label, expanded, index, disabled = false) => {
          const button = guidedText("button", label);
          button.type = "button";
          button.disabled = disabled;
          button.addEventListener("click", () => showPage(expanded, index));
          td.appendChild(button);
        };
        if (state.historyExpanded && rows.length > size) {
          control("Precedenti", true, page - 1, page === 0);
          const range = guidedText("span", " " + (start + 1) + "–" + (start + visible.length) + " di " + rows.length + " ");
          range.setAttribute("role", "status");
          td.appendChild(range);
          control("Successivi", true, page + 1, start + visible.length >= rows.length);
        }
        control(state.historyExpanded ? "Mostra meno" : rows.length > size
          ? "Sfoglia tutti (" + rows.length + ")" : "Mostra tutti (" + rows.length + ")", !state.historyExpanded, 0);
        tr.appendChild(td);
        body.appendChild(tr);
      }
    }

    function annotateTables() {
      document.querySelectorAll(".table-wrap table").forEach(table => {
        const headers = Array.from(table.querySelectorAll("thead th")).map(th => th.textContent.trim());
        table.querySelectorAll("tbody tr").forEach(row => {
          Array.from(row.children).forEach((cellEl, index) => {
            if (headers[index] && cellEl.colSpan === 1) cellEl.dataset.label = headers[index];
          });
        });
      });
    }

    function renderFilters() {
      const wrap = document.getElementById("filters");
      wrap.replaceChildren();
      for (const [key, label] of sections) {
        const button = document.createElement("button");
        const count = key === "all" ? state.rows.length : key === "problems" ? rowsForProblemsCount() : state.rows.filter(row => row.section === key).length;
        button.textContent = label + " (" + count + ")";
        if (state.filter === key) button.className = "primary";
        button.addEventListener("click", () => {
          state.filter = key;
          render();
        });
        wrap.appendChild(button);
      }
    }

    function renderInsightFilters() {
      const wrap = document.getElementById("insight-filters");
      const heading = document.getElementById("insight-filter-heading");
      const active = insightFilters.find(([key]) => key === state.insightFilter);
      if (heading) heading.textContent = "Filtra i risultati · " + (active?.[1] || "Selezione");
      wrap.replaceChildren();
      for (const [key, label] of insightFilters) {
        const button = document.createElement("button");
        const count = key === "all"
          ? state.insightRows.length
          : key === "needs_action"
            ? insightRowsForNeedsCount()
            : key === "voice_command_checks"
              ? state.insightRows.filter(row => row.category === "voice" && row.status === "voice_warning").length
              : state.insightRows.filter(row => row.category === key).length;
        button.textContent = label + " (" + count + ")";
        button.setAttribute("aria-pressed", String(state.insightFilter === key));
        if (state.insightFilter === key) button.className = "primary";
        button.addEventListener("click", () => {
          state.insightFilter = key;
          render();
          const menu = document.getElementById("insight-filter-menu");
          if (menu) menu.open = false;
          heading?.focus?.();
        });
        wrap.appendChild(button);
      }
    }

    function renderPlanFilters() {
      const wrap = document.getElementById("plan-filters");
      wrap.replaceChildren();
      const viewRows = planRowsForCurrentView();
      if (state.planFilter === "linked") {
        const linked = guidedText("span", "Proposte collegate (" + planRowsForFilter().length + "). Usa Tutto per togliere il filtro.", "muted");
        linked.title = (state.linkedFindingIds || []).join(", ");
        wrap.appendChild(linked);
      }
      for (const [key, label] of planFilters) {
        const button = document.createElement("button");
        const count = key === "all" ? viewRows.length : ["build_room_sync_plan", "build_room_membership_editor", "build_room_assignment_editor", "audit_complex_devices", "build_homeless_triage", "build_rename_advisor", "build_voice_command_report", "build_semantic_device_model", "build_master_feature_wizard", "build_master_feature_create_plan", "build_policy_editor", "build_alexa_yaml_plan", "build_yaml_editor", "build_yaml_cleanup_plan", "build_semantic_yaml_plan", "build_approved_yaml_plan", "build_autofix_plan"].includes(key) ? viewRows.filter(row => row.reportKey === key).length : viewRows.filter(row => row.bucket === key).length;
        if (["rooms", "yaml"].includes(state.view) && key !== "all" && count === 0) continue;
        button.textContent = label + " (" + count + ")";
        if (state.planFilter === key) button.className = "primary";
        button.addEventListener("click", () => {
          state.planFilter = key;
          render();
        });
        wrap.appendChild(button);
      }
    }

    function renderSyncFilters() {
      const wrap = document.getElementById("sync-filters");
      wrap.replaceChildren();
      for (const [key, label] of syncFilters) {
        const button = document.createElement("button");
        const count =
          key === "all" ? state.syncRows.length :
          key === "ha_to_alexa" ? state.syncRows.filter(row => row.reportKey === "sync_rooms_from_ha_areas").length :
          key === "alexa_to_ha" ? state.syncRows.filter(row => row.reportKey === "suggest_ha_areas_from_alexa").length :
          key === "planned" ? state.syncRows.filter(row => row.hasOperation).length :
          key === "ok" ? state.syncRows.filter(row => row.status === "ok").length :
          key === "skipped" ? state.syncRows.filter(row => row.status === "skipped").length :
          syncRowsForNeedsCount();
        button.textContent = label + " (" + count + ")";
        if (state.syncFilter === key) button.className = "primary";
        button.addEventListener("click", () => {
          state.syncFilter = key;
          render();
        });
        wrap.appendChild(button);
      }
    }

    function rowsForProblemsCount() {
      return state.rows.filter(row => !["meta_groups", "ignored_homeless_endpoints"].includes(row.section)).length;
    }

    function insightRowsForNeedsCount() {
      return state.insightRows.filter(row => !["preferred_voice_wrapper"].includes(row.status)).length;
    }

    function syncRowsForNeedsCount() {
      return state.syncRows.filter(row => !["ok", "skipped"].includes(row.status) || row.hasOperation).length;
    }

    function advancedVisibleRows(rows, key) {
      if (state.mode !== "avanzati" || rows.length <= RESOLVE_GROUP_LIMIT) return rows;
      return state.advExpanded[key] ? rows : rows.slice(0, RESOLVE_GROUP_LIMIT);
    }

    function appendAdvancedToggle(body, rows, key, colSpan, rerender) {
      if (state.mode !== "avanzati" || rows.length <= RESOLVE_GROUP_LIMIT) return;
      const tr = document.createElement("tr");
      tr.className = "plan-group-toggle";
      const td = document.createElement("td");
      td.colSpan = colSpan;
      const button = document.createElement("button");
      button.type = "button";
      button.textContent = state.advExpanded[key] ? "Mostra meno" : "Mostra tutti (" + rows.length + ")";
      button.addEventListener("click", () => {
        state.advExpanded[key] = !state.advExpanded[key];
        rerender();
        annotateTables();
      });
      td.appendChild(button);
      tr.appendChild(td);
      body.appendChild(tr);
    }

    function renderRows() {
      const body = document.getElementById("rows");
      body.replaceChildren();
      const rows = rowsForFilter();
      if (!rows.length) {
        const tr = document.createElement("tr");
        const td = document.createElement("td");
        td.colSpan = 8;
        td.className = "muted";
        td.textContent = "Nessuna riga";
        tr.appendChild(td);
        body.appendChild(tr);
        return;
      }
      advancedVisibleRows(rows, "audit").forEach((row, index) => {
        const tr = document.createElement("tr");
        tr.append(
          cell(sectionNames[row.section] || row.section),
          tagCell(row.status),
          cell(row.room),
          cell(row.name),
          codeCell(row.entity),
          cell(row.manufacturer),
          cell(readableReason(row.reason)),
          actionCell(row, index)
        );
        body.appendChild(tr);
      });
      appendAdvancedToggle(body, rows, "audit", 8, renderRows);
    }

    function renderInsightRows() {
      const body = document.getElementById("insight-rows");
      body.replaceChildren();
      const rows = insightRowsForFilter();
      if (!rows.length) {
        const tr = document.createElement("tr");
        const td = document.createElement("td");
        td.colSpan = 6;
        td.className = "muted";
        td.textContent = "Nessuna riga";
        tr.appendChild(td);
        body.appendChild(tr);
        return;
      }
      advancedVisibleRows(rows, "insights").forEach(row => {
        const tr = document.createElement("tr");
        tr.append(
          cell(row.area),
          tagCell(row.status),
          cell(row.name),
          codeCell(row.entity),
          cell(row.manufacturer),
          cell(row.detail)
        );
        body.appendChild(tr);
      });
      appendAdvancedToggle(body, rows, "insights", 6, renderInsightRows);
    }

    function renderSyncRows() {
      const body = document.getElementById("sync-rows");
      body.replaceChildren();
      const rows = syncRowsForFilter();
      if (!rows.length) {
        const tr = document.createElement("tr");
        const td = document.createElement("td");
        td.colSpan = 7;
        td.className = "muted";
        td.textContent = "Nessuna riga";
        tr.appendChild(td);
        body.appendChild(tr);
        return;
      }
      advancedVisibleRows(rows, "sync").forEach(row => {
        const tr = document.createElement("tr");
        tr.append(
          cell(row.direction),
          tagCell(row.status),
          cell(row.name),
          codeCell(row.entity),
          cell(row.room),
          cell(row.current),
          cell(row.detail)
        );
        body.appendChild(tr);
      });
      appendAdvancedToggle(body, rows, "sync", 7, renderSyncRows);
    }

    function renderPlanRows() {
      const body = document.getElementById("plan-rows");
      body.replaceChildren();
      const rows = planRowsForFilter();
      const groups = groupedPlanRows(rows);
      refreshQueueSelectionControls(groups);
      if (!rows.length) {
        const tr = document.createElement("tr");
        const td = document.createElement("td");
        td.colSpan = 8;
        td.className = "muted";
        td.textContent = state.planFilter === "linked" ? "Le proposte collegate non sono più presenti nei piani disponibili. Aggiorna l'analisi." : "Non risultano azioni in questa sezione.";
        tr.appendChild(td);
        body.appendChild(tr);
        return;
      }
      for (const {def, groupRows, expanded, visible} of groups) {
        const headTr = document.createElement("tr");
        headTr.className = "plan-group-heading";
        const headTd = document.createElement("td");
        headTd.colSpan = 8;
        headTd.textContent = def.title + " — " + groupRows.length + (groupRows.length === 1 ? " azione" : " azioni");
        headTr.appendChild(headTd);
        body.appendChild(headTr);
        visible.forEach(row => appendPlanRow(body, row));
        if (groupRows.length > RESOLVE_GROUP_LIMIT) {
          const moreTr = document.createElement("tr");
          moreTr.className = "plan-group-toggle";
          const moreTd = document.createElement("td");
          moreTd.colSpan = 8;
          const button = document.createElement("button");
          button.textContent = expanded ? "Mostra meno" : "Mostra tutti (" + groupRows.length + ")";
          button.addEventListener("click", () => {
            state.planGroupExpanded[def.key] = !expanded;
            renderPlanRows();
          });
          moreTd.appendChild(button);
          moreTr.appendChild(moreTd);
          body.appendChild(moreTr);
        }
      }
    }

    function groupedPlanRows(rows) {
      const grouped = {voice: [], rooms: [], exposure: [], advanced: []};
      rows.forEach(row => grouped[resolveGroupForPlanRow(row)].push(row));
      return resolveGroupDefs.filter(def => grouped[def.key].length).map(def => {
        const groupRows = grouped[def.key];
        const expanded = Boolean(state.planGroupExpanded[def.key]);
        const visible = expanded ? groupRows : groupRows.slice(0, RESOLVE_GROUP_LIMIT);
        return {def, groupRows, expanded, visible};
      });
    }

    function queueSelectionLocked() {
      return !!(queueBusy || state.heldSelections?.length
        || Array.from(state.selectedActions.values()).some(a => a.deviceChange));
    }

    function selectablePlanRows(groups, all) {
      return groups.flatMap(group => all ? group.groupRows : group.visible)
        .filter(row => row.queueable && !row.raw?.device_change);
    }

    function refreshQueueSelectionControls(groups) {
      if (typeof document === "undefined") return;
      const button = document.getElementById("queue-select-visible");
      const filtered = document.getElementById("queue-select-filtered");
      if (!button || !filtered) return;
      groups ??= groupedPlanRows(planRowsForFilter());
      const shown = selectablePlanRows(groups, false).length;
      const total = selectablePlanRows(groups, true).length;
      const locked = queueSelectionLocked();
      button.textContent = !shown ? "Nessuna proposta selezionabile"
        : shown === 1 ? "Seleziona la proposta mostrata" : "Seleziona le " + shown + " mostrate";
      button.disabled = locked || !shown;
      filtered.hidden = button.hidden || total <= shown;
      filtered.textContent = "Seleziona tutte le " + total + " filtrate";
      filtered.disabled = locked;
      for (const input of document.querySelectorAll?.("#plan-rows input[type=checkbox]") || []) {
        input.disabled = locked;
      }
    }

    function selectPlanRows(all) {
      if (queueSelectionLocked()) return;
      const rows = selectablePlanRows(groupedPlanRows(planRowsForFilter()), all);
      const current = currentQueueRows();
      const entries = rows.map(queuePayload);
      if (!entries.length || entries.some(entry =>
          JSON.stringify(current.get(entry.selection)) !== JSON.stringify(entry))) {
        setStatus("Una proposta non è più valida o è ambigua. Rivedi il piano prima di selezionare.", "bad");
        return;
      }
      document.getElementById("queue-confirm").value = "";
      for (const entry of entries) state.selectedActions.set(entry.id, entry);
      persistQueueState();
      render();
    }

    function appendPlanRow(body, row) {
      const tr = document.createElement("tr");
      const techPairs = resolveTech([
        ["ID proposta", row.id],
        ["ID rilievi", state.planFilter === "linked" ? (state.linkedFindingIds || []).join(", ") : ""],
        ["Servizio", row.service],
        ["Servizio eseguito", row.runService !== row.service ? row.runService : ""],
        ["Piano", row.reportKey],
        ["Categoria interna", row.bucket],
        ["Entità", row.entity],
        ["Report", row.reportPath],
        ["Rischio interno", row.risk],
        ["Motivo interno", row.reason]
      ]);
      const actionTd = planActionCell(row);
      tr.append(
        queueCell(row),
        cell(row.planName),
        cell(readableActionName(row.service) || "Operazione tecnica (vedi dettagli)"),
        cell(readableAffectedObject(row)),
        riskBadgeCell(readableRisk(row)),
        tagCell(bucketNames[row.bucket] || row.bucket),
        cell(["delete_endpoint", "delete_group"].includes(row.service) ? guidedActionEffect(row) : readableReason(row.reason)),
        actionTd
      );
      body.appendChild(tr);
      body.appendChild(techDetailsRow(actionTd, techPairs, 8));
    }

    function riskBadgeCell(risk) {
      const td = document.createElement("td");
      const span = document.createElement("span");
      span.className = "risk-badge " + risk.cls;
      span.textContent = risk.label;
      td.appendChild(span);
      return td;
    }

    function techDetailsRow(actionTd, pairs, colSpan) {
      const techTr = document.createElement("tr");
      techTr.className = "tech-row hidden";
      const techTd = document.createElement("td");
      techTd.colSpan = colSpan;
      techTd.appendChild(techDetailsList(pairs));
      techTr.appendChild(techTd);
      const toggle = document.createElement("button");
      toggle.className = "tech-toggle";
      toggle.textContent = "Dettagli tecnici";
      toggle.addEventListener("click", () => techTr.classList.toggle("hidden"));
      actionTd.appendChild(toggle);
      return techTr;
    }

    function renderApplyRows() {
      const body = document.getElementById("apply-rows");
      body.replaceChildren();
      if (!state.applyRows.length) {
        const tr = document.createElement("tr");
        const td = document.createElement("td");
        td.colSpan = 7;
        td.className = "muted";
        td.textContent = "Nessuna modifica o prova di ripristino da mostrare.";
        tr.appendChild(td);
        body.appendChild(tr);
        return;
      }
      advancedVisibleRows(state.applyRows, "apply").forEach(row => {
        const tr = document.createElement("tr");
        const techPairs = resolveTech([
          ["Servizio", row.service],
          ["Report interno", row.reportKey],
          ["Stato interno", row.status],
          ["Entità", row.entity],
          ["Motivo interno", row.reason]
        ]);
        const actionTd = document.createElement("td");
        tr.append(
          cell(row.reportName),
          tagCell(row.status),
          cell(readableActionName(row.service) || "Operazione tecnica (vedi dettagli)"),
          cell(readableAffectedObject(row)),
          cell(readableReason(row.reason)),
          tagCell(row.ok),
          actionTd
        );
        body.appendChild(tr);
        body.appendChild(techDetailsRow(actionTd, techPairs, 7));
      });
      appendAdvancedToggle(body, state.applyRows, "apply", 7, renderApplyRows);
    }

    function queueCell(row) {
      const td = document.createElement("td");
      td.className = "checkbox-cell";
      if (!row.queueable || row.raw?.device_change) {
        td.textContent = "";
        return td;
      }
      const input = document.createElement("input");
      input.type = "checkbox";
      input.checked = state.selectedActions.has(row.id);
      input.disabled = queueSelectionLocked();
      input.setAttribute("aria-label", "In coda · " + readableAffectedObject(row));
      input.addEventListener("change", () => {
        if (queueSelectionLocked()) {
          input.checked = state.selectedActions.has(row.id);
          return;
        }
        document.getElementById("queue-confirm").value = "";
        if (input.checked) {
          state.selectedActions.set(row.id, queuePayload(row));
        } else {
          state.selectedActions.delete(row.id);
        }
        persistQueueState();
        renderActionQueue();
        renderPlanSummary();
        renderGuidedWorklist();
      });
      td.appendChild(input);
      return td;
    }

    function proposalBlocked(bucket, action) {
      return bucket === "blocked_actions" || !!action.blocked || !!action.blocked_reason
        || action.risk_level === "blocked" || action.execute_allowed === false
        || ["blocked", "disabled", "revoked"].includes(String(action.status || "").toLowerCase());
    }

    function queuePayload(row) {
      const report = overviewReport(state.data, row.reportKey);
      const planKey = {report_key: row.reportKey, file: report.file, revision: report.revision};
      return {
        planKey,
        ...(row.raw?.device_change ? {deviceChange:row.raw.device_change} : {}),
        selection: [row.reportKey, report.revision, row.bucket, row.actionIndex].join(":"),
        id: row.id,
        plan: row.planName,
        bucket: row.bucket,
        service: row.runService || row.service,
        action_service: row.service,
        target: row.target,
        entity: row.entity,
        executeAllowed: row.executeAllowed,
        stale: false,
        data: row.data || {}
      };
    }

    function approvalStateFromActions(actions) {
      const yamlActions = actions.filter(action =>
        action.service === "apply_alexa_yaml_plan" &&
        Array.isArray(action.data?.actions) &&
        action.data.actions.length
      );
      const policyActions = actions.filter(action =>
        action.service === "build_approved_policy_plan" &&
        Array.isArray(action.data?.entries) &&
        action.data.entries.length
      );
      const reportPaths = Array.from(new Set(yamlActions.map(action => action.data?.report_path || "").filter(Boolean)));
      const policyReportPaths = Array.from(new Set(policyActions.map(action => action.data?.report_path || "").filter(Boolean)));
      const stale = actions.filter(action => action.stale);
      const nonYaml = actions.filter(action => !yamlActions.includes(action));
      const nonPolicy = actions.filter(action => !policyActions.includes(action));
      const bucketCounts = yamlActions.reduce((acc, action) => {
        acc[action.bucket] = (acc[action.bucket] || 0) + 1;
        return acc;
      }, {});
      const serviceCounts = yamlActions.reduce((acc, action) => {
        const actionService = action.action_service || (action.data?.actions || [])[0]?.service || "";
        acc[actionService] = (acc[actionService] || 0) + 1;
        return acc;
      }, {});
      const ready = yamlActions.length > 0 && reportPaths.length === 1 && stale.length === 0;
      const policyReady = policyActions.length > 0 && policyReportPaths.length === 1 && stale.length === 0;
      return {actions, yamlActions, policyActions, reportPaths, policyReportPaths, stale, nonYaml, nonPolicy, bucketCounts, serviceCounts, ready, policyReady};
    }

    function approvalItem(label, value, cls = "") {
      const item = document.createElement("div");
      item.className = "approval-item " + cls;
      const labelEl = document.createElement("div");
      labelEl.className = "label";
      labelEl.textContent = label;
      const valueEl = document.createElement("div");
      valueEl.className = "value";
      valueEl.textContent = value;
      item.append(labelEl, valueEl);
      return item;
    }

    function renderApprovalWizard(approval) {
      const wrap = document.getElementById("queue-approval-wizard");
      wrap.replaceChildren();
      if (!approval.yamlActions.length && !approval.policyActions.length) {
        wrap.classList.add("hidden");
        return;
      }
      wrap.classList.remove("hidden");
      const reportLabel = approval.reportPaths.length === 1
        ? approval.reportPaths[0].split("/").pop()
        : approval.reportPaths.length ? approval.reportPaths.length + " report" : "nessuno";
      const policyReportLabel = approval.policyReportPaths.length === 1
        ? approval.policyReportPaths[0].split("/").pop()
        : approval.policyReportPaths.length ? approval.policyReportPaths.length + " report" : "nessuno";
      const bucketLabel = Object.entries(approval.bucketCounts)
        .map(([key, value]) => bucketNames[key] + ":" + value)
        .join(" ");
      const serviceLabel = Object.entries(approval.serviceCounts)
        .map(([key, value]) => key.replace("yaml_", "") + ":" + value)
        .join(" ");
      wrap.append(
        approvalItem("Modifiche ai dispositivi esposti", String(approval.yamlActions.length), approval.yamlActions.length ? "ok" : ""),
        approvalItem("Report sorgente", reportLabel, approval.yamlActions.length ? (approval.reportPaths.length === 1 ? "ok" : "bad") : ""),
        approvalItem("Modifiche alle regole", String(approval.policyActions.length), approval.policyActions.length ? "ok" : ""),
        approvalItem("Report delle regole", policyReportLabel, approval.policyActions.length ? (approval.policyReportPaths.length === 1 ? "ok" : "bad") : ""),
        approvalItem("Tipo di proposta", bucketLabel || "-", "warn"),
        approvalItem("Servizi YAML", serviceLabel || "-", "warn"),
        approvalItem("Fuori dal piano di esposizione", String(approval.nonYaml.length), approval.nonYaml.length ? "warn" : "ok"),
        approvalItem("Fuori dal piano delle regole", String(approval.nonPolicy.length), approval.nonPolicy.length ? "warn" : "ok"),
        approvalItem("Proposte scadute", String(approval.stale.length), approval.stale.length ? "bad" : "ok")
      );
    }

    function yamlActionEffect(service) {
      const effects = {
        yaml_add_entity_config: "aggiunge metadata entity_config",
        yaml_add_exclude_entity: "aggiunge a filter.exclude_entities",
        yaml_add_include_entity: "aggiunge a filter.include_entities",
        yaml_remove_entity_config: "rimuove metadata entity_config",
        yaml_remove_include_entity: "rimuove da filter.include_entities"
      };
      return effects[service] || "azione YAML";
    }

    function renderApprovalDetails(approval) {
      const wrap = document.getElementById("queue-approval-details");
      wrap.replaceChildren();
      if (!approval.yamlActions.length && !approval.policyActions.length) {
        wrap.classList.add("hidden");
        return;
      }
      wrap.classList.remove("hidden");
      const table = document.createElement("table");
      table.className = "approval-detail-table";
      const thead = document.createElement("thead");
      const head = document.createElement("tr");
      ["Bucket", "Azione", "Entità", "Motivo", "Effetto"].forEach(label => {
        const th = document.createElement("th");
        th.textContent = label;
        head.appendChild(th);
      });
      thead.appendChild(head);
      const tbody = document.createElement("tbody");
      approval.yamlActions.forEach(action => {
        const rawAction = (action.data?.actions || [])[0] || {};
        const rawData = rawAction.data || {};
        const tr = document.createElement("tr");
        tr.append(
          tagCell(bucketNames[action.bucket] || action.bucket),
          codeCell(rawAction.service || action.action_service || ""),
          codeCell(rawData.entity_id || action.entity || ""),
          cell(rawAction.review_reason || rawAction.reason || action.target || ""),
          cell(yamlActionEffect(rawAction.service || action.action_service || ""))
        );
        tbody.appendChild(tr);
      });
      approval.policyActions.forEach(action => {
        const rawEntry = (action.data?.entries || [])[0] || {};
        const tr = document.createElement("tr");
        tr.append(
          tagCell(bucketNames[action.bucket] || action.bucket),
          codeCell(action.action_service || "policy_add_ignore_entry"),
          codeCell(rawEntry.value || action.entity || ""),
          cell(rawEntry.reason || action.target || ""),
          cell("aggiunge " + (rawEntry.canonical_key || rawEntry.key || "entry") + " in ignore.yaml")
        );
        tbody.appendChild(tr);
      });
      table.append(thead, tbody);
      wrap.appendChild(table);
    }

function groupNameKey(name) {
      return String(name || "").normalize("NFKC").toLowerCase().trim().replace(/\s+/g, " ");
    }

    function usableGroupInventory(report) {
      const groups = report?.data?.groups;
      return report?.groups_complete === true && reportFreshness(report).kind === "fresh" && !reportHasFailure(report)
        && Array.isArray(groups) && groups.length === report.counts?.groups
        && groups.every(g => g?.group_id_masked && groupNameKey(g.name))
        && new Set(groups.map(g => g.group_id_masked)).size === groups.length;
    }

    // Operator proposals use the same report revision and preview as the plan table.
    const deviceField = name => document.getElementById("device-" + name);
    const deviceErrors = {
      ha_session_expired: "Accedi di nuovo a Home Assistant con un account amministratore. Controlla l’elenco prima di riprovare.",
      alexa_session_expired: "Ricollega Amazon in ASM e aggiorna l’elenco prima di riprovare.",
      write_in_progress: "Un’altra modifica è in corso. Attendi, poi aggiorna l’elenco e ripeti l’anteprima.",
      action_unverified: "Esito non verificato. Aggiorna l’elenco prima di riprovare.",
      device_change_invalid: "Controlla il nome e le stanze selezionate.",
      device_inventory_incomplete: "Elenco incompleto o scaduto. Premi Aggiorna elenco prima di procedere.",
      device_selection_changed: "Selezione cambiata o ambigua. Aggiorna l’elenco e scegli di nuovo.",
      device_name_collision: "Nome già in uso. Scegli un nome diverso da quelli dei dispositivi e delle stanze.",
      device_membership_changed: "Le stanze del dispositivo sono cambiate. Aggiorna l’elenco prima di riprovare.",
      device_destination_unverified: "Nuova stanza non confermata. Controlla entrambe le stanze prima di riprovare."
    };

    // The full inventory is shared by the device browser, editors and queue verification.
    const inventorySections = ["endpoints", "groups", "members"];
    const DEVICE_PAGE_SIZE = 50;
    const editorPages = new WeakMap();
    const editorIndexes = new WeakMap();

    function needsInventoryPages(report) {
      return inventorySections.some(k => report.counts?.[k] > report.max_panel_rows);
    }

    function editorInventoryReport() {
      const report = overviewReport(state.data, "inventory");
      if (!needsInventoryPages(report)) return report;
      const full = editorPages.get(report)?.data;
      // Even if only memberships were clipped, never authorize from a partial snapshot.
      return full ? {...report, data:full} : {...report, groups_complete:false, endpoints_complete:false};
    }

    function validInventoryLists(data) {
      const mask = value => typeof value === "string" && /^sha1:[0-9a-f]{12}$/.test(value);
      const devices = new Set(), rooms = new Map();
      for (const e of data.endpoints) {
        if (!mask(e?.endpoint_id_masked) || devices.has(e.endpoint_id_masked)) return false;
        devices.add(e.endpoint_id_masked);
      }
      for (const g of data.groups) {
        if (!mask(g?.group_id_masked) || rooms.has(g.group_id_masked) || !groupNameKey(g.name)) return false;
        rooms.set(g.group_id_masked, new Set());
      }
      for (const m of data.members) {
        const members = rooms.get(m?.group_id_masked);
        if (!members || !mask(m.member_id_masked) || members.has(m.member_id_masked)) return false;
        members.add(m.member_id_masked);
      }
      return data.groups.every(g => g.member_count === rooms.get(g.group_id_masked).size);
    }

    async function readInventoryPages(report) {
      const {file, revision, counts, max_panel_rows:width} = report;
      const data = {endpoints:[], groups:[], members:[]};
      if (!file || !/^[0-9a-f]{64}$/.test(revision) || width !== 250 ||
          !inventorySections.every(k => Number.isSafeInteger(counts?.[k]) && counts[k] >= 0)) return null;
      const total = Math.max(...inventorySections.map(k => counts[k]));
      for (let offset = 0; offset < total; offset += width) {
        if (overviewReport(state.data, "inventory") !== report) return null;
        const page = offset / width;
        const response = await authFetch("/api/alexa_surface_manager/panel-data?inventory_page=" + page
          + "&revision=" + encodeURIComponent(revision) + "&file=" + encodeURIComponent(file));
        if (!response.ok) return null;
        const chunk = await readJson(response);
        if (chunk?.file !== file || chunk.revision !== revision || chunk.page !== page || chunk.page_size !== width) return null;
        for (const k of inventorySections) {
          const rows = chunk.data?.[k];
          if (chunk.counts?.[k] !== counts[k] || !Array.isArray(rows)
              || rows.length !== Math.max(0, Math.min(width, counts[k] - offset))) return null;
          data[k].push(...rows);
        }
      }
      return validInventoryLists(data) && reportFreshness(report).kind === "fresh" ? data : null;
    }

    function ensureInventoryPages(previous) {
      const report = overviewReport(state.data, "inventory");
      if (!needsInventoryPages(report) || !report.groups_complete || !report.endpoints_complete
          || reportFreshness(report).kind !== "fresh" || reportHasFailure(report)) return;
      if (editorPages.has(report)) return editorPages.get(report).pending;
      // After a new server read the same Alexa snapshot can have different HA metadata.
      const saved = state.data?.setup ? null : editorPages.get(previous);
      if (saved?.data && previous.file === report.file && previous.revision === report.revision &&
          inventorySections.every(k => previous.counts[k] === report.counts?.[k])) {
        editorPages.set(report, saved);
        return;
      }
      const entry = {};
      editorPages.set(report, entry);
      entry.pending = readInventoryPages(report).catch(() => null).then(data => {
        entry.data = data;
        entry.pending = null;
      });
      return entry.pending;
    }

    function requestEditorInventory() {
      state.catalogRequested = true;
      ensureInventoryPages()?.then(() => {
        renderDeviceEditor();
        renderGroupRename();
        if (state.view === "rooms") renderRoomStudio();
      });
    }

    function inventoryMessage() {
      const entry = editorPages.get(overviewReport(state.data, "inventory"));
      if (entry?.pending) return "Carico tutte le pagine dell’elenco…";
      return entry && !entry.data ? "L’elenco è cambiato o è incompleto. Aggiornalo prima di procedere." : "";
    }

    function searchKey(text) {
      return groupNameKey(text).normalize("NFKD").replace(/\p{M}/gu, "").replace(/[._\s-]+/g, " ").trim();
    }

    function matchesSearch(text, query) {
      return query.split(" ").every(word => text.includes(word));
    }

    function countNames(rows) {
      const counts = new Map();
      for (const row of rows) {
        const key = groupNameKey(row.name);
        counts.set(key, (counts.get(key) || 0) + 1);
      }
      return counts;
    }

    // Human names can coincide even when the exact write selector is unique.
    // Count each alias once per device, including selectors without either qualifier.
    function indexDevices(endpoints, assignments) {
      const names = new Map(), selectors = new Map();
      const selector = (name, manufacturer, entity) => JSON.stringify([name, manufacturer || "", entity || ""]);
      const aliases = e => [e.name, e.endpoint_name, e.legacy_name].filter(Boolean);
      for (const e of endpoints) {
        for (const key of new Set(aliases(e).map(groupNameKey))) names.set(key, (names.get(key) || 0) + 1);
        for (const name of new Set(aliases(e))) {
          for (const maker of new Set(["",e.manufacturer || ""])) {
            for (const id of new Set(["",e.entity_id || ""])) {
              const key = selector(name, maker, id);
              selectors.set(key, (selectors.get(key) || 0) + 1);
            }
          }
        }
      }
      return endpoints.filter(e => groupNameKey(e.name)).map(e => {
        const rooms = Array.from(assignments.get(e.endpoint_id_masked), g => g.name).join(", ");
        const sharedName = aliases(e).find(n => names.get(groupNameKey(n)) > 1);
        const duplicate = !!sharedName;
        const sharedAlias = duplicate && groupNameKey(sharedName) !== groupNameKey(e.name) ? sharedName : "";
        const ambiguous = selectors.get(selector(e.name, e.manufacturer, e.entity_id)) !== 1;
        const details = [e.entity_id, e.manufacturer, rooms || "senza stanza"].filter(Boolean);
        const label = duplicate ? [e.name, sharedAlias && "alias " + sharedAlias, ...details,
          ambiguous ? "selezione ambigua" : ""].filter(Boolean).join(" · ") : e.name;
        return {...e, label, duplicate, ambiguous, sharedAlias, search:searchKey([...aliases(e), ...details, e.ha?.name, e.ha?.area, e.ha?.desired_room, e.ha?.domain, typeof homeTypes === "function" ? homeTypes(e) : ""].join(" "))};
      });
    }

    function filterDevices(devices, text, duplicates) {
      const raw = groupNameKey(text), query = searchKey(text);
      const exactId = raw.includes(".") && devices.some(e => groupNameKey(e.entity_id) === raw);
      return devices.filter(e => (!duplicates || e.duplicate) &&
        (exactId ? groupNameKey(e.entity_id) === raw : matchesSearch(e.search,query)));
    }

    function deviceInventory() {
      const report = editorInventoryReport();
      if (!usableGroupInventory(report) || report.endpoints_complete !== true || !report.revision) return null;
      const cached = editorIndexes.get(report.data);
      if (cached?.revision === report.revision) return cached;
      const {endpoints, groups, members} = report.data;
      if (!Array.isArray(endpoints) || !Array.isArray(members) || endpoints.length !== report.counts.endpoints
          || members.length !== report.counts.members || !validInventoryLists(report.data)) return null;
      const byName = (a,b) => String(a.name).localeCompare(String(b.name), "it", {numeric:true});
      const rooms = new Map(groups.map(g => [g.group_id_masked, g]));
      const assignments = new Map(endpoints.map(e => [e.endpoint_id_masked, new Set()]));
      for (const m of members) {
        const room = rooms.get(m.group_id_masked);
        if (!room) return null;
        assignments.get(m.member_id_masked)?.add(room);
      }
      const index = {revision:report.revision, devices:indexDevices(endpoints, assignments).sort(byName),
        rooms:[...rooms.values()].sort(byName), roomCounts:countNames(groups), assignments};
      editorIndexes.set(report.data, index);
      return index;
    }

    function describeDeviceChange(change) {
      const name = change.endpoint.name;
      switch (change.operation) {
        case "rename": return "Rinomina su Alexa · " + name + " → " + change.new_name;
        case "add": return "Aggiungi " + name + " a " + change.destination.name + ". Le altre stanze restano invariate.";
        case "move": return "Sposta " + name + " · " + change.source.name + " → " + change.destination.name
          + "\nASM verifica la nuova stanza prima di rimuovere il dispositivo da quella di partenza.";
        case "remove": return "Rimuovi " + name + " da " + change.source.name + ". Il dispositivo resta su Alexa.";
      }
    }

    function deviceHint(text, bad = false) {
      const hint = deviceField("hint");
      hint.textContent = text;
      hint.className = bad ? "status bad" : "muted";
    }

    // Keep saved lists browsable after restart or an account switch, but require
    // a reading from the current session before starting either editor proposal.
    const historicalInventory = () => state.data?.setup?.inventory_current === false;

    function deviceProposal(inv) {
      if (historicalInventory()) return null;
      const select = deviceField("endpoint");
      const endpoint = inv?.devices.find(e => e.endpoint_id_masked === select.value);
      if (!endpoint || endpoint.ambiguous || select.dataset.revision !== inv.revision) return null;
      const operation = deviceField("operation").value;
      const change = {operation, endpoint:{name:endpoint.name, endpoint_id_masked:endpoint.endpoint_id_masked}};
      if (operation === "rename") {
        const name = deviceField("name").value;
        const key = groupNameKey(name);
        if (!key || name.trim() !== name || /[\u0000-\u001f\u007f]/.test(name)) {
          deviceHint("Scrivi il nuovo nome senza spazi iniziali o finali.");
          return null;
        }
        if (inv.rooms.some(g => groupNameKey(g.name) === key)
            || inv.devices.some(e => groupNameKey(e.name) === key || (e !== endpoint &&
              [e.legacy_name, e.endpoint_name].some(alias => groupNameKey(alias) === key)))) {
          deviceHint(deviceErrors.device_name_collision, true);
          return null;
        }
        change.new_name = name;
      } else {
        for (const key of ["source","destination"]) {
          if (key === "source" ? operation === "add" : operation === "remove") continue;
          const room = inv.rooms.find(g => g.group_id_masked === deviceField(key).value);
          if (!room || inv.roomCounts.get(groupNameKey(room.name)) !== 1 || inv.assignments.get(select.value).has(room) !== (key === "source")) {
            deviceHint(key === "source" ? "Scegli da quale stanza rimuovere il dispositivo." : "Scegli la stanza di destinazione.");
            return null;
          }
          change[key] = {name:room.name, group_id_masked:room.group_id_masked};
        }
      }
      return change;
    }

    function renderDeviceEditor() {
      const editor = deviceField("editor");
      if (!editor || editor.hidden !== false) return;
      const inv = deviceInventory();
      const search = deviceField("search"), select = deviceField("endpoint"), op = deviceField("operation");
      const historical = historicalInventory();
      const blocked = state.deviceBusy || queueBusy || !!state.selectedActions.size;
      const query = groupNameKey(search.value), duplicates = deviceField("duplicates");
      const revision = inv?.revision || "";
      const changed = select.dataset.revision !== revision;
      const filter = JSON.stringify([query, duplicates.checked]);
      if (changed || select.dataset.search !== filter) state.devicePage = 0;
      const devices = inv?.devices || [];
      const results = filterDevices(devices, query, duplicates.checked);
      const size = DEVICE_PAGE_SIZE;
      const page = Math.max(0, Math.min(state.devicePage || 0, Math.ceil(results.length / size) - 1));
      const start = page * size, end = Math.min(results.length, start + size);
      state.devicePage = page;
      duplicates.disabled = !!blocked || !inv;
      deviceField("duplicate-count").textContent = inv ? "(" + devices.filter(e => e.duplicate).length + ")" : "";
      deviceField("count").textContent = !inv ? "" : results.length
        ? (start + 1) + "–" + end + " di " + results.length + (results.length === 1 ? " dispositivo" : " dispositivi")
        : "Nessun risultato";
      deviceField("pager").hidden = results.length <= size;
      deviceField("prev").disabled = !!blocked || !start;
      deviceField("next").disabled = !!blocked || end === results.length;
      const visible = results.slice(start,end);
      if (changed || select.dataset.search !== filter || select.dataset.page !== String(page)) {
        const current = changed ? "" : select.value;
        Object.assign(select.dataset, {revision, search:filter, page:String(page)});
        select.replaceChildren(new Option("Scegli un dispositivo", ""));
        for (const e of visible) {
          const option = new Option(e.label, e.endpoint_id_masked);
          option.disabled = e.ambiguous;
          select.add(option);
          if (option.value === current && !option.disabled) select.value = current;
        }
      }
      const endpoint = visible.find(e => !e.ambiguous && e.endpoint_id_masked === select.value);
      if (!endpoint) {
        deviceField("pickers").hidden = false;
        deviceField("find").hidden = true;
      }
      const info = deviceField("duplicate-info");
      info.hidden = !inv || !(duplicates.checked || endpoint?.duplicate || (query && visible.some(e => e.duplicate)));
      info.textContent = (endpoint?.sharedAlias ? "Alias condiviso · " + endpoint.sharedAlias + ". " : "")
        + "Più dispositivi condividono un nome o un alias. Controlla entità, produttore e stanza prima di rinominare."
        + (visible.some(e => e.ambiguous) ? " Le voci disabilitate sono ambigue. Distingui prima i nomi nell’app Alexa, poi aggiorna l’elenco." : "");
      const reset = changed || select.dataset.active !== select.value;
      const back = document.getElementById("editor-back");
      if (back) back.textContent = state.editorOrigin && state.editorOrigin.id !== select.value
        ? "Torna alla scheda iniziale" : "Torna alla scheda";
      select.dataset.active = select.value;
      deviceField("refresh").disabled = !!state.deviceBusy || queueBusy;
      deviceField("submit").disabled = true;
      deviceField("queue").hidden = !state.selectedActions.size;
      search.disabled = !!blocked || !inv;
      select.disabled = !!blocked || select.options.length < 2;
      const current = deviceField("current");
      current.hidden = deviceField("options").hidden = !endpoint;
      if (reset) {
        deviceField("name").value = "";
        op.value = "rename";
      }
      const roomSearch = deviceField("room-search");
      if (reset || roomSearch.dataset.op !== op.value) roomSearch.value = "";
      roomSearch.dataset.op = op.value;
      roomSearch.parentElement.hidden = op.value === "rename";
      roomSearch.disabled = !!blocked || historical || !endpoint || roomSearch.parentElement.hidden;
      deviceField("room-label").textContent = op.value === "remove" ? "Cerca stanza di partenza" : "Cerca destinazione";
      const assigned = inv?.assignments.get(select.value);
      if (endpoint) {
        const source = inv.rooms.filter(g => assigned.has(g));
        const destination = inv.rooms.filter(g => !assigned.has(g));
        current.textContent = [endpoint.name, endpoint.entity_id, endpoint.manufacturer].filter(Boolean).join(" · ")
          + "\n" + (source.length ? "Stanze attuali · " + source.map(g => g.name).join(", ") : "Nessuna stanza assegnata");
        for (const [field, groups] of [["source",source],["destination",destination]]) {
          const control = deviceField(field);
          const filterRooms = field === (op.value === "remove" ? "source" : "destination");
          const roomQuery = filterRooms ? searchKey(roomSearch.value) : "";
          if (reset || control.dataset.search !== roomQuery) {
            const previous = reset ? "" : control.value;
            control.dataset.search = roomQuery;
            control.replaceChildren(new Option("Scegli una stanza",""));
            for (const g of groups) {
              if (!matchesSearch(searchKey(g.name), roomQuery)) continue;
              const duplicate = inv.roomCounts.get(groupNameKey(g.name)) > 1;
              const option = new Option(g.name + (duplicate ? " (nome duplicato)" : ""),g.group_id_masked);
              option.disabled = duplicate;
              control.add(option);
              if (!duplicate && option.value === previous) control.value = previous;
            }
            if (field === "source" && groups.length === 1 && control.options[1] && !control.options[1].disabled) control.selectedIndex = 1;
            if (roomQuery && control.options.length === 1) control.options[0].text = "Nessuna stanza trovata";
          }
        }
        for (const option of op.options) {
          option.disabled = (["move","remove"].includes(option.value) && !source.length)
            || (["move","add"].includes(option.value) && !destination.length);
        }
      }
      op.disabled = !!blocked || historical || !endpoint;
      deviceField("submit").textContent = ({
        rename:"Prepara rinomina", move:"Prepara spostamento", add:"Prepara aggiunta", remove:"Prepara rimozione"
      })[op.value] || "Prepara la modifica";
      for (const [field, show] of [["name",["rename"]],["source",["remove","move"]],["destination",["move","add"]]]) {
        const el = deviceField(field);
        el.parentElement.hidden = !show.includes(op.value);
        el.disabled = !!blocked || historical || !endpoint || el.parentElement.hidden;
      }
      if (state.deviceBusy || queueBusy) return deviceHint("Verifica in corso…");
      if (state.selectedActions.size) return deviceHint("Rivedi la coda prima di preparare un’altra modifica.");
      if (historical) return deviceHint("Elenco di una sessione precedente. Premi «Aggiorna elenco» prima di preparare una modifica.");
      if (!inv) return deviceHint(inventoryMessage() || deviceErrors.device_inventory_incomplete);
      if (!endpoint) return deviceHint(select.options.length > 1 ? "Scegli un dispositivo per vedere le stanze e le operazioni disponibili."
        : duplicates.checked ? "Nessun nome duplicato tra i risultati." : query ? "Nessun dispositivo trovato. Prova con un altro nome." : "Nessun dispositivo disponibile.");
      const change = deviceProposal(inv);
      if (change) {
        deviceHint(describeDeviceChange(change) + "\nPuoi controllare la proposta prima di confermare.");
        deviceField("submit").disabled = false;
      }
    }

    function showDeviceEditor(open) {
      const editor = deviceField("editor");
      editor.hidden = !open;
      workspace.editorOpen = open;
      document.querySelector?.("main")?.toggleAttribute("data-editing", open && workspace.enabled && !!state.editorOrigin);
      if (!open) state.editorOrigin = null;
      const back = document.getElementById("editor-back");
      if (back) back.hidden = !open || !state.editorOrigin || !!state.selectedActions.size;
      if (workspace.enabled) renderWorkspace();
      const toggle = document.getElementById("open-device-editor");
      toggle.setAttribute("aria-expanded", String(open));
      toggle.textContent = open ? "Chiudi modifica" : "Gestisci un dispositivo Alexa";
      if (!open) return;
      deviceField("pickers").hidden = false;
      deviceField("find").hidden = true;
      requestEditorInventory();
      renderDeviceEditor();
      editor.scrollIntoView({block:"start"});
      (deviceField("search").disabled ? deviceField("refresh") : deviceField("search")).focus({preventScroll:true});
    }

    async function deviceRequest(change) {
      if (queueBusy || state.deviceBusy || (change && state.selectedActions.size)) return;
      state.deviceBusy = true;
      renderDeviceEditor();
      let error;
      try {
        const key = !change ? "refresh_inventory" : change.operation === "rename" ? "build_rename_advisor" : "build_room_membership_editor";
        const result = await runAction(key, {}, {deviceChange:change});
        if (!result.observed || result.operation_ok !== true) throw new Error(result.error || "device_inventory_incomplete");
        if (!change) {
          if (!deviceInventory()) throw new Error("device_inventory_incomplete");
          return;
        }
        const rows = [...currentQueueRows().values()].filter(a => a.planKey.report_key === key
          && a.planKey.revision === result.report_revision && a.executeAllowed && a.deviceChange);
        if (!deviceActionsMatch(rows, change) || state.selectedActions.size || queueBusy) throw new Error("device_selection_changed");
        for (const action of rows) {
          queuePreviews.delete(action.selection);
          state.selectedActions.set(action.id, action);
        }
        state.queueWarning = "";
        state.lastQueueResult = null;
        document.getElementById("queue-confirm").value = "";
        persistQueueState();
        showDeviceEditor(false);
        openDeviceReview();
      } catch (e) {
        error = deviceErrors[e.message] || "Preparazione non riuscita. Aggiorna l’elenco e verifica la selezione.";
      } finally {
        state.deviceBusy = false;
        renderDeviceEditor();
        if (error) deviceHint(error, true);
      }
    }

    function deviceActionsMatch(rows, change) {
      const {operation,endpoint,source,destination,new_name} = change;
      const expected = [];
      if (new_name) expected.push(["rename_endpoint",new_name]);
      if (destination) expected.push(["add_endpoint_to_group",destination.name]);
      if (source) expected.push(["remove_endpoint_from_group",source.name]);
      return rows.length === (operation === "move" ? 2 : 1) && rows.length === expected.length
        && rows.every(a => {
          const c = a.deviceChange;
          return c?.operation === operation && c.endpoint.endpoint_id_masked === endpoint.endpoint_id_masked
            && c.endpoint.name === endpoint.name && a.data.name === endpoint.name && c.new_name === new_name
            && c.source?.group_id_masked === source?.group_id_masked && c.source?.name === source?.name
            && c.destination?.group_id_masked === destination?.group_id_masked && c.destination?.name === destination?.name;
        })
        && expected.every(([service,target]) => rows.some(a => a.service === service
          && (service === "rename_endpoint" ? a.data.new_name === target && a.data.expected_current_name === endpoint.name : a.data.group_name === target)));
    }

    function openDeviceReview() {
      openQueueReview();
      document.getElementById("execute-controls").open = false;
      document.getElementById("queue-dry-run").focus({preventScroll:true});
      deviceField("result").scrollIntoView({block:"nearest"});
    }

    function deviceReadbackMessage(change) {
      const position = change.operation === "rename" ? "Il nome letto su Alexa è «" + change.new_name + "»."
        : change.operation === "add" ? "Il dispositivo risulta in «" + change.destination.name + "»."
        : "Il dispositivo non risulta più in «" + change.source.name + "».";
      return "Risposta iniziale incerta. " + position + " Non ripetere la modifica.";
    }

    function renderDeviceReview(actions) {
      const el = deviceField("review");
      if (!el) return;
      const last = state.lastQueueResult;
      const completed = !actions.length && last?.execute && last.results.some(r => r.action.deviceChange);
      const action = completed ? last.results[0].action : actions.find(a => a.deviceChange);
      const change = action?.deviceChange;
      deviceField("result").hidden = !change;
      if (!change) return;
      const name = change.endpoint.name;
      const failed = last?.results?.find(r => !r.ok && r.action.deviceChange && (completed || actions.some(a => a.id === r.action.id)));
      const invalid = !completed && !deviceActionsMatch(actions, change);
      const verified = completed && !failed;
      const move = completed && failed && change.operation === "move"
        && last.moves?.find(m => m.addId === action.id || m.removeId === action.id);
      const observed = move?.membership === "destination" || (completed && failed?.readback);
      el.className = (failed && !observed) || invalid ? "bad" : verified ? "verified" : "";
      const prompt = sendingQueue ? "Invio in corso. Attendi la verifica prima di riprovare."
        : invalid ? "Selezione incompleta. Scarta la proposta e preparala di nuovo."
        : observed ? (move ? "Lo spostamento risulta completato alla rilettura. Non ripeterlo." : deviceReadbackMessage(change))
        : move?.membership ? "Controlla le stanze indicate sotto prima di intervenire."
        : completed && pendingDeviceReadback(last) && (!deviceErrors[failed.error] || failed.error === "action_unverified")
          ? "Esito incerto. Premi «Ricontrolla il dispositivo» per verificare senza inviare di nuovo la modifica."
        : failed && deviceErrors[failed.error] ? deviceErrors[failed.error]
        : failed ? (completed ? "Esito non verificato. Rileggi l’elenco prima di riprovare."
          : "Anteprima non riuscita. Scarta la proposta e aggiorna l’elenco.")
        : verified ? "Verificato su Alexa"
        : actions.every(validQueuePreview) ? "Anteprima verificata"
        : "Bozza · Nessuna modifica inviata";
      el.replaceChildren(guidedText("strong", name, "change-name"));
      const identity = [action.data?.entity_id, action.data?.manufacturer].filter(Boolean).join(" · ");
      if (identity) el.appendChild(guidedText("span", identity, "muted change-source"));
      const line = (label, value) => {
        const row = guidedText("div", "", "change-line");
        row.append(guidedText("span", label, "muted"), guidedText("strong", value));
        el.appendChild(row);
      };
      if (change.operation === "rename") line("Nuovo nome", change.new_name);
      if (change.source) line(change.operation === "move" ? "Da" : "Stanza", change.source.name);
      if (change.destination) line(change.operation === "move" ? "A" : "Stanza", change.destination.name);
      const effect = ({
        rename:"Cambia solo il nome su Alexa.",
        add:"Le altre stanze restano invariate.",
        move:"ASM verifica la nuova stanza prima di rimuovere il dispositivo da quella di partenza.",
        remove:"Il dispositivo resta su Alexa."
      })[change.operation];
      if (verified) {
        const done = {rename:"Nome aggiornato.", add:"Dispositivo aggiunto alla stanza.",
          move:"Dispositivo spostato nella nuova stanza.", remove:"Rimosso dalla stanza. Il dispositivo resta su Alexa."};
        el.appendChild(guidedText("p", done[change.operation]));
      } else if (!completed) el.appendChild(guidedText("p", effect));
      el.appendChild(guidedText("strong", prompt, "change-outcome"));
      if (verified) {
        const undo = {
          rename:"rimetti il nome «" + name + "»",
          move:"sposta il dispositivo da «" + change.destination?.name + "» a «" + change.source?.name + "»",
          add:"rimuovi il dispositivo da «" + change.destination?.name + "»",
          remove:"riaggiungi il dispositivo a «" + change.source?.name + "»"
        };
        el.appendChild(guidedText("p", "Per tornare indietro, " + undo[change.operation] + " e conferma la nuova proposta.", "muted"));
      }
    }

    async function verifyDeviceChange(change, moves = []) {
      const refresh = await runAction("refresh_inventory");
      const inv = deviceInventory();
      if (!inv || historicalInventory() || !refresh.observed || refresh.operation_ok !== true || inv.revision !== refresh.report_revision) return false;
      if (moves.length) recordMoveMemberships(moves, inv, editorInventoryReport());
      const id = change.endpoint.endpoint_id_masked;
      const endpoint = inv.devices.find(e => e.endpoint_id_masked === id);
      if (!endpoint || endpoint.name !== (change.new_name || change.endpoint.name)) return false;
      for (const key of ["source","destination"]) {
        const expected = change[key];
        if (!expected) continue;
        const room = inv.rooms.find(g => g.group_id_masked === expected.group_id_masked);
        if (!room || room.name !== expected.name || inv.assignments.get(id).has(room) !== (key === "destination")) return false;
      }
      return true;
    }

    function groupRenameHint(text, bad = false) {
      const hint = document.getElementById("group-rename-hint");
      hint.textContent = text;
      hint.className = bad ? "status bad" : "muted";
    }

    function renderGroupRename() {
      const select = document.getElementById("group-rename-source");
      if (!select) return;
      const inventory = editorInventoryReport();
      const ready = !historicalInventory() && usableGroupInventory(inventory);
      const groups = ready ? inventory.data.groups : [];
      const field = document.getElementById("group-rename-name");
      const submit = document.getElementById("group-rename-submit");
      const stamp = ready ? inventory.revision : "";
      const filter = document.getElementById("group-rename-search");
      filter.parentElement.hidden = groups.length <= 50;
      if (filter.parentElement.hidden) filter.value = "";
      const query = searchKey(filter.value);
      if (select.dataset.revision !== stamp || select.dataset.search !== query) {
        const previous = select.dataset.revision === stamp ? select.value : "";
        select.dataset.revision = stamp;
        select.dataset.search = query;
        select.replaceChildren(new Option(groups.length ? "Scegli un gruppo" : "Nessun gruppo disponibile", ""));
        const names = countNames(groups);
        for (const group of groups) {
          if (!matchesSearch(searchKey(group.name), query)) continue;
          const duplicate = names.get(groupNameKey(group.name)) > 1;
          const option = new Option(group.name + (duplicate ? " (nome duplicato)" : ""), group.group_id_masked);
          option.disabled = duplicate;
          select.add(option);
          if (!duplicate && option.value === previous) select.value = previous;
        }
        if (!select.value) field.value = "";
        if (query && select.options.length === 1) select.options[0].text = "Nessun gruppo trovato";
      }
      if (select.dataset.active !== select.value) {
        field.value = "";
        select.dataset.active = select.value;
      }
      const busy = state.renameBusy || state.selectedActions.size > 0;
      filter.disabled = !!busy || filter.parentElement.hidden;
      select.disabled = field.disabled = submit.disabled = !!busy || select.options.length < 2;
      document.getElementById("group-rename-refresh").disabled = !!state.renameBusy;
      groupRenameHint(state.selectedActions.size ? "Hai già azioni in coda. Controllale o svuota la coda prima di preparare una rinomina."
        : historicalInventory() ? "Elenco di una sessione precedente. Premi «Aggiorna gruppi» prima di rinominare."
        : !ready ? inventoryMessage() || "Premi Aggiorna gruppi per leggere l’elenco da Alexa."
        : !groups.length ? "Alexa non ha restituito gruppi."
        : "Prima controllerai la proposta in coda. Alexa riceverà la modifica solo dopo la tua conferma.");
    }

    function groupRenameError(code) {
      return ({
        invalid_group_rename: "Scegli un nome diverso e senza spazi alle estremità.",
        group_name_taken: "Questo nome è già usato da un altro gruppo Alexa.",
        group_selection_changed: "Il gruppo è cambiato o il nome è ambiguo. Aggiorna i gruppi e controlla la selezione.",
        group_inventory_incomplete: "Elenco incompleto. Aggiorna i gruppi prima di riprovare."
      })[code] || "Proposta non verificata. Aggiorna i gruppi e controlla i nomi.";
    }

    async function prepareGroupRename(event) {
      event.preventDefault();
      if (state.renameBusy || queueBusy || state.selectedActions.size) return;
      const inventory = editorInventoryReport();
      const select = document.getElementById("group-rename-source");
      const newName = document.getElementById("group-rename-name").value;
      const group = inventory.data?.groups?.find(g => g.group_id_masked === select.value);
      if (historicalInventory() || !usableGroupInventory(inventory) || !group || inventory.revision !== select.dataset.revision)
        return groupRenameHint(groupRenameError("group_selection_changed"), true);
      if (!newName.trim() || newName.trim() !== newName || groupNameKey(newName) === groupNameKey(group.name))
        return groupRenameHint(groupRenameError("invalid_group_rename"), true);
      if (inventory.data.groups.some(g => groupNameKey(g.name) === groupNameKey(newName)))
        return groupRenameHint(groupRenameError("group_name_taken"), true);
      const proposal = {group_id_masked: group.group_id_masked, name: group.name, new_name: newName};
      state.renameBusy = true;
      renderGroupRename();
      groupRenameHint("Controllo il gruppo e la disponibilità del nome su Alexa…");
      let failure;
      try {
        const result = await runAction("build_rename_advisor", {}, {groupRename: proposal});
        if (!result.observed || result.operation_ok !== true) throw new Error(result.error);
        const matches = [...currentQueueRows().values()].filter(a =>
          a.planKey.report_key === "build_rename_advisor" && a.planKey.revision === result.report_revision
          && a.service === "rename_group" && a.executeAllowed && a.data.group_name === group.name
          && a.data.expected_current_name === group.name && a.data.new_name === newName);
        if (matches.length !== 1 || state.selectedActions.size || queueBusy) throw new Error("proposal_changed");
        const [action] = matches;
        queuePreviews.delete(action.selection);
        state.selectedActions.set(action.id, action);
        state.lastQueueResult = null;
        state.queueWarning = "";
        persistQueueState();
        document.getElementById("queue-confirm").value = "";
        openQueueReview();
        document.getElementById("execute-controls").open = false;
        document.getElementById("queue-dry-run").focus();
        document.getElementById("group-rename-review").scrollIntoView({block:"center"});
      } catch (error) {
        failure = groupRenameError(error.message);
      } finally {
        state.renameBusy = false;
        renderGroupRename();
        if (failure) groupRenameHint(failure, true);
      }
    }

    async function refreshRenameGroups() {
      if (state.renameBusy || queueBusy) return;
      state.renameBusy = true;
      renderGroupRename();
      groupRenameHint("Leggo i gruppi da Alexa…");
      let success = false;
      try {
        const result = await runAction("refresh_inventory");
        success = result.observed && result.operation_ok === true && usableGroupInventory(editorInventoryReport());
      } finally {
        state.renameBusy = false;
        renderGroupRename();
        if (!success) groupRenameHint(groupRenameError("group_inventory_incomplete"), true);
      }
    }

    function renderRenameReview(actions) {
      const el = document.getElementById("group-rename-review");
      if (!el) return;
      const selected = actions.filter(a => a.service === "rename_group");
      const last = state.lastQueueResult;
      const completed = last?.execute ? last.results.filter(r => r.action.service === "rename_group") : [];
      const lines = (actions.length === 1 ? selected : []).map(a => {
        const failed = !last?.execute && last?.results?.some(r => r.action.id === a.id && !r.ok);
        const hint = validQueuePreview(a) ? "Anteprima verificata. I dispositivi del gruppo restano invariati."
          : failed ? "Anteprima non riuscita. Scarta la proposta, aggiorna i gruppi e controlla i nomi."
          : "Bozza · I dispositivi del gruppo restano invariati.";
        return "Rinomina gruppo · " + a.target + "\n" + hint;
      });
      if (!actions.length && last?.results?.length === 1) for (const row of completed) {
        lines.push((row.ok ? "Rinomina verificata su Alexa · " : "Rinomina non verificata · ") + row.action.target
          + (row.ok ? "\nPer tornare indietro, rinomina di nuovo il gruppo e conferma il nome precedente."
            : "\nAggiorna i gruppi e verifica il nome prima di riprovare."));
      }
      el.hidden = !lines.length;
      el.textContent = lines.join("\n");
    }

    async function verifyRenamedGroup(action, result) {
      const report = overviewReport(state.data, "rename_group");
      const row = report.data?.rows?.[0], expected = action.data;
      if (!result.observed || result.outcome !== "executed" || report.revision !== result.report_revision
          || !row?.group?.group_id_masked || row.group.name !== expected.expected_current_name
          || row.new_name !== expected.new_name || row.response_name !== expected.new_name) return false;
      const refresh = await runAction("refresh_inventory");
      const snapshot = editorInventoryReport();
      if (!refresh.observed || refresh.operation_ok !== true || !refresh.report_revision
          || snapshot.revision !== refresh.report_revision || !usableGroupInventory(snapshot)) return false;
      const groups = snapshot.data.groups;
      const matches = groups.filter(g => groupNameKey(g.name) === groupNameKey(expected.new_name));
      return matches.length === 1 && matches[0].name === expected.new_name
        && matches[0].group_id_masked === row.group.group_id_masked
        && !groups.some(g => groupNameKey(g.name) === groupNameKey(row.group.name));
    }

    function queueIntent(actions) {
      const change = actions.find(a => a.deviceChange)?.deviceChange;
      if (change && deviceActionsMatch(actions, change)) return change.operation;
      if (actions.length !== 1) return "";
      return ({rename_group:"group", rename_endpoint:"rename",
        add_endpoint_to_group:"add", remove_endpoint_from_group:"remove"})[actions[0].service] || "";
    }

    const queueTitles = {
      rename:"Rinomina dispositivo", group:"Rinomina gruppo", move:"Sposta dispositivo",
      add:"Aggiungi alla stanza", remove:"Rimuovi dalla stanza"
    };

    function updateQueueConfirmation() {
      const field = document.getElementById("queue-confirm");
      const correct = field.value === "EXECUTE";
      document.getElementById("queue-execute").disabled = !!(queueBusy || field.disabled || !correct);
      const note = document.getElementById("queue-confirm-note");
      if (note) note.textContent = field.value && !correct
        ? "Scrivi esattamente EXECUTE, senza spazi." : "Potrai ancora annullare prima dell’invio ad Alexa.";
      field.setAttribute?.("aria-invalid", String(!!field.value && !correct));
    }

    function setQueueFocus(focused) {
      state.queueFocused = focused;
      document.querySelector?.("main")?.toggleAttribute("data-queue-focus", focused);
      const button = document.getElementById("queue-show-plans");
      if (button) button.hidden = !focused;
      const resume = document.getElementById("queue-resume");
      if (resume) {
        resume.hidden = focused || !state.selectedActions.size;
        resume.disabled = queueBusy;
      }
    }

    function renderQueueItems(actions, direct) {
      const box = document.getElementById("queue-items");
      if (!box?.replaceChildren) return;
      box.replaceChildren();
      const last = state.lastQueueResult;
      const completed = !actions.length && last?.execute;
      const rows = completed ? last.results.map(r => r.action) : actions;
      const soloGroup = rows.length === 1 && rows[0].service === "rename_group";
      box.hidden = !!direct || !rows.length || soloGroup;
      if (box.hidden) return;
      const list = guidedText("ol", "", "queue-list");
      const dependencies = queueMembershipDependencies(rows);
      for (const action of orderQueueDependencies(rows, dependencies)) {
        const row = guidedText("li", queueReviewLabel(action));
        const result = last?.results?.find(r => r.action.selection === action.selection);
        const previewFailed = !last?.execute && result && !result.ok && !validQueuePreview(action);
        const note = completed ? (result.skipped ? "Saltata" : result.ok ? "Con riscontro" : "Da verificare")
          : action.stale ? "Proposta scaduta" : !action.executeAllowed ? "Solo anteprima"
          : previewFailed ? "Anteprima da verificare" : validQueuePreview(action) ? "Anteprima verificata" : "";
        if (note) row.appendChild(guidedText("span", note, "queue-line-note"));
        list.appendChild(row);
      }
      box.appendChild(list);
    }

    function renderActionQueue() {
      const actions = Array.from(state.selectedActions.values());
      renderRenameReview(actions);
      renderDeviceReview(actions);
      const direct = actions.some(a => a.deviceChange) || (!actions.length && state.lastQueueResult?.execute && state.lastQueueResult.results.some(r => r.action.deviceChange));
      const completed = !actions.length && state.lastQueueResult?.execute && state.lastQueueResult.results.length > 0;
      const intent = queueIntent(completed ? state.lastQueueResult.results.map(r => r.action) : actions);
      setQueueFocus(!!state.queueFocused && state.view === "actions");
      const title = document.getElementById("queue-title");
      if (title) title.textContent = completed ? (intent ? "Esito della modifica" : "Esito delle modifiche")
        : queueTitles[intent] || "Coda delle modifiche";
      const back = deviceField("return");
      if (back) back.hidden = !direct || (actions.length > 0 && !workspace.enabled);
      const groupBack = document.getElementById("queue-group-return");
      if (groupBack) groupBack.hidden = intent !== "group" || !completed;
      renderQueueItems(actions, direct);
      const selectVisible = document.getElementById("queue-select-visible");
      if (selectVisible) {
        selectVisible.hidden = (direct && actions.length > 0) || state.queueFocused;
        refreshQueueSelectionControls();
      }
      const queueStatus = document.getElementById("queue-status");
      const preview = document.getElementById("queue-preview");
      const approval = approvalStateFromActions(actions);
      const approveButton = document.getElementById("queue-build-approved-yaml-plan");
      const approvePolicyButton = document.getElementById("queue-build-approved-policy-plan");
      const eligible = actions.filter(a => a.executeAllowed);
      const valid = eligible.map(validQueuePreview).filter(Boolean);
      const expired = eligible.some(a => queuePreviews.has(a.selection) && !validQueuePreview(a));
      const stale = actions.some(a => a.stale);
      const change = actions.find(a => a.deviceChange)?.deviceChange;
      const invalid = !!change && (eligible.length !== actions.length || !deviceActionsMatch(actions, change));
      const ready = !!eligible.length && valid.length === eligible.length && !stale && !invalid;
      let info = actions.length === 1 ? "1 azione in coda" : actions.length + " azioni in coda";
      if (intent === "move") info = "1 spostamento in 2 passaggi";
      if (eligible.length) {
        if (invalid || stale) info += ". Selezione non valida. Prepara di nuovo la modifica.";
        else if (expired) info += ". Anteprima scaduta. Ripeti l’anteprima.";
        else if (!ready) info = intent ? "" : info + ". L’anteprima non modifica Alexa.";
        else {
          const until = new Date(Math.min(...valid.map(previewDeadline))).toLocaleTimeString("it-IT");
          info += ". Anteprima valida fino alle " + until + ".";
        }
      } else if (approval.yamlActions.length || approval.policyActions.length) {
        info += ". Prepara il piano per Home Assistant. Nessuna modifica diretta su Alexa.";
      } else info += ". Solo anteprima.";
      queueStatus.textContent = actions.length ? info : state.queueWarning || (completed ? "" : "Nessuna modifica in attesa");
      if (state.heldSelections?.length) queueStatus.textContent += " Bozza precedente in pausa. Svuota la coda corrente per riprenderla.";
      queueStatus.className = "status " + (stale || invalid || expired || state.queueWarning ? "bad" : ready ? "ok" : "");
      const controls = document.getElementById("execute-controls");
      const field = document.getElementById("queue-confirm");
      controls.hidden = !ready;
      field.disabled = !ready || queueBusy;
      if (!ready) {
        field.value = "";
        controls.open = false;
      } else if (!queueBusy && !controls.dataset?.ready) {
        controls.open = true;
      }
      if (controls.dataset) controls.dataset.ready = ready && !queueBusy ? "yes" : "";
      updateQueueConfirmation();
      const clear = document.getElementById("queue-clear");
      if (clear) {
        clear.hidden = !actions.length;
        clear.disabled = queueBusy;
        clear.textContent = direct || intent === "group" ? "Scarta proposta" : "Svuota coda";
      }
      const repeat = document.getElementById("queue-dry-run");
      repeat.hidden = !actions.length;
      repeat.disabled = !actions.length || queueBusy || invalid || stale;
      repeat.textContent = expired || ready ? "Ripeti anteprima" : intent ? "Verifica anteprima" : "Anteprima coda";
      if (repeat.classList) repeat.classList.toggle("primary", !ready);
      scheduleQueueExpiry();
      renderQueueMoves();
      approveButton.hidden = !approval.yamlActions.length;
      approvePolicyButton.hidden = !approval.policyActions.length;
      approveButton.disabled = !approval.ready || queueBusy;
      approvePolicyButton.disabled = !approval.policyReady || queueBusy;
      renderApprovalWizard(approval);
      renderApprovalDetails(approval);
      const payload = {
        selected_actions: actions,
        approval_preview: {
          ready: approval.ready,
          policy_ready: approval.policyReady,
          yaml_actions: approval.yamlActions.length,
          policy_actions: approval.policyActions.length,
          report_paths: approval.reportPaths,
          policy_report_paths: approval.policyReportPaths,
          stale: approval.stale.length,
          non_yaml: approval.nonYaml.length,
          non_policy: approval.nonPolicy.length,
          bucket_counts: approval.bucketCounts,
          service_counts: approval.serviceCounts
        },
        last_result: state.lastQueueResult
      };
      preview.value = JSON.stringify(payload, null, 2);
    }

    function queueExecuteSummary(actions) {
      const executable = actions.filter(action => !action.stale && action.executeAllowed);
      const skipped = actions.length - executable.length;
      return {
        executable,
        skipped,
        text: (executable.length === 1 ? "1 azione" : executable.length + " azioni")
          + (skipped ? " da inviare, " + skipped + (skipped === 1 ? " esclusa" : " escluse") : "")
      };
    }

    function queueReviewLabel(action) {
      const data = action.data || {};
      const name = data.expected_current_name || data.name || action.deviceChange?.endpoint?.name || data.entity_id || action.entity;
      const room = data.group_name || data.group_id;
      let label;
      if (action.service === "rename_group" && data.new_name && (room || name)) {
        const group = data.expected_current_name || data.group_name || data.name || data.group_id || name;
        return "Rinomina gruppo da «" + group + "» a «" + data.new_name + "»";
      }
      if (action.service === "rename_endpoint" && name && data.new_name)
        label = "Rinomina dispositivo da «" + name + "» a «" + data.new_name + "»";
      if (action.service === "add_endpoint_to_group" && name && room)
        label = "Aggiungi «" + name + "» a «" + room + "»";
      if (action.service === "remove_endpoint_from_group" && name && room)
        label = "Rimuovi «" + name + "» da «" + room + "»";
      if (!label) label = [readableActionName(action.action_service || action.service) || action.service,
        action.target || name].filter(Boolean).join(" · ");
      const identity = [data.manufacturer, data.entity_id || action.entity].filter(v => v && v !== name && v !== action.target);
      return [label, ...identity].join(" · ");
    }

    function confirmQueueExecute(actions) {
      const summary = queueExecuteSummary(actions);
      if (!summary.executable.length) {
        setStatus("Nessuna azione eseguibile dal pannello", "bad");
        return Promise.resolve(false);
      }
      const dialog = document.getElementById("queue-execute-dialog");
      const summaryText = document.getElementById("queue-execute-summary");
      const list = document.getElementById("queue-execute-list");
      const confirmButton = document.getElementById("queue-execute-confirm");
      const cancelButton = document.getElementById("queue-execute-cancel");
      if (!dialog || typeof dialog.showModal !== "function" || !summaryText || !list || !confirmButton || !cancelButton) {
        return Promise.reject(new Error("Impossibile mostrare tutte le modifiche. Apri il pannello in un browser aggiornato."));
      }
      const intent = queueIntent(actions);
      const title = document.getElementById("queue-execute-title");
      const captions = {
        move:["Spostare il dispositivo?", "Conferma spostamento"],
        add:["Aggiungere alla stanza?", "Conferma aggiunta"],
        remove:["Rimuovere dalla stanza?", "Conferma rimozione"],
        rename:["Cambiare nome al dispositivo?", "Conferma rinomina"],
        group:["Cambiare nome al gruppo?", "Conferma rinomina"]
      };
      const [question, confirm] = captions[intent] || ["Confermi le modifiche su Alexa?", "Applica le modifiche"];
      if (title) title.textContent = question;
      confirmButton.textContent = confirm;
      const dependencies = queueMembershipDependencies(actions);
      const hint = dependencies.size ? "ASM verifica la destinazione prima di rimuovere il dispositivo dalla stanza di partenza."
        : intent === "remove" ? "Il dispositivo resta nel catalogo Alexa."
        : intent === "add" ? "Le altre stanze restano invariate."
        : intent === "group" ? "I dispositivi del gruppo restano invariati."
        : "Controlla tutti i destinatari prima di confermare.";
      summaryText.textContent = (intent === "move" ? "1 spostamento in 2 passaggi" : summary.text) + " su Alexa. " + hint;
      list.replaceChildren();
      for (const action of orderQueueDependencies(actions, dependencies)) {
        if (summary.executable.includes(action)) list.appendChild(guidedText("li", queueReviewLabel(action)));
      }
      const excluded = document.getElementById("queue-excluded");
      if (excluded) {
        excluded.hidden = !summary.skipped;
        excluded.replaceChildren();
        if (summary.skipped) {
          excluded.appendChild(guidedText("strong", "Escluse dall’invio"));
          const skipped = guidedText("ul", "");
          for (const action of actions.filter(a => !summary.executable.includes(a)))
            skipped.appendChild(guidedText("li", queueReviewLabel(action)));
          excluded.appendChild(skipped);
        }
      }
      list.scrollTop = 0;
      return new Promise(resolve => {
        let settled = false;
        const cleanup = result => {
          if (settled) return;
          settled = true;
          confirmButton.removeEventListener("click", onConfirm);
          cancelButton.removeEventListener("click", onCancel);
          dialog.removeEventListener("cancel", onCancel);
          dialog.removeEventListener("close", onClose);
          if (dialog.open) dialog.close(result ? "confirm" : "cancel");
          resolve(result);
        };
        const onConfirm = () => cleanup(true);
        const onCancel = event => {
          if (event?.preventDefault) event.preventDefault();
          cleanup(false);
        };
        const onClose = () => { if (!dialog.open) cleanup(false); };
        confirmButton.addEventListener("click", onConfirm, {once: true});
        cancelButton.addEventListener("click", onCancel, {once: true});
        dialog.addEventListener("cancel", onCancel, {once: true});
        dialog.addEventListener("close", onClose, {once: true});
        dialog.showModal();
        cancelButton.focus();
      });
    }

    const queuePreviews = new Map();
    let pendingSelections = [];
    let queueBusy = false;
    let sendingQueue = false;
    let storedQueue;

    // A second tab may discard, change or submit a draft while this one
    // is waiting for confirmation. Never publish stale picks on refresh.
    function queueStorageChanged() {
      if (storedQueue === undefined || sendingQueue) return false;
      try { return localStorage.getItem(QUEUE_STORAGE_KEY) !== storedQueue; }
      catch (_) { return false; }
    }

    function forgetOtherTabDraft() {
      if (!queueStorageChanged()) return false;
      state.selectedActions.clear();
      pendingSelections = [];
      state.heldSelections = [];
      queuePreviews.clear();
      state.guidedPreview = null;
      const dialog = document.getElementById("queue-execute-dialog");
      if (dialog?.open) dialog.close("cancel");
      const field = document.getElementById("queue-confirm");
      if (field) field.value = "";
      // An empty draft can safely be replaced by a fresh selection. Leave
      // another tab's nonempty draft alone until the user reloads it.
      try {
        const current = localStorage.getItem(QUEUE_STORAGE_KEY);
        if (current === null || current === "[]") storedQueue = current;
      } catch (_) {}
      state.queueWarning = "La coda è cambiata in un’altra scheda. Ricarica la pagina e controlla le modifiche.";
      return true;
    }

    function startQueueSubmission() {
      // Only a flag survives a reload. Never save tokens or action data.
      sendingQueue = true;
      try { sessionStorage.setItem(QUEUE_SENDING_KEY, "1"); } catch (_) {}
      try {
        storedQueue = JSON.stringify(state.heldSelections || []);
        localStorage.setItem(QUEUE_STORAGE_KEY, storedQueue);
      } catch (_) { storedQueue = undefined; }
    }

    // Never isolate one half of a move, including unresolved endpoint aliases.
    function guidedQueueLinked(entry, other) {
      const peer = {add_endpoint_to_group:"remove_endpoint_from_group",
        remove_endpoint_from_group:"add_endpoint_to_group"}[entry.service];
      return !!peer && other.some(a => a.service === peer && queueEndpointRelation(entry, a) !== false);
    }

    function prepareGuidedQueue(entry, draft, alone) {
      if (queueBusy || state.deviceBusy || state.renameBusy) return false;
      const current = currentQueueRows();
      const previous = Array.from(state.selectedActions.values());
      const other = previous.filter(a => a.id !== entry.id);
      if (!entry.executeAllowed || !validQueuePreview(entry)
          || JSON.stringify(previous) !== JSON.stringify(draft)
          || JSON.stringify(current.get(entry.selection)) !== JSON.stringify(entry)
          || (other.length && (state.heldSelections.length || entry.deviceChange
            || state.selectedActions.has(entry.id) || (alone && guidedQueueLinked(entry, other))
            || (!alone && other.some(a => !a.executeAllowed || a.deviceChange))))) {
        renderGuidedWorklist();
        setStatus("Selezione cambiata o anteprima scaduta. Rivedi la proposta e la coda.", "bad");
        return false;
      }
      if (alone && other.length) {
        state.heldSelections = other.map(a => a.selection);
        for (const key of state.heldSelections) queuePreviews.delete(key);
        state.selectedActions = new Map();
      }
      state.selectedActions.set(entry.id, entry);
      document.getElementById("queue-confirm").value = "";
      persistQueueState();
      return true;
    }

    function restoreHeldSelections() {
      if (!state.heldSelections.length || state.selectedActions.size) return;
      pendingSelections = state.heldSelections;
      state.heldSelections = [];
      queuePreviews.clear();
      const control = document.getElementById("queue-confirm");
      if (control) control.value = "";
      reconcileQueueWithPlanRows();
    }

    function loadQueueState() {
      state.heldSelections = [];
      state.selectedActions = new Map();
      state.lastQueueResult = null;
      pendingSelections = [];
      queuePreviews.clear();
      try {
        localStorage.removeItem(QUEUE_RESULT_STORAGE_KEY);
        const raw = storedQueue = localStorage.getItem(QUEUE_STORAGE_KEY);
        const saved = raw ? JSON.parse(raw) : [];
        // Never migrate v1 payloads, permissions or results from the browser.
        if (Array.isArray(saved) && saved.every(item => typeof item === "string")) pendingSelections = saved;
      } catch (_) { /* Private browsing or invalid storage. */ }
      try {
        if (sessionStorage.getItem(QUEUE_SENDING_KEY) === "1") {
          pendingSelections = [];
          state.interruptedQueue = state.queueWarning = "Invio interrotto. Una modifica potrebbe essere già arrivata ad Alexa. In Casa aggiorna l’elenco e controlla il nome e le stanze prima di riprovare.";
        }
      } catch (_) {}
    }

    function persistQueueState() {
      if (sendingQueue) return;
      try {
        const ids = state.heldSelections.length ? state.heldSelections
          : Array.from(state.selectedActions.values(), item => item.selection);
        if (queueStorageChanged()) return;
        const raw = JSON.stringify(ids);
        localStorage.setItem(QUEUE_STORAGE_KEY, raw);
        storedQueue = raw;
        localStorage.removeItem(QUEUE_RESULT_STORAGE_KEY);
      } catch (_) { /* Selections stay in memory. */ }
    }

    function currentQueueRows() {
      const rows = new Map(), duplicates = new Set(), keys = new Map();
      for (const row of state.planRows || []) {
        const action = queuePayload(row), key = action.selection;
        const signature = JSON.stringify([row.reportKey, row.service, row.data], (k,v) =>
          v && typeof v === "object" && !Array.isArray(v)
            ? Object.fromEntries(Object.keys(v).sort().map(key => [key, v[key]])) : v);
        if (keys.has(signature)) {duplicates.add(keys.get(signature)); duplicates.add(key);}
        keys.set(signature, key);
        if (rows.has(key)) duplicates.add(key);
        const report = overviewReport(state.data, row.reportKey);
        if (row.queueable && !proposalBlocked(row.bucket, row.raw || {})
            && report.file && /^[a-f0-9]{64}$/.test(report.revision || "")
            && reportFreshness(report).kind === "fresh" && !reportHasFailure(report)) {
          rows.set(key, action);
        }
      }
      for (const key of duplicates) rows.delete(key);
      return rows;
    }

    function reconcileQueueWithPlanRows() {
      const rows = currentQueueRows();
      const ids = pendingSelections.length ? pendingSelections : Array.from(state.selectedActions.values(), item => item.selection);
      pendingSelections = [];
      const next = new Map();
      for (const key of ids) {
        const action = rows.get(key);
        if (action) next.set(action.id, action);
      }
      // Never silently turn a move into a standalone removal.
      if (next.size !== ids.length) {
        next.clear();
        queuePreviews.clear();
        state.queueWarning = "Selezione cambiata o scaduta. Rivedi il piano e seleziona di nuovo le proposte.";
      }
      state.selectedActions = next;
      if (!next.size && state.heldSelections.length) return restoreHeldSelections();
      for (const [key, preview] of queuePreviews) {
        if (JSON.stringify(rows.get(key)) !== preview.fingerprint) queuePreviews.delete(key);
      }
      persistQueueState();
    }

    function rememberPreview(action, result) {
      queuePreviews.delete(action.selection);
      if (result?.operation_ok === true && result.observed && result.outcome === "preview" && result.preview_token
          && JSON.stringify(currentQueueRows().get(action.selection)) === JSON.stringify(action)) {
        queuePreviews.set(action.selection, {
          token: result.preview_token, at: result.requestedAt ?? Date.now(), fingerprint: JSON.stringify(action),
          planTime: Date.parse(reportTimestamp(overviewReport(state.data, action.planKey.report_key)))
        });
        return !!validQueuePreview(action);
      }
      return false;
    }

    function previewDeadline(preview) {
      // A preview cannot outlive its source proposal.
      return Math.min(preview.at + 300000, Number.isFinite(preview.planTime)
        ? preview.planTime + 24 * 3600000 : Infinity);
    }

    function validQueuePreview(action) {
      const preview = queuePreviews.get(action.selection);
      const now = Date.now();
      return preview?.token && preview.fingerprint === JSON.stringify(action)
        && now >= preview.at && now < previewDeadline(preview) ? preview : null;
    }

    let queueExpiryTimer;
    function scheduleQueueExpiry() {
      clearTimeout(queueExpiryTimer);
      const deadlines = Array.from(queuePreviews.values()).filter(p => p.token).map(previewDeadline);
      if (state.guidedPreview?.verified) deadlines.push(state.guidedPreview.at + 300000);
      if (!deadlines.length) return;
      const wait = Math.max(0, Math.min(...deadlines) - Date.now());
      queueExpiryTimer = setTimeout(refreshQueueExpiry, wait);
      queueExpiryTimer?.unref?.();
    }

    function refreshQueueExpiry() {
      const now = Date.now();
      const expired = new Set();
      for (const [key, preview] of queuePreviews) {
        if (preview.token && (now < preview.at || now >= previewDeadline(preview))) {
          preview.token = "";
          expired.add(key);
        }
      }
      const guided = state.guidedPreview;
      if (guided?.verified && (now < guided.at || now - guided.at >= 300000
          || state.planRows.some(row => row.id === guided.id && expired.has(queuePayload(row).selection)))) {
        guided.verified = false;
        renderGuidedWorklist();
      }
      if ([...state.selectedActions.values()].some(action => expired.has(action.selection))) {
        const dialog = document.getElementById("queue-execute-dialog");
        if (dialog?.open) dialog.close("cancel");
        renderActionQueue();
      } else {
        scheduleQueueExpiry();
      }
    }

    function queueMatches(selected, execute) {
      if (queueStorageChanged()) return false;
      const rows = currentQueueRows();
      return selected.length === state.selectedActions.size && selected.every(action =>
        !action.stale && JSON.stringify(action) === JSON.stringify(rows.get(action.selection))
        && JSON.stringify(action) === JSON.stringify(state.selectedActions.get(action.id))
        && (!execute || !action.executeAllowed || validQueuePreview(action)));
    }

    function openQueueReview() {
      setView("actions");
      if (workspace.editorOpen) showDeviceEditor(false);
      if (document.getElementById("status")) setStatus("");
      state.queueFocused = true;
      document.getElementById("detail-plans").open = true;
      renderActionQueue();
      const field = document.getElementById("queue-confirm");
      const controls = document.getElementById("execute-controls");
      controls.open = !field.disabled && !controls.hidden;
      const completed = !state.selectedActions.size && state.lastQueueResult?.execute && state.lastQueueResult.results?.length;
      const result = completed && ["device-result", "group-rename-review", "queue-items"]
        .map(id => document.getElementById(id)).find(el => el && !el.hidden);
      const next = result ? (result.id === "device-result" ? deviceField("review") : result)
        : controls.open ? field : ["queue-build-approved-yaml-plan", "queue-build-approved-policy-plan",
        "queue-dry-run", "queue-status"].map(id => document.getElementById(id)).find(el => !el.hidden && !el.disabled);
      next?.scrollIntoView({block: "center"});
      next?.focus({preventScroll: true});
    }

    function cell(value) {
      const td = document.createElement("td");
      td.textContent = value || "";
      return td;
    }

    function codeCell(value) {
      const td = document.createElement("td");
      const code = document.createElement("code");
      code.textContent = value || "";
      td.appendChild(code);
      return td;
    }

    function tagCell(value) {
      const td = document.createElement("td");
      const span = document.createElement("span");
      span.className = "tag " + tagClass(value);
      span.textContent = readableStatus(value);
      td.appendChild(span);
      return td;
    }

    function tagClass(value) {
      if (["ok", "Safe", "low", "external_endpoint_allowed", "not_applicable", "ready"].includes(value)) return "ok";
      if (["DRY_RUN", "dry-run"].includes(value)) return "warn";
      if (["EXECUTED"].includes(value)) return "ok";
      if (["ERROR", "no", "area_mismatch", "ha_entity_missing", "Bloccata", "high", "critical", "mismatch", "conflict_wrong_groups", "duplicate_group"].includes(value)) return "bad";
      return "warn";
    }

    function formatCounts(counts, statusCounts = {}) {
      const pairs = Object.entries(counts || {})
        .filter(([, value]) => value !== null && value !== undefined && value !== 0 && value !== "")
        .slice(0, 5)
        .map(([key, value]) => key + "=" + value);
      const statusPairs = Object.entries(statusCounts || {})
        .filter(([, value]) => value !== null && value !== undefined && value !== 0 && value !== "")
        .slice(0, 3)
        .map(([key, value]) => key + "=" + value);
      return pairs.concat(statusPairs).join(", ");
    }

    function formatShortDate(value) {
      if (!value) return "";
      const date = new Date(value);
      if (Number.isNaN(date.getTime())) return String(value);
      return date.toLocaleString(undefined, {
        day: "2-digit",
        month: "2-digit",
        hour: "2-digit",
        minute: "2-digit"
      });
    }

    function historyActionCell(row) {
      const td = document.createElement("td");
      if (row.reportKey !== "inventory" || !row.path || !row.previousPath) {
        td.className = "muted";
        td.textContent = "";
        return td;
      }
      const button = document.createElement("button");
      button.textContent = "Confronta con la precedente";
      button.addEventListener("click", () => runAction("diff_inventory", {before_path: row.previousPath, after_path: row.path}));
      td.appendChild(button);
      return td;
    }

    function runSelectedInventoryDiff() {
      const beforePath = document.getElementById("history-diff-before").value;
      const afterPath = document.getElementById("history-diff-after").value;
      const status = document.getElementById("history-diff-status");
      status.className = "status";
      if (!beforePath || !afterPath) {
        status.textContent = "Seleziona due versioni dell’elenco dispositivi.";
        status.className = "status bad";
        return;
      }
      if (beforePath === afterPath) {
        status.textContent = "Scegli due versioni diverse.";
        status.className = "status bad";
        return;
      }
      status.textContent = "Confronto delle due versioni in corso…";
      return runAction("diff_inventory", {before_path: beforePath, after_path: afterPath})
        .then(payload => {
          const compared = payload?.operation_ok === true && payload?.outcome === "complete";
          const counts = state.data?.reports?.diff_inventory?.counts;
          const summary = compared && counts ? activityCounts("diff_inventory", counts, payload.outcome) : "";
          status.textContent = compared ? summary || "Confronto generato" : payload?.message || "Confronto non verificato.";
          status.className = compared ? "status ok" : "status bad";
        })
        .catch(err => {
          status.textContent = String(err);
          status.className = "status bad";
        });
    }

    function actionCell(row, index) {
      const td = document.createElement("td");
      if (!row.actions.length) {
        td.textContent = "";
        return td;
      }
      const action = row.actions[0];
      if (!dryRunServices.has(action.service)) {
        td.textContent = action.service === "delete_endpoint" ? "Solo servizio HA. Eliminazione non reversibile." : "Non gestita";
        td.className = "muted";
        return td;
      }
      const button = document.createElement("button");
      button.textContent = action.service === "delete_group" ? "Solo anteprima eliminazione" : "Anteprima";
      button.dataset.index = String(index);
      button.addEventListener("click", () => runAction(action.service, action.data || {}));
      td.appendChild(button);
      return td;
    }

    function planActionCell(row) {
      const td = document.createElement("td");
      const runService = row.runService || row.service;
      if (!row.queueable || !dryRunServices.has(runService) || row.bucket === "blocked_actions") {
        td.textContent = row.bucket === "blocked_actions" ? "" : runService === "delete_endpoint" ? "Solo servizio HA" : "Non gestita";
        td.className = "muted";
        return td;
      }
      const button = document.createElement("button");
      button.textContent = row.yamlPlanAction ? "Anteprima esposizione" : row.policyPlanAction ? "Anteprima regole" : "Anteprima";
      button.addEventListener("click", async () => {
        button.disabled = true;
        try {
          const action = queuePayload(row);
          if (!currentQueueRows().has(action.selection)) {
            setStatus("Proposta assente, ambigua o scaduta. Rigenera il piano.", "bad");
            return;
          }
          queuePreviews.delete(action.selection);
          const result = await runAction(runService, action.data, {planKey: action.executeAllowed ? action.planKey : null});
          if (action.executeAllowed) rememberPreview(action, result);
          renderActionQueue();
        } catch (error) {setStatus(String(error), "bad");}
        finally {button.disabled = false;}
      });
      td.appendChild(button);
      return td;
    }

    function lightPlanError(data) {
      const match = (key, pattern) => typeof data?.[key] === "string" && pattern.test(data[key]);
      if (!match("master_entity", /^light\.[a-z0-9_]+$/)) return "Scegli un ID per la nuova luce nel dominio light.";
      if (!match("power_entity", /^(switch|light)\.[a-z0-9_]+$/)) return "Inserisci l’ID del relè di alimentazione (switch o light).";
      if (!match("feature_entity", /^light\.[a-z0-9_]+$/)) return "Inserisci l’ID della lampadina smart (light).";
      if (new Set([data.master_entity, data.power_entity, data.feature_entity]).size < 3) return "Usa tre ID diversi per evitare che la luce comandi se stessa.";
      return "";
    }

    function lightPlanReports() {
      return {...state.data?.reports, inventory: editorInventoryReport()};
    }

    function lightPlanSuggestions(reports) {
      const ids = new Set();
      for (const [source, section] of [["inventory", "endpoints"], ["audit_alexa_yaml", "rows"],
        ["build_semantic_device_model", "rows"], ["audit_alexa_to_ha", "rows"]]) {
        const report = reports?.[source];
        if (!report?.available || !Array.isArray(report.data?.[section])) continue;
        for (const row of report.data[section]) {
          const features = Array.isArray(row?.feature_entities) ? row.feature_entities : [];
          for (const id of [row?.entity_id, row?.endpoint?.entity_id, row?.power_entity, row?.feature_entity, ...features]) {
            if (typeof id === "string" && /^(switch|light)\.[a-z0-9_]+$/.test(id)) ids.add(id);
          }
        }
      }
      return [...ids].sort();
    }

    function lightPlanCapabilities(bulb) {
      const modes = new Set(Array.isArray(bulb?.color_modes) ? bulb.color_modes : []);
      const declared = [...modes].some(mode => mode && mode !== "unknown");
      const detected = {
        brightness: [...modes].some(mode => mode && !["onoff", "unknown"].includes(mode)),
        color_temperature: modes.has("color_temp"),
        color: ["hs", "rgb", "rgbw", "rgbww", "xy"].some(mode => modes.has(mode))
      };
      return Object.entries(detected).map(([key, enabled]) => ({
        key, enabled, label: {brightness:"Luminosità", color_temperature:"Temperatura del bianco", color:"Colore"}[key],
        status: !declared || bulb?.available === false ? "Da verificare" : enabled ? "Rilevata" : "Non dichiarata"
      }));
    }

    function isCompositeLight(data, id) {
      return data?.light_status?.rows?.some(row => row.master_entity === id);
    }

    function lightPlanWarnings(data, relay, bulb, master, matter, selected, haState = false) {
      const warnings = [];
      const parts = [relay, bulb].filter(Boolean);
      for (const part of parts) {
        if (isCompositeLight(data, part.entity_id)) warnings.push(part.entity_id + " è già una luce composta. Scegli il relè e la lampadina fisici.");
        if (part.available === false) warnings.push(part.entity_id + " non è disponibile. Verifica l’alimentazione.");
        if (part.manual) warnings.push(part.entity_id + " non compare nell’elenco HA. Controlla l’ID.");
      }
      if (relay?.area && bulb?.area && relay.area !== bulb.area) warnings.push("Le aree HA sono diverse. Verifica che il relè alimenti proprio questa lampadina.");
      if (master) warnings.push("Questo ID è già in uso in HA. Scegline uno libero per una nuova luce.");
      if (matter && bulb?.platform && bulb.platform !== "matter") warnings.push("La lampadina usa " + bulb.platform + ". Per Matter serve una lampadina registrata da Matter.");
      if (haState && ["template", "group"].includes(bulb?.platform)) {
        warnings.push("Scegli la lampadina fisica registrata in Home Assistant.");
      }
      if (!matter && !haState && Array.isArray(data?.light_candidates?.scripts)) {
        const features = selected.length ? selected : lightPlanCapabilities(bulb).filter(f => f.enabled).map(f => f.key);
        const suffix = {brightness:["set_level"], color_temperature:["set_temperature"], color:["set_hs","set_rgb"]};
        const scripts = {
          on:"script.matter_shelly_master_on", off:"script.matter_shelly_master_off",
          set_level:"script.matter_shelly_master_set_level", set_temperature:"script.matter_shelly_master_set_temperature",
          set_hs:"script.matter_shelly_master_set_hs", set_rgb:"script.matter_shelly_master_set_rgb"
        };
        const missing = ["on","off",...features.flatMap(key => suffix[key] || [])]
          .filter(key => !data.light_candidates.scripts.includes(scripts[key]));
        if (missing.length) warnings.push("Script non trovati in HA — " + missing.join(", ") + ". Puoi comunque preparare il codice.");
      }
      const inventory = data?.reports?.inventory;
      const endpoints = inventory?.available && inventory.data?.endpoints;
      const exposed = parts.filter(part => Array.isArray(endpoints) && endpoints.some(row => {
        const device = row?.endpoint || row;
        return hasHomeEntity(device) && device.entity_id === part.entity_id;
      }));
      if (exposed.length) warnings.push("Già nel catalogo Alexa secondo l’ultimo inventario — " + exposed.map(p => p.entity_id).join(", ") + ". Rischio di comandi duplicati.");
      else if (!Array.isArray(endpoints)) warnings.push("Inventario Alexa assente. Controlla l’esposizione dei componenti prima di procedere.");
      if (inventory?.available && (inventory.endpoints_complete === false || inventory.groups_complete === false
          || inventory.counts?.endpoints > endpoints?.length)) {
        warnings.push("Elenco Alexa incompleto. Alcuni duplicati potrebbero mancare. Aggiorna l’elenco e ricontrolla.");
      } else if (inventory?.available && (data?.setup?.inventory_current === false || reportHasFailure(inventory)
          || (reportTimestamp(inventory) && reportFreshness(inventory).kind !== "fresh"))) {
        warnings.push("L’elenco potrebbe essere vecchio. Aggiornalo prima di controllare i duplicati.");
      }
      return warnings;
    }

    function lightPlanMatches(row, data) {
      if (Boolean(row?.ha_state) !== Boolean(data.ha_state)) return false;
      if (!row || !["power_entity", "feature_entity", "master_entity", "verified_matter"]
          .every(key => row[key] === data[key])) return false;
      if ((data.name && row.name !== data.name) || (row.area ?? "") !== (data.area ?? "")) return false;
      const expected = data.supported_features.length ? data.supported_features : row.inferred_supported_features;
      return Array.isArray(expected) && Array.isArray(row.supported_features)
        && expected.length === row.supported_features.length
        && expected.every((key, index) => key === row.supported_features[index]);
    }

    function openLightPlan() {
      const selectedId = state.homeDevice?.id;
      const dialog = document.createElement("dialog");
      dialog.id = "light-plan";
      dialog.className = "execute-dialog";
      dialog.setAttribute("aria-labelledby", "light-plan-title");
      if (typeof dialog.showModal !== "function") {
        setStatus("Questo browser non supporta la finestra della luce composta. Nessuna richiesta inviata.", "bad");
        return;
      }
      // Only static markup. Entity IDs, diagnostics and snippets are assigned
      // below through DOM properties, never interpolated into this template.
      dialog.innerHTML = `
        <h2 id="light-plan-title">Prepara il codice per una luce composta</h2>
        <p>Unisci il relè e la lampadina in una sola luce per Alexa. L’anteprima prepara tre frammenti YAML e lascia invariati configurazione e dispositivi.</p>
        <form autocomplete="off">
          <h3>1 · Quale interruttore alimenta la lampadina?</h3>
          <p class="muted">Scegli il relè che le dà corrente e poi la lampadina. Gli identificativi di Home Assistant si compilano da soli. Se manca una voce, puoi inserirla a mano.</p>
          <div class="light-fields">
            <label class="field">Relè di alimentazione<select id="light-power-select"></select></label>
            <label class="field">Lampadina smart<select id="light-feature-select"></select></label>
          </div>
          <div class="light-fields">
            <label class="field">ID relè<input name="power_entity" type="text" list="light-relays" required placeholder="switch.…" spellcheck="false"></label>
            <label class="field">ID lampadina<input name="feature_entity" type="text" list="light-bulbs" required placeholder="light.…" spellcheck="false"></label>
          </div>
          <datalist id="light-relays"></datalist><datalist id="light-bulbs"></datalist>
          <h3>2 · Controlla le funzioni</h3>
          <p id="light-integration"></p>
          <div id="light-capabilities" aria-live="polite"></div>
            <label class="field">Come vuoi controllare la luce?<select name="template">
              <option value="scripts">Con gli script di Home Assistant</option>
              <option value="matter">Lampadina Matter tramite gli stati di Home Assistant</option>
              <option value="ha_state">ASM con verifica tramite Home Assistant</option>
            </select></label>
          <p class="muted" id="light-requirements"></p>
          <details>
            <summary id="light-feature-summary">Scegli manualmente le funzioni della lampadina</summary>
            <fieldset>
              <legend>Seleziona tutte le funzioni da includere oppure lascia vuoto per il rilevamento automatico</legend>
              <label><input type="checkbox" value="brightness">Luminosità</label>
              <label><input type="checkbox" value="color_temperature">Temperatura del bianco</label>
              <label><input type="checkbox" value="color">Colore</label>
            </fieldset>
          </details>
          <h3>3 · Definisci la luce per Alexa</h3>
          <p class="muted">Scegli un identificativo libero che inizi con <code>light.</code> e prosegua con lettere minuscole, numeri o trattini bassi. Il nome per Alexa è quello che pronuncerai.</p>
          <div class="light-fields">
            <label class="field">ID della nuova luce<input name="master_entity" type="text" required placeholder="light.…" spellcheck="false"></label>
            <label class="field">Nome per Alexa (facoltativo)<input name="name" type="text" placeholder="Lampada studio"></label>
            <label class="field">Area in Home Assistant (facoltativa)<input name="area" type="text" placeholder="Studio"></label>
          </div>
          <p>Esponi ad Alexa soltanto la luce composta. Se esponi anche il relè o la lampadina, Alexa può ricevere comandi ambigui.</p>
          <ul id="light-warnings" aria-live="polite"></ul>
          <div class="toolbar">
            <button type="button" id="light-close">Chiudi</button>
            <button type="submit" class="primary">Genera anteprima YAML</button>
          </div>
        </form>
        <div class="light-result" tabindex="-1" aria-live="polite"></div>`;
      const find = selector => dialog.querySelector(selector);
      const form = find("form"), output = find(".light-result"), submit = find("button[type=submit]");
      const control = key => form.elements.namedItem(key);
      const matter = () => control("template").value === "matter";
      const haState = () => control("template").value === "ha_state";
      const candidates = state.data?.light_candidates;
      const devices = new Map();
      for (const list of [candidates?.switches, candidates?.lights]) {
        if (!Array.isArray(list)) continue;
        for (const row of list) {
          if (/^(light|switch)\.[a-z0-9_]+$/.test(row?.entity_id)) devices.set(row.entity_id, row);
        }
      }
      const selections = [["power_entity", "#light-power-select"], ["feature_entity", "#light-feature-select"]];
      for (const [key, selector] of selections) {
        const select = find(selector);
        const rows = [...devices.values()].filter(row => key === "power_entity" || row.entity_id.startsWith("light."));
        const placeholder = document.createElement("option");
        placeholder.value = "";
        placeholder.textContent = rows.length ? "Scegli o inserisci l’ID" : "Elenco vuoto · inserisci l’ID";
        select.append(placeholder);
        select.disabled = !rows.length;
        for (const row of rows) {
          const option = document.createElement("option");
          option.value = row.entity_id;
          option.textContent = [row.name, row.area, row.entity_id, row.available === false ? "non disponibile" : ""].filter(Boolean).join(" · ");
          select.append(option);
        }
        select.addEventListener("input", () => {control(key).value = select.value;});
      }
      const component = key => {
        const id = control(key).value.trim();
        return id ? devices.get(id) || {entity_id:id, manual:true} : null;
      };
      // Choices belong to this bulb in this dialog only. Returning to a bulb
      // restores its overrides without copying them to a different device.
      const choices = new Map();
      const fields = [...form.querySelectorAll("input[type=checkbox]")];
      const selectedFeatures = () => fields.filter(field => field.checked).map(field => field.value);
      const readPlan = () => {
        const data = {verified_matter: matter(), supported_features: selectedFeatures()};
        if (haState()) data.ha_state = true;
        for (const key of ["master_entity", "power_entity", "feature_entity", "name", "area"]) {
          const value = control(key).value.trim();
          if (value) data[key] = value;
        }
        return data;
      };
      let previousBulb = "";
      const updateRequirements = () => {
        const relay = component("power_entity"), bulb = component("feature_entity");
        for (const [key, selector] of selections) {
          const id = control(key).value.trim();
          find(selector).value = devices.has(id) ? id : "";
        }
        if ((bulb?.entity_id || "") !== previousBulb) {
          previousBulb = bulb?.entity_id || "";
          const saved = choices.get(previousBulb);
          control("template").value = saved?.template || (bulb?.platform === "matter" ? "matter" : "scripts");
          for (const field of fields) field.checked = saved?.features.includes(field.value) ?? false;
        }
        find("#light-integration").textContent = bulb
          ? "Integrazione della lampadina · " + (bulb.platform || "da verificare")
          : "Seleziona la lampadina per leggere le funzioni dichiarate in HA.";
        const features = lightPlanCapabilities(bulb);
        find("#light-capabilities").replaceChildren(...features.map(feature => {
          const tile = document.createElement("div"), status = document.createElement("strong");
          tile.textContent = feature.label;
          status.textContent = feature.status;
          status.className = feature.status === "Rilevata" ? "ok" : "muted";
          tile.append(status);
          return tile;
        }));
        find("#light-requirements").textContent = haState()
          ? "ASM attende che la lampadina torni disponibile e controlla lo stato riferito a HA. Per il solo bianco regolabile seleziona Luminosità e Temperatura del bianco, lasciando spento Colore."
          : matter()
          ? "La lampadina deve usare Matter. Tieni ASM attivo e collega i tre identificativi una sola volta nel file delle regole."
          : "Servono gli script di Home Assistant con prefisso matter_shelly_master_ per accensione, spegnimento e funzioni scelte. Dovrai installarli separatamente.";
        const selected = selectedFeatures();
        find("#light-feature-summary").textContent = selected.length
          ? "Funzioni scelte manualmente · " + features.filter(f => selected.includes(f.key)).map(f => f.label).join(", ")
          : "Scegli manualmente le funzioni della lampadina";
        const master = devices.get(control("master_entity").value.trim());
        const warnings = lightPlanWarnings({...state.data, reports: lightPlanReports()}, relay, bulb, master, matter(), selected, haState());
        const doubts = features.filter(f => selected.includes(f.key) && f.status !== "Rilevata");
        if (doubts.length) warnings.push("Funzioni selezionate da verificare — " + doubts.map(f => f.label).join(", "));
        find("#light-warnings").replaceChildren(...warnings.map(text => {
          const item = document.createElement("li");
          item.textContent = text;
          return item;
        }));
      };
      const currentDevice = selectedId && deviceInventory()?.devices.find(d => d.endpoint_id_masked === selectedId);
      if (hasHomeEntity(currentDevice) && devices.has(currentDevice.entity_id)
          && !isCompositeLight(state.data, currentDevice.entity_id)) {
        control(currentDevice.entity_id.startsWith("switch.") ? "power_entity" : "feature_entity").value = currentDevice.entity_id;
      }
      const refreshChoices = () => {
        updateRequirements();
        find("#light-relays").replaceChildren();
        find("#light-bulbs").replaceChildren();
        for (const id of new Set([...devices.keys(), ...lightPlanSuggestions(lightPlanReports())])) {
          const option = document.createElement("option");
          option.value = id;
          find("#light-relays").append(option);
          if (id.startsWith("light.")) find("#light-bulbs").append(option.cloneNode());
        }
      };
      refreshChoices();
      const inventory = state.data?.reports?.inventory;
      ensureInventoryPages()?.then(() => {
        if (dialog.open && inventory === state.data?.reports?.inventory) refreshChoices();
      });
      find("#light-close").addEventListener("click", () => dialog.close());
      dialog.addEventListener("close", () => dialog.remove(), {once: true});
      let generation = 0, previewKey = "", validationError = "";
      form.addEventListener("input", event => {
        if (previousBulb && (event.target === control("template") || fields.includes(event.target))) {
          choices.set(previousBulb, {template:control("template").value, features:selectedFeatures()});
        }
        updateRequirements();
        if (validationError) {
          validationError = lightPlanError(readPlan());
          output.textContent = validationError;
        }
        if (previewKey && previewKey !== JSON.stringify(readPlan())) {
          generation++;
          previewKey = "";
          output.textContent = "Le scelte sono cambiate. Genera di nuovo l’anteprima YAML.";
        }
      });
      form.addEventListener("submit", async event => {
        event.preventDefault();
        if (submit.disabled) return;
        const data = readPlan();
        validationError = lightPlanError(data);
        if (validationError) {
          output.textContent = validationError;
          output.focus();
          return;
        }
        previewKey = JSON.stringify(data);
        const current = ++generation;
        submit.disabled = true;
        output.textContent = "Verifica delle entità in corso…";
        try {
          const result = await runAction("build_master_feature_create_plan", data);
          if (!dialog.open || current !== generation) return;
          const report = state.data?.reports?.build_master_feature_create_plan;
          const row = report?.data?.rows?.[0];
          const matches = result.observed && report?.file === result.report_file
            && (!result.report_revision || report?.revision === result.report_revision)
            && lightPlanMatches(row, data);
          if (matches) renderLightPlan(output, row, result.operation_ok === true);
          else output.textContent = result.observed ? "L’anteprima non corrisponde alla richiesta. Rigenerala." : result.message || "Nessun nuovo piano verificato.";
        } catch (error) {
          if (current === generation) output.textContent = "Anteprima non disponibile. " + String(error);
        } finally {
          submit.disabled = false;
          if (dialog.open && current === generation) output.focus();
        }
      });
      document.body.append(dialog);
      dialog.showModal();
    }

    function renderLightPlan(output, row, confirmed) {
      output.replaceChildren();
      const line = (text, type = "") => {
        const el = document.createElement("p");
        el.className = type;
        el.textContent = text;
        output.append(el);
      };
      const labels = {brightness: "luminosità", color_temperature: "temperatura del bianco", color: "colore"};
      const features = values => (values || []).map(value => labels[value] || value).join(", ");
      line("Funzioni rilevate da HA — " + (features(row.inferred_supported_features) || "nessuna funzione aggiuntiva rilevata"));
      const complete = ["package_yaml","semantic_policy_yaml","alexa_yaml"].every(key =>
        typeof row.snippets?.[key] === "string" && row.snippets[key].trim());
      if (!confirmed || row.status !== "ready" || !complete) {
        const messages = {
          verified_matter_requires_matter_feature: "La lampadina non risulta registrata da Matter. Controlla l’identificativo o scegli la verifica tramite Home Assistant.",
          ha_state_requires_registered_bulb: "Scegli una lampadina registrata in HA. Gruppi e modelli non sono ammessi.",
          conflicting_light_controllers: "Scegli un solo metodo di controllo.",
          missing_name: "Indica il nome da usare con Alexa.",
          missing_master_entity: "Inserisci l’identificativo della nuova luce.",
          master_entity_must_be_light: "L’identificativo della nuova luce deve iniziare con light.",
          missing_power_entity: "Scegli il relè che alimenta la lampadina.",
          power_entity_is_not_switch_or_light: "Scegli un relè di tipo switch o light.",
          missing_feature_entity: "Scegli la lampadina da controllare.",
          feature_entity_is_not_light: "L’identificativo della lampadina deve iniziare con light.",
          distinct_entities_required: "Usa tre identificativi diversi per relè, lampadina e nuova luce."
        };
        const reason = (row.errors || []).map(error => Object.hasOwn(messages, error)
          ? messages[error] : "Controlla i dati inseriti. Codice tecnico · " + error).join(" ");
        line("Piano bloccato. " + (reason || (complete ? "Esito non confermato." : "Mancano uno o più frammenti YAML.")), "bad");
        return;
      }
      line("Template " + (row.ha_state ? "ASM tramite Home Assistant" : row.verified_matter ? "Matter" : "standard") + " per " + row.name
        + " — accensione e spegnimento" + (features(row.supported_features) ? ", " + features(row.supported_features) : "") + ".");
      const missing = (row.supported_features || []).filter(key => !row.inferred_supported_features?.includes(key));
      if (missing.length) line("Da verificare sulla lampadina prima dell’uso — " + features(missing), "warn");
      for (const warning of row.warnings || []) {
        if (warning.endsWith("_not_currently_in_state_machine")) {
          const id = warning.slice(0, -"_not_currently_in_state_machine".length);
          if (id !== row.master_entity) line("HA non trova " + id + ". Verifica l’ID prima di installare il template.", "warn");
        } else if (warning !== "supported_features_not_detected") line(warning, "warn");
      }
      if (row.master_exists) line("L’ID della nuova luce è già in uso. Se la aggiorni, conserva il suo unique_id e modifica la regola esistente senza duplicarla.", "warn");
      if (row.ha_state) line("Conserva ha_state_platform nella regola. Se manca la conferma, verifica la lampadina e il relè prima di riprovare.");
      if (row.required_scripts?.length) line("Script HA necessari — " + row.required_scripts.join(", "));
      line("L’anteprima è pronta. La luce non è ancora installata. Integra i tre frammenti nei file indicati e verifica la configurazione di Home Assistant. Condividi con Alexa soltanto " + row.master_entity + ".");
      for (const [key, title, path] of [["package_yaml", "Luce composta", row.package_path],
        ["semantic_policy_yaml", "Relazione tra le entità", row.semantic_policy_path],
        ["alexa_yaml", "Esposizione ad Alexa", row.yaml_path]]) {
        const details = document.createElement("details");
        const summary = document.createElement("summary");
        summary.textContent = path ? title + " · " + path : title;
        const code = document.createElement("textarea");
        code.readOnly = true;
        code.setAttribute("aria-label", title);
        code.value = row.snippets[key] || "";
        details.append(summary, code);
        output.append(details);
      }
    }

    function openPolicySelection() {
      openResolveItem(canonicalSourceTarget({report_key:"build_policy_editor"}));
      const available = state.planRows.some(row => row.reportKey === "build_policy_editor" && row.queueable);
      const selected = approvalStateFromActions(Array.from(state.selectedActions.values())).policyReady;
      setStatus(selected ? "Verifica la selezione e usa «Prepara il piano delle regole»."
        : available ? "Seleziona le regole da includere, poi usa «Prepara il piano delle regole»."
        : "Nessuna proposta disponibile. Genera «Rivedi le regole di esclusione» dopo l’analisi.");
    }


    function showYamlEdits(report) {
      // Only display the response that was matched to this exact preview.
      const edits = report?.data?.edits;
      if (!report?.data?.manual_edit_required || !Array.isArray(edits) || !edits.length) return;
      if (report.truncated_sections?.includes("edits")) {
        setStatus("Il confronto è troppo lungo. Seleziona meno modifiche e ripeti l’anteprima.", "bad");
        return;
      }
      const dialog = document.createElement("dialog");
      dialog.className = "execute-dialog";
      dialog.setAttribute("aria-label", "Modifiche manuali al file Alexa");
      const title = guidedText("h2", "Modifiche al file Alexa");
      const help = guidedText("p", "Il file è rimasto invariato. Controlla le righe nel tuo editor. Togli quelle con − e aggiungi quelle con + senza il segno. Mantieni gli spazi iniziali.");
      const code = document.createElement("pre");
      code.style.overflow = "auto";
      code.style.maxHeight = "45vh";
      code.tabIndex = 0;
      code.textContent = edits.map(line => {
        const match = /^@@ -(\d+)(?:,\d+)? \+(\d+)/.exec(line);
        return match ? "Riga originale " + match[1] + " · nuova riga " + match[2] : line;
      }).join("\n");
      const close = guidedText("button", "Chiudi");
      close.type = "button";
      close.addEventListener("click", () => dialog.close());
      dialog.addEventListener("close", () => dialog.remove(), {once:true});
      dialog.append(title, help, code,
        guidedText("p", "Dopo il salvataggio, verifica la configurazione di Home Assistant prima di riavviare. Poi ripeti il controllo dell’esposizione."), close);
      document.body.appendChild(dialog);
      dialog.showModal();
    }

    async function runAction(service, data = {}, options = {}) {
      if (service === "build_master_feature_create_plan" && lightPlanError(data)) {
        openLightPlan();
        return {ok:false, observed:false, outcome:"blocked", operation_ok:false};
      }
      if (service === "build_approved_policy_plan" && (!Array.isArray(data?.entries) || !data.entries.length)) {
        openPolicySelection();
        return {ok:false, observed:false, outcome:"blocked", operation_ok:false};
      }
      if (service === "rollback_apply_report" && !rollbackCandidates().some(row => row.path === data?.report_path)) {
        setView("history");
        const select = document.getElementById("rollback-report");
        select?.scrollIntoView({block: "center"});
        select?.focus?.({preventScroll: true});
        setStatus("Scegli un report di origine per simulare il ripristino.");
        return {ok: false, observed: false, outcome: "blocked", operation_ok: false};
      }
      // Both the catalogue and the expert menu lead to the same form.
      if (service === "start_discovery" && !String(data?.skill_id || "").trim()) {
        setView("tools");
        const form = document.getElementById("discovery-form");
        if (form) form.open = true;
        const field = document.getElementById("discovery-skill-id");
        field?.scrollIntoView({block: "center"});
        field?.focus?.({preventScroll: true});
        setStatus("Inserisci lo Skill ID per simulare la ricerca. Nessuna richiesta inviata.");
        return {ok: false, observed: false, outcome: "blocked", operation_ok: false};
      }
      setStatus((options.execute ? "Invio modifica: " : "Invio richiesta: ") + (readableActionName(service) || service) + "…");
      const last = dryRunServices.has(service) ? document.getElementById("last-plan-result") : null;
      if (last) last.textContent = "Esito in attesa di verifica.";
      const reportKey = service === "refresh_inventory" ? "inventory" : service;
      const before = overviewReport(state.data, reportKey);
      const requestedAt = Date.now();
      const body = {service, data};
      if (options.groupRename) body.group_rename = options.groupRename;
      if (options.deviceChange) body.device_change = options.deviceChange;
      if (options.planKey) body.plan_key = options.planKey;
      if (options.previewToken) body.preview_token = options.previewToken;
      if (options.execute) {body.execute = true; body.confirm_execute = options.confirmExecute || "";}
      // A failed refresh never authorizes continued use of the previous snapshot.
      const invalidateInventory = () => {
        if (service !== "refresh_inventory" || !state.data?.reports
            || state.data.reports.inventory !== before) return;
        state.data.reports.inventory = {available:false, reason:"ERROR", history:before.history || []};
        render();
      };
      let response, payload;
      try {
        response = await authFetch("/api/alexa_surface_manager/action", {
          method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(body)
        });
        payload = await readJson(response);
      } catch (error) {
        invalidateInventory();
        throw error;
      }
      if (!response.ok || !payload.ok) {
        invalidateInventory();
        const code = response.status === 401 || response.status === 403 ? "ha_session_expired" : payload.error;
        const message = deviceErrors[code] ? deviceErrors[code]
          : service === "refresh_inventory"
          ? "Inventario non letto. Verifica la sessione Alexa e ripeti la lettura."
          : response.status === 409
          ? "Richiesta bloccata. Controlla i dati, aggiorna il piano e ripeti l’anteprima."
          : payload.error || "Richiesta fallita";
        if (last) last.textContent = message;
        setStatus(message, "bad");
        return {...payload, error:code, operation_ok: false, observed: false,
          outcome: options.execute && response.status >= 500 ? "unknown" : "failed", message};
      }
      if (options.reload !== false) {
        try { await loadData(); }
        catch (error) { invalidateInventory(); throw error; }
      }
      const report = overviewReport(state.data, reportKey);
      const observed = Boolean(options.reload !== false && report.available && payload.report_file
        && payload.report_file === report.file && (payload.report_revision || "") === (report.revision || "")
        && (before.file !== report.file || (payload.report_revision && before.revision !== report.revision)));
      let outcome = observed ? reportOutcome(report, reportKey) : "unknown";
      if (service === "export_report" && outcome === "complete"
          && (!report.data?.artifact_name || report.data.format !== data.format)) outcome = "unknown";
      if ((options.execute && ["preview", "complete"].includes(outcome))
          || (!options.execute && outcome === "executed")) outcome = "unknown";
      const notice = outcomeNotice(observed ? report : null, outcome);
      const historical = observed && service === "build_post_discovery_drift" && Number(report.counts?.discovery_failed) > 0
        && ["unknown", "complete"].includes(outcome) && report.observation?.status === "critical";
      if (historical) outcome = "unknown";
      let message = historical ? "Ricalcolo completato. L'ultimo tentativo di ricerca resta fallito. Nessuna nuova ricerca è stata eseguita."
        : notice ? notice.label + ". " + notice.detail
        : outcome === "preview" ? "Anteprima generata. Nessuna modifica applicata."
        : outcome === "executed" ? "Applicazione registrata. Rileggi l'inventario per verificarne l'effetto."
        : "Report generato. Consulta i risultati dell'analisi.";
      if (observed && service === "run_voice_ready_check") message += " " + workflowSummary(report);
      if (state.homeBusy && observed && outcome === "complete") {
        if (service === "refresh_inventory") message = "Lettura completata. Nessun dispositivo modificato.";
        if (service === "audit_alexa_to_ha") message = "Confronto completato. Nessuna stanza modificata.";
      }
      if (service === "refresh_inventory" && observed && outcome === "complete" && state.interruptedQueue && !sendingQueue) {
        await ensureInventoryPages();
        if (!historicalInventory() && deviceInventory()?.revision === payload.report_revision && payload.report_revision) {
          try { sessionStorage.removeItem(QUEUE_SENDING_KEY); } catch (_) {}
          if (state.queueWarning === state.interruptedQueue) state.queueWarning = "";
          state.interruptedQueue = "";
          message = "Elenco aggiornato. Cerca il dispositivo e controlla il nome e le stanze prima di ripetere una modifica.";
        } else message = state.interruptedQueue;
      }
      if (service === "export_report" && outcome === "complete") message = "Esportazione generata · " + report.data.artifact_name;
      if (last) last.textContent = (readableActionName(service) || service) + " · " + message;
      if (service === "list_rooms" && observed && outcome === "complete") {
        setView("rooms");
        const box = document.getElementById("room-read-results");
        if (box) {
          box.open = true;
          box.scrollIntoView({block:"start"});
        }
      }
      const operation_ok = outcome === "unknown" ? null : !notice;
      setStatus(message, operation_ok === false ? "bad" : "");
      if (observed && service === "apply_alexa_yaml_plan" && ["preview", "partial"].includes(outcome)) {
        showYamlEdits(report);
      }
      return {...payload, observed, outcome, operation_ok, message, requestedAt};
    }

    async function buildApprovedYamlPlanFromQueue() {
      const actions = Array.from(state.selectedActions.values());
      const approval = approvalStateFromActions(actions);
      if (!approval.yamlActions.length) {
        setStatus("Seleziona almeno una azione YAML", "bad");
        return;
      }
      if (approval.stale.length) {
        setStatus("Scarta le proposte scadute e prepara di nuovo il piano.", "bad");
        return;
      }
      if (approval.reportPaths.length !== 1) {
        setStatus("Seleziona azioni YAML dallo stesso report", "bad");
        return;
      }
      const approvedActions = approval.yamlActions.flatMap(action =>
        (action.data.actions || []).map(rawAction => ({
          ...rawAction,
          source_bucket: action.bucket,
          approval_context: {
            plan: action.plan,
            target: action.target,
            entity: action.entity
          }
        }))
      );
      await runAction("build_approved_yaml_plan", {
        report_path: approval.reportPaths[0],
        approval_note: "panel_queue_selected_yaml_actions",
        actions: approvedActions
      });
    }

    async function buildApprovedPolicyPlanFromQueue() {
      const actions = Array.from(state.selectedActions.values());
      const approval = approvalStateFromActions(actions);
      if (!approval.policyActions.length) {
        setStatus("Seleziona almeno una regola", "bad");
        return;
      }
      if (approval.stale.length) {
        setStatus("Scarta le proposte scadute e prepara di nuovo il piano.", "bad");
        return;
      }
      if (approval.policyReportPaths.length !== 1) {
        setStatus("Seleziona regole dello stesso report", "bad");
        return;
      }
      const approvedEntries = approval.policyActions.flatMap(action =>
        (action.data.entries || []).map(entry => ({
          ...entry,
          source_bucket: action.bucket,
          approval_context: {
            plan: action.plan,
            target: action.target,
            entity: action.entity
          }
        }))
      );
      await runAction("build_approved_policy_plan", {
        report_path: approval.policyReportPaths[0],
        approval_note: "panel_queue_selected_policy_entries",
        entries: approvedEntries
      });
    }

    function queueEndpointRelation(left, right) {
      const a = left.data || {}, b = right.data || {};
      const entityA = a.entity_id || left.entity, entityB = b.entity_id || right.entity;
      if (entityA && entityB) return entityA === entityB;
      if (a.endpoint_id && b.endpoint_id) return a.endpoint_id === b.endpoint_id;
      if (a.name && b.name) {
        if (a.manufacturer && b.manufacturer && a.manufacturer !== b.manufacturer) return false;
        // Different aliases can still identify the same endpoint in the backend.
        return a.name === b.name ? true : null;
      }
      return null;
    }

    function queueMembershipDependencies(actions) {
      const additions = actions.filter(action => action.service === "add_endpoint_to_group");
      const dependencies = new Map();
      for (const action of actions) {
        if (action.service !== "remove_endpoint_from_group") continue;
        const paired = additions.filter(add => queueEndpointRelation(action, add) === true);
        const uncertain = additions.some(add => queueEndpointRelation(action, add) === null);
        if (paired.length > 1) dependencies.set(action.id, {additions: paired, blocked: "multiple_target_additions"});
        else if (paired.length === 1) dependencies.set(action.id, {additions: paired, blocked: ""});
        else if (uncertain) dependencies.set(action.id, {additions: [], blocked: "endpoint_dependency_uncertain"});
      }
      return dependencies;
    }

    function orderQueueDependencies(actions, dependencies) {
      const ordered = [], visited = new Set();
      const append = action => {
        if (visited.has(action.id)) return;
        const dependency = dependencies.get(action.id);
        if (dependency && !dependency.blocked) dependency.additions.forEach(append);
        visited.add(action.id);
        ordered.push(action);
      };
      actions.forEach(append);
      return ordered;
    }

    function queueReportIdentity(report) {
      return report?.available ? [report.path || "", report.file || "", report.generated_at || ""].join("|") : "";
    }

    function queuePublicEndpointMatches(endpoint, data) {
      if (!endpoint || data.endpoint_id || (!data.entity_id && !data.name)) return false;
      if (data.entity_id && endpoint.entity_id !== data.entity_id) return false;
      if (data.name && ![endpoint.name, endpoint.endpoint_name, endpoint.legacy_name].includes(data.name)) return false;
      return !data.manufacturer || endpoint.manufacturer === data.manufacturer;
    }

    function queueObservedAddition(action, previousReport, report, result) {
      const fail = reason => ({ok: false, reason});
      if (!result?.ok || !result.observed || result.operation_ok !== true || result.outcome !== "executed") return fail("target_group_add_failed_or_uncertain");
      if (!report?.available || queueReportIdentity(report) === queueReportIdentity(previousReport)
          || reportFreshness(report).kind !== "fresh") return fail("target_group_add_result_not_fresh");
      if (report.observation?.execute !== true || reportHasFailure(report)) return fail("target_group_add_failed_or_uncertain");
      const rows = report.data?.rows;
      if (!Array.isArray(rows) || rows.length !== 1) return fail("target_group_add_result_ambiguous");
      const row = rows[0], data = action.data || {};
      if (!row || row.operation !== "ADD" || row.ok !== true || (row.errors || []).length) return fail("target_group_add_failed_or_uncertain");
      const endpoint = row.endpoint || {}, group = row.group || {};
      if (data.endpoint_id || data.group_id || (!data.entity_id && !data.name) || !data.group_name) return fail("target_group_add_selector_unverifiable");
      if (!queuePublicEndpointMatches(endpoint, data) || group.name !== data.group_name) return fail("target_group_add_selector_mismatch");
      if (!endpoint.endpoint_id_masked || !group.group_id_masked) return fail("target_group_add_identity_missing");
      return {ok: true, endpointMask: endpoint.endpoint_id_masked, groupMask: group.group_id_masked,
        entity: endpoint.entity_id || "", groupName: group.name};
    }

    async function verifyQueuedTargetMembership(addition, removal) {
      if (!addition?.ok) return {ok: false, reason: addition?.reason || "target_group_add_failed_or_uncertain"};
      const data = removal.data || {};
      if (data.endpoint_id || data.group_id || !data.group_name || (!data.entity_id && !data.name)) return {ok: false, reason: "source_group_selector_unverifiable"};
      if (String(data.group_name).toLowerCase() === String(addition.groupName).toLowerCase()) return {ok: false, reason: "target_group_is_removal_target"};
      const previous = editorInventoryReport();
      let response;
      try {
        response = await runAction("refresh_inventory", {}, {reload: true});
      } catch (_) {
        return {ok: false, reason: "target_membership_inventory_failed"};
      }
      const inventory = editorInventoryReport();
      if (!response?.ok || !response.observed || response.operation_ok !== true || !inventory.available || historicalInventory()
          || !response.report_revision || inventory.revision !== response.report_revision
          || queueReportIdentity(inventory) === queueReportIdentity(previous)
          || reportFreshness(inventory).kind !== "fresh" || reportHasFailure(inventory)) {
        return {ok: false, reason: "target_membership_inventory_not_fresh"};
      }
      // Panel data is capped. A truncated or uncounted snapshot cannot prove
      // uniqueness of an endpoint/group, so preserve the previous membership.
      for (const key of ["endpoints", "groups", "members"]) {
        if (!Array.isArray(inventory.data?.[key]) || !Number.isInteger(inventory.counts?.[key])
            || inventory.data[key].length !== inventory.counts[key]) {
          return {ok: false, reason: "target_membership_inventory_incomplete"};
        }
      }
      if (!deviceInventory()) return {ok:false, reason:"device_inventory_incomplete"};
      const endpoints = inventory.data.endpoints.filter(endpoint => endpoint?.endpoint_id_masked === addition.endpointMask);
      const groups = inventory.data.groups.filter(group => group?.group_id_masked === addition.groupMask);
      if (endpoints.length !== 1 || groups.length !== 1) return {ok: false, reason: "target_membership_identity_not_unique"};
      if (addition.entity && endpoints[0].entity_id !== addition.entity) return {ok: false, reason: "target_membership_endpoint_changed"};
      if (groups[0].name !== addition.groupName) return {ok:false, reason:"target_membership_group_changed"};
      // Match every REMOVE selector, including optional qualifiers, just as the
      // backend does. An ADD for one endpoint cannot authorize a broad REMOVE.
      const removalEndpoints = inventory.data.endpoints.filter(endpoint => queuePublicEndpointMatches(endpoint, data));
      if (removalEndpoints.length !== 1 || removalEndpoints[0].endpoint_id_masked !== addition.endpointMask) {
        return {ok: false, reason: "source_endpoint_selector_not_unique_or_mismatched"};
      }
      const sourceGroups = inventory.data.groups.filter(group => group?.name === data.group_name);
      if (sourceGroups.length !== 1 || !sourceGroups[0].group_id_masked) return {ok: false, reason: "source_group_selector_not_unique"};
      const requested = removal.deviceChange;
      if (requested && ((requested.source && sourceGroups[0].group_id_masked !== requested.source.group_id_masked)
          || (requested.destination && addition.groupMask !== requested.destination.group_id_masked)
          || (requested.endpoint && addition.endpointMask !== requested.endpoint.endpoint_id_masked))) {
        return {ok:false, reason:"device_selection_changed"};
      }
      if (sourceGroups[0].group_id_masked === addition.groupMask) return {ok: false, reason: "target_group_is_removal_target"};
      if (String(groups[0].name || "").toLowerCase() === String(data.group_name).toLowerCase()) return {ok: false, reason: "target_group_is_removal_target"};
      const present = inventory.data.members.some(member => member?.member_id_masked === addition.endpointMask
        && member?.group_id_masked === addition.groupMask);
      const sourceMask = sourceGroups[0].group_id_masked;
      return present ? {ok: true, sourceMask} : {ok: false, sourceMask, reason: "target_group_membership_not_verified"};
    }

    // A move is one user decision. Keep the two service receipts for diagnostics,
    // but verify both memberships on a fresh inventory before reporting success.
    async function observeQueueMoves(moves) {
      const previous = editorInventoryReport();
      const refresh = await runAction("refresh_inventory");
      const inventory = editorInventoryReport();
      const index = deviceInventory();
      if (!refresh?.ok || !refresh.observed || refresh.operation_ok !== true || !index || historicalInventory()
          || index.revision !== refresh.report_revision || queueReportIdentity(inventory) === queueReportIdentity(previous)) return;
      recordMoveMemberships(moves, index, inventory);
    }

    function recordMoveMemberships(moves, index, inventory) {
      for (const move of moves) {
        const {endpointMask, sourceMask, groupMask} = move;
        const assigned = index.assignments.get(endpointMask);
        const source = index.rooms.find(g => g.group_id_masked === sourceMask);
        const target = index.rooms.find(g => g.group_id_masked === groupMask);
        if (!assigned || !source || !target || source === target || source.name !== move.from || target.name !== move.to) continue;
        if (move.entity && !index.devices.some(e => e.endpoint_id_masked === endpointMask && e.entity_id === move.entity)) continue;
        const complete = [source, target].every(g => Number.isInteger(g.member_count)
          && inventory.data.members.filter(m => m.group_id_masked === g.group_id_masked).length === g.member_count);
        if (!complete) continue;
        move.membership = assigned.has(target) ? (assigned.has(source) ? "both" : "destination")
          : assigned.has(source) ? "source" : "neither";
      }
    }

    function describeQueueMove(move) {
      const detail = move.membership === "destination" ? "Stato attuale verificato. Il dispositivo è nella destinazione e non nella stanza di partenza."
        : move.membership === "both" ? "Il dispositivo risulta ancora in entrambe le stanze. Per completare lo spostamento, rimuovilo solo da «" + move.from + "»."
        : move.membership === "source" ? "Il dispositivo risulta soltanto nella stanza di partenza."
        : move.membership === "neither" ? "Il dispositivo non risulta in nessuna delle due stanze."
        : move.skipped ? "Destinazione non verificata. ASM non ha inviato la rimozione dalla stanza di partenza."
        : "Controlla entrambe le stanze prima di riprovare.";
      return move.label + " · " + move.from + " → " + move.to + " · "
        + (move.ok ? "Spostamento verificato." : "Esito iniziale incerto. " + detail);
    }

    function pendingDeviceReadback(last) {
      if (!last?.execute || last.results?.length !== 1) return null;
      const row = last.results[0];
      return !row.ok && !row.skipped && !row.readback && row.outcome === "unknown"
        && ["rename","add","remove"].includes(row.action?.deviceChange?.operation) ? row : null;
    }

    function renderQueueMoves() {
      const result = document.getElementById("queue-move-result");
      const check = document.getElementById("queue-check-rooms");
      if (!result || !check) return;
      const moves = state.lastQueueResult?.moves || [];
      result.hidden = !moves.length || (moves.every(m => m.ok) && state.lastQueueResult.results?.some(r => r.action.deviceChange));
      result.textContent = moves.map(describeQueueMove).join(" • ");
      const pending = moves.filter(m => !m.ok && m.membership !== "destination");
      result.className = "status " + (pending.length ? "warn" : "");
      const device = !state.selectedActions.size && pendingDeviceReadback(state.lastQueueResult);
      check.textContent = device ? "Ricontrolla il dispositivo" : "Rileggi le stanze";
      check.hidden = !device && !pending.some(m => m.sourceMask && m.groupMask && m.endpointMask);
      check.disabled = queueBusy || !!state.checkingMoves;
    }

    async function recheckQueueMoves() {
      const last = state.lastQueueResult;
      if (queueBusy || state.checkingMoves || !last) return;
      const device = !state.selectedActions.size && pendingDeviceReadback(last);
      const pending = (last.moves || []).filter(move => !move.ok && move.membership !== "destination");
      if (!pending.length && !device) return;
      state.checkingMoves = true;
      renderQueueMoves();
      try {
        for (const move of pending) delete move.membership;
        state.catalogRequested = true;
        if (device) {
          const matches = await verifyDeviceChange(device.action.deviceChange);
          if (state.lastQueueResult !== last) return;
          device.readback = matches;
          setStatus(matches ? "Dispositivo ricontrollato. Nessuna modifica inviata."
            : "Modifica non confermata. Controlla il dispositivo in Alexa prima di riprovare.", matches ? "" : "warn");
          return;
        }
        await observeQueueMoves(pending);
        if (state.lastQueueResult !== last) return;
        const complete = pending.every(move => move.membership);
        setStatus(complete ? "Stanze rilette. Nessuna modifica inviata." : "Rilettura incompleta. Verifica l’inventario.", complete ? "" : "bad");
      } catch (_) {
        setStatus("Rilettura non riuscita. Nessuna modifica inviata.", "bad");
      } finally {
        state.checkingMoves = false;
        renderQueueMoves();
        if (state.lastQueueResult === last) {
          renderDeviceReview([...state.selectedActions.values()]);
          if (state.view === "history") renderActivityStudio();
        }
      }
    }

    async function runQueuedActions(execute = false) {
      if (queueBusy) return;
      queueBusy = true;
      let cancelled = false;
      try {
        const field = document.getElementById("queue-confirm");
        if (field) {
          field.disabled = true;
          if (!execute) field.value = "";
        }
        const submit = document.getElementById("queue-execute");
        if (submit) submit.disabled = true;
        if (typeof refreshQueueSelectionControls === "function") refreshQueueSelectionControls();
        cancelled = await runReviewedQueue(execute) === "cancelled";
      } finally {
        queueBusy = false;
        if (sendingQueue) {
          sendingQueue = false;
          state.selectedActions.clear();
          queuePreviews.clear();
          state.interruptedQueue = state.queueWarning = "Esito incerto. Aggiorna l’elenco e verifica le modifiche prima di riprovare.";
        }
        if (deviceField("editor")) renderDeviceEditor();
        if (execute) document.getElementById("queue-confirm").value = "";
        if (typeof refreshQueueSelectionControls === "function") refreshQueueSelectionControls();
        const status = document.getElementById("queue-status");
        if (status?.classList) {
          renderActionQueue();
          if (cancelled && !state.queueWarning) {
            status.textContent = "Conferma annullata. Nessuna modifica inviata. " + status.textContent;
            if (state.queueFocused) setStatus("");
          }
          const result = deviceField("result");
          const group = document.getElementById("group-rename-review");
          const target = cancelled ? status : result && !result.hidden ? deviceField("review")
            : group && !group.hidden ? group : status;
          if (target?.getClientRects?.().length && (!document.activeElement || document.activeElement === document.body
              || document.activeElement.closest?.(".queue-panel, #queue-execute-dialog"))) {
            target.focus({preventScroll:true});
            target.scrollIntoView({block:"center"});
          }
        }
      }
    }

    async function runReviewedQueue(execute) {
      const selected = JSON.parse(JSON.stringify(Array.from(state.selectedActions.values())));
      const abort = () => {
        state.lastQueueResult = {execute, results: selected.map(action =>
          ({action, ok: false, skipped: true, error: "plan_or_preview_invalid"}))};
        setStatus("Piano o anteprima non validi. Controlla la selezione e ripeti Anteprima coda.", "bad");
      };
      if (!selected.length) {
        setStatus("Coda vuota", "bad");
        return;
      }
      const confirm = document.getElementById("queue-confirm").value;
      if (execute && confirm !== "EXECUTE") {
        setStatus("Per eseguire scrivi EXECUTE nel campo conferma", "bad");
        return;
      }
      const deviceChange = selected.find(a => a.deviceChange)?.deviceChange;
      if (deviceChange && (selected.some(a => !a.executeAllowed) || !deviceActionsMatch(selected, deviceChange))) return abort();
      if (!queueMatches(selected, execute)) return abort();
      if (execute && !(await confirmQueueExecute(selected))) {
        setStatus(state.queueWarning || "Applicazione annullata. Nessuna modifica inviata.", "warn");
        return "cancelled";
      }
      if (!queueMatches(selected, execute) || (execute && document.getElementById("queue-confirm").value !== "EXECUTE")) return abort();
      if (execute) startQueueSubmission();
      const dependencies = execute ? queueMembershipDependencies(selected) : new Map();
      const actions = execute ? orderQueueDependencies(selected, dependencies) : selected;
      const guardedAdditions = new Set([...dependencies.values()].flatMap(dependency => dependency.additions.map(action => action.id)));
      const additionResults = new Map(), moves = [];
      const results = [];
      let interrupted = "";
      for (const action of actions) {
        if (interrupted) {
          results.push({ok:false, skipped:true, error:interrupted, action});
          continue;
        }
        if (action.stale) {
          results.push({ok: false, skipped: true, error: "stale_action_not_in_current_plan", action});
          continue;
        }
        if (execute && !action.executeAllowed) {
          results.push({ok: false, skipped: true, error: "not_executable_from_panel", action});
          continue;
        }
        const dependency = dependencies.get(action.id);
        if (dependency) {
          const verified = dependency.blocked ? {ok: false, reason: dependency.blocked}
            : await verifyQueuedTargetMembership(additionResults.get(dependency.additions[0].id), action);
          if (!dependency.blocked) {
            const add = dependency.additions[0];
            const observed = additionResults.get(add.id);
            moves.push({addId:add.id, removeId:action.id, label:action.data.name || action.data.entity_id || "Dispositivo",
              from:action.data.group_name, to:add.data.group_name, entity:observed?.entity,
              endpointMask:observed?.endpointMask || action.deviceChange?.endpoint?.endpoint_id_masked,
              groupMask:observed?.groupMask || action.deviceChange?.destination?.group_id_masked,
              sourceMask:verified.sourceMask || action.deviceChange?.source?.group_id_masked});
          }
          if (!verified.ok) {
            results.push({ok: false, skipped: true, error: verified.reason, action});
            continue;
          }
        }
        const observeAddition = execute && guardedAdditions.has(action.id);
        const previous = observeAddition ? overviewReport(state.data, "add_endpoint_to_group") : null;
        try {
          const preview = validQueuePreview(action);
          if (!queueMatches(selected, false)
              || (execute && !preview)) {
            results.push({ok: false, skipped: true, error: "plan_or_preview_invalid", action});
            continue;
          }
          queuePreviews.delete(action.selection);
          const result = await runAction(action.service, action.data, {
            execute, confirmExecute: confirm, reload: true,
            planKey: action.executeAllowed ? action.planKey : null,
            previewToken: execute ? preview.token : undefined
          });
          const confirmed = result?.observed && result.operation_ok === true;
          let ok = !!confirmed, error = "";
          if (execute) {
            ok = ok && result.outcome === "executed";
            if (ok && action.service === "rename_group") {
              try { ok = await verifyRenamedGroup(action, result); } catch (_) { ok = false; }
              if (!ok) error = "group_rename_unverified";
            }
          }
          else if (action.executeAllowed) ok = rememberPreview(action, result);
          if (observeAddition) {
            const observation = queueObservedAddition(action, previous, overviewReport(state.data, "add_endpoint_to_group"), result);
            additionResults.set(action.id, observation);
            ok = observation.ok;
            error = observation.reason;
          }
          if (["ha_session_expired","alexa_session_expired","write_in_progress"].includes(result.error)) {
            interrupted = error = result.error;
          }
          const outcome = ok ? result.outcome : result.operation_ok === false ? result.outcome : "unknown";
          const message = error === "group_rename_unverified" ? "Verifica il nuovo nome nell’inventario prima di riprovare." : result.message;
          results.push({ok, observed: !!result.observed, outcome, error:error || result.error, action, message});
        } catch (err) {
          if (observeAddition) additionResults.set(action.id, {ok: false, reason: "target_group_add_failed_or_uncertain"});
          results.push({ok: false, action, outcome:"unknown", error: String(err)});
        }
      }
      if (execute && deviceChange && !interrupted) {
        let verified = false;
        try { verified = await verifyDeviceChange(deviceChange, moves); } catch (_) { /* Missing evidence. */ }
        if (!verified) for (const row of results) {
          if (row.ok) Object.assign(row, {ok:false, outcome:"unknown", error:"device_result_unverified"});
        }
        // A matching readback does not turn a lost or refused receipt into a successful write.
        const pending = pendingDeviceReadback({execute, results});
        if (verified && pending) pending.readback = true;
        document.getElementById("execute-controls").open = false;
      }
      const receipts = new Map(results.map(row => [row.action.id, row]));
      const pairedIds = new Set(moves.flatMap(move => [move.addId, move.removeId]));
      if (!interrupted && !deviceChange && moves.some(move => !receipts.get(move.removeId)?.skipped)) {
        try { await observeQueueMoves(moves); } catch (_) { /* Missing evidence. */ }
      }
      for (const move of moves) {
        const removal = receipts.get(move.removeId);
        move.skipped = !!removal?.skipped;
        move.ok = !!(receipts.get(move.addId)?.ok && removal?.ok && move.membership === "destination");
        if (!move.ok) {
          move.outcome = "unknown";
          if (removal?.ok) Object.assign(removal, {ok:false, outcome:"unknown", error:"move_result_unverified"});
        }
      }
      if (execute) {
        // Retire attempted mutations and their dependent removals together.
        // Never allow a partial move to be replayed as a standalone REMOVE.
        for (const row of results) {
          const action = row.action;
          if (!action.executeAllowed) continue;
          if (state.selectedActions.get(action.id)?.selection === action.selection) state.selectedActions.delete(action.id);
          queuePreviews.delete(action.selection);
        }
        if (!state.selectedActions.size && typeof restoreHeldSelections === "function") restoreHeldSelections();
      }
      state.lastQueueResult = {execute, generated_at: new Date().toISOString(), results, moves};
      if (sendingQueue) {
        sendingQueue = false;
        try { sessionStorage.removeItem(QUEUE_SENDING_KEY); } catch (_) {}
      }
      persistQueueState();
      if (interrupted) {
        queuePreviews.clear();
        setStatus(deviceErrors[interrupted], "bad");
        return;
      }
      try { await loadData(); }
      catch (_) {
        setStatus(execute ? "Esito incerto. Verifica lo stato su Alexa prima di riprovare."
          : "Connessione interrotta. Aggiorna l’elenco e ripeti l’anteprima.", "bad");
        return;
      }
      const decisions = [...results.filter(row => !pairedIds.has(row.action.id)), ...moves];
      const count = test => decisions.filter(test).length;
      const uncertain = count(row => row.outcome === "unknown");
      const skipped = count(row => row.outcome !== "unknown" && (row.skipped || ["skipped","blocked","unavailable"].includes(row.outcome)));
      const confirmed = count(row => row.ok);
      const failed = decisions.length - confirmed - skipped - uncertain;
      // The focused card already explains the outcome of this single decision.
      if (state.queueFocused && queueIntent(selected) && ((!failed && !uncertain && !skipped) || (execute && !state.selectedActions.size))
          && (deviceChange || selected[0].service === "rename_group")) {
        setStatus("");
        return;
      }
      setStatus((execute ? "Modifiche con riscontro " : "Anteprime verificate ") + confirmed
        + " · Incerte " + uncertain + " · Bloccate o saltate " + skipped + " · Fallite o parziali " + failed
        + (uncertain ? ". Controlla i report prima di riprovare." : ""), failed || uncertain || skipped ? "bad" : "");
    }

    document.querySelectorAll("[data-open-expert]").forEach(button => {
      button.addEventListener("click", () => {
        setView("tools");
        document.getElementById("tool-search")?.focus();
      });
    });

    document.querySelectorAll("[data-view]").forEach(button => {
      button.addEventListener("click", () => {
        const target = button.dataset.view;
        if (target) { setView(target); window.scrollTo({ top: 0, behavior: "smooth" }); }
      });
    });

    document.querySelectorAll("[data-open-proposals]").forEach(button => {
      button.addEventListener("click", () => openResolveItem({view: "actions", reportId: "detail-plans", scope: "plan"}));
    });
    document.querySelectorAll("[data-open-results]").forEach(button => {
      button.addEventListener("click", () => openResolveItem({view: "actions", reportId: "detail-apply", scope: "apply"}));
    });
    document.getElementById("rollback-report").addEventListener("change", event => {
      rollbackRequest++;
      document.getElementById("rollback-status").textContent = "";
      document.getElementById("rollback-preview").disabled = !event.target.value;
    });
    document.getElementById("rollback-preview").addEventListener("click", () => previewRollback().catch(err => setStatus(String(err), "bad")));

    async function runQuickAction(button, operation) {
      if (button.disabled) return;
      button.disabled = true;
      try { await operation(); }
      catch (err) { setStatus(String(err), "bad"); }
      finally { button.disabled = false; }
    }

    const systemLight = window.matchMedia("(prefers-color-scheme: light)");
    function syncSystemTheme() {
      document.documentElement.toggleAttribute("data-system-light", systemLight.matches);
    }
    syncSystemTheme();
    systemLight.addEventListener("change", syncSystemTheme);

    document.querySelectorAll("button[data-service]").forEach(button => {
      button.addEventListener("click", () => runQuickAction(button, () => {
        const service = button.dataset.service;
        const data = servicePayloadFor(service, button.dataset.preset, button.dataset.format);
        return runAction(service, data);
      }));
    });
    document.getElementById("device-clear-filters").addEventListener("click", clearDeviceFilters);
    document.getElementById("device-review-only").addEventListener("change", event => {
      state.deviceReviewOnly = event.target.checked;
      state.deviceSearchOffset = 0;
      renderGuidedWorklist();
    });
    initWorkspace();
    const guidedSearchInput = document.getElementById("guided-search");
    if (guidedSearchInput) guidedSearchInput.addEventListener("input", () => {
      state.guidedSelection = ""; state.deviceSearchOffset = 0; state.guidedSearch = guidedSearchInput.value; state.guidedShowAll = false; renderGuidedWorklist();
    });
    const toolSearchInput = document.getElementById("tool-search");
    if (toolSearchInput) {
      toolSearchInput.addEventListener("input", () => {
        state.toolSearch = toolSearchInput.value;
        renderToolControls();
        renderToolCards();
      });
    }
    document.getElementById("reload").addEventListener("click", event => runQuickAction(event.currentTarget, loadData));
    document.getElementById("history-diff-selected").addEventListener("click", runSelectedInventoryDiff);
    document.getElementById("queue-select-visible").addEventListener("click", () => selectPlanRows(false));
    document.getElementById("queue-select-filtered").addEventListener("click", () => selectPlanRows(true));
    document.getElementById("open-device-editor").addEventListener("click", () => showDeviceEditor(deviceField("editor").hidden));
    deviceField("find").addEventListener("click", () => {
      deviceField("pickers").hidden = false;
      deviceField("find").hidden = true;
      deviceField("search").focus();
    });
    deviceField("form").addEventListener("input", renderDeviceEditor);
    for (const [button, step] of [["prev",-1],["next",1]]) {
      deviceField(button).addEventListener("click", () => {
        state.devicePage += step;
        renderDeviceEditor();
      });
    }
    deviceField("form").addEventListener("submit", event => {
      event.preventDefault();
      const change = deviceProposal(deviceInventory());
      if (change) deviceRequest(change);
      else renderDeviceEditor();
    });
    deviceField("refresh").addEventListener("click", () => deviceRequest(null));
    deviceField("queue").addEventListener("click", openQueueReview);
    document.getElementById("editor-back").addEventListener("click", () => {
      const origin = state.editorOrigin;
      if (!origin || state.deviceBusy || queueBusy) return;
      if (origin.revision !== deviceInventory()?.revision) {
        openWorkspaceView("devices");
        setStatus("L’elenco è cambiato. Scegli di nuovo il dispositivo.", "warn");
        return;
      }
      state.homeDevice = origin;
      setView("dashboard");
      document.getElementById("device-edit")?.focus();
    });
    deviceField("return").addEventListener("click", () => {
      if (workspace.enabled) {
        openWorkspaceView("devices");
        return;
      }
      setView("actions");
      showDeviceEditor(true);
    });
    document.getElementById("open-group-rename").addEventListener("click", () => {
      setView("rooms");
      document.getElementById("group-rename").scrollIntoView({block:"start"});
      const select = document.getElementById("group-rename-source");
      (select.disabled ? document.getElementById("group-rename-refresh") : select).focus({preventScroll:true});
    });
    document.getElementById("group-rename-form").addEventListener("submit", prepareGroupRename);
    document.getElementById("group-rename-form").addEventListener("input", renderGroupRename);
    document.getElementById("queue-confirm").addEventListener("input", updateQueueConfirmation);
    document.getElementById("queue-resume").addEventListener("click", openQueueReview);
    document.getElementById("queue-group-return").addEventListener("click", () => document.getElementById("open-group-rename").click());
    document.getElementById("queue-show-plans").addEventListener("click", () => {
      document.getElementById("queue-confirm").value = "";
      setQueueFocus(false);
      state.planFilter = "all";
      render();
      const summary = document.querySelector("#detail-plans > summary");
      summary.focus({preventScroll:true});
      summary.scrollIntoView({block:"start"});
    });
    document.getElementById("group-rename-refresh").addEventListener("click", () => refreshRenameGroups().catch(() => setStatus("Lettura dei gruppi non riuscita.", "bad")));
    document.getElementById("queue-clear").addEventListener("click", () => {
      if (queueBusy) return;
      const editing = Array.from(state.selectedActions.values()).some(a => a.deviceChange);
      const group = state.queueFocused && queueIntent([...state.selectedActions.values()]) === "group";
      setQueueFocus(false);
      document.getElementById("queue-confirm").value = "";
      document.getElementById("execute-controls").open = false;
      state.selectedActions.clear();
      queuePreviews.clear();
      state.queueWarning = "";
      state.lastQueueResult = null;
      restoreHeldSelections();
      persistQueueState();
      render();
      if (editing) showDeviceEditor(true);
      else if (group && !state.selectedActions.size) document.getElementById("open-group-rename").click();
      setStatus("Bozza scartata. Nessuna modifica inviata." + (state.selectedActions.size ? " Bozza precedente ripristinata." : ""));
    });
    document.getElementById("queue-build-approved-yaml-plan").addEventListener("click", () => buildApprovedYamlPlanFromQueue().catch(err => setStatus(String(err), "bad")));
    document.getElementById("queue-build-approved-policy-plan").addEventListener("click", () => buildApprovedPolicyPlanFromQueue().catch(err => setStatus(String(err), "bad")));
    document.getElementById("queue-dry-run").addEventListener("click", () => runQueuedActions(false).catch(err => setStatus(String(err), "bad")));
    document.getElementById("queue-execute").addEventListener("click", () => runQueuedActions(true).catch(err => setStatus(String(err), "bad")));
    document.getElementById("discovery-dry-run").addEventListener("click", () => {
      const skillId = document.getElementById("discovery-skill-id").value.trim();
      if (!skillId) {
        setStatus("Inserisci lo Skill ID per simulare la ricerca.", "bad");
        return;
      }
      const data = {
        skill_id: skillId,
        skill_stage: document.getElementById("discovery-skill-stage").value || "LIVE",
        pams_partner_id: document.getElementById("discovery-pams-partner-id").value.trim()
      };
      runAction("start_discovery", data).catch(err => setStatus(String(err), "bad"));
    });
    document.addEventListener("visibilitychange", refreshQueueExpiry);
    function syncQueueTabs() {
      if (!forgetOtherTabDraft()) return;
      render();
      setStatus(state.queueWarning, "warn");
    }
    window.addEventListener("storage", event => {
      if (event.key === QUEUE_STORAGE_KEY || event.key === null) syncQueueTabs();
    });
    window.addEventListener("pageshow", () => {syncQueueTabs(); refreshQueueExpiry();});
    document.getElementById("queue-check-rooms").addEventListener("click", recheckQueueMoves);
    document.querySelectorAll("[data-open-queue]").forEach(button => button.addEventListener("click", openQueueReview));
    loadQueueState();
    document.getElementById("panel-retry").addEventListener("click", openPanel);
    openPanel();
"""


PANEL_MODULE = r"""// Home Assistant supplies the current session to this element. Give the
// embedded page a function for this integration's data and action routes.
class AlexaSurfaceManagerPanel extends HTMLElement {
  set hass(value) {
    if (this._frame && this._hass?.user?.id !== value?.user?.id) this._clear();
    this._hass = value;
    if (this._menu) this._menu.hass = value;
    this._mount();
    this._syncTheme();
  }

  _syncTheme() {
    // The HA profile may override the OS theme. Only copy the mode into
    // the same-origin frame, never the session or the whole theme object.
    const root = this._frame?.contentDocument?.documentElement;
    if (!root) return;
    const dark = this._hass?.themes?.darkMode;
    const mode = typeof dark === "boolean" ? (dark ? "dark" : "light") : "";
    if (mode && root.dataset.theme !== mode) root.dataset.theme = mode;
    if (!mode && root.dataset.theme) delete root.dataset.theme;
  }

  set narrow(value) {
    this._narrow = value;
    if (this._menu) this._menu.narrow = value;
  }

  connectedCallback() {
    this._mount();
  }

  disconnectedCallback() {
    this._clear();
  }

  _clear() {
    this._hass = undefined;
    this._frame = undefined;
    this._menu = undefined;
    this.shadowRoot?.replaceChildren();
  }

  _mount() {
    if (!this.isConnected || this._frame || !this._hass) return;
    const root = this.shadowRoot || this.attachShadow({mode: "open"});
    const style = document.createElement("style");
    style.textContent = `
      :host {display:flex; flex-direction:column; height:100%; min-height:0; color-scheme:light dark}
      header {display:flex; align-items:center; background:var(--app-header-background-color, var(--primary-background-color, Canvas));
        color:var(--app-header-text-color, var(--primary-text-color, CanvasText)); min-height:48px;
        font:500 20px/1.3 var(--ha-font-family-body, system-ui, sans-serif); gap:8px; padding-inline:8px}
      iframe {display:block; border:0; flex:1; min-height:0; width:100%}
    `;
    const header = document.createElement("header");
    this._menu = document.createElement("ha-menu-button");
    this._menu.hass = this._hass;
    this._menu.narrow = this._narrow;
    header.append(this._menu, "Alexa Surface Manager");
    const frame = this._frame = document.createElement("iframe");
    frame.title = "Alexa Surface Manager";
    frame.onload = () => {
      if (frame !== this._frame) return;
      const root = frame.contentDocument?.documentElement;
      if (root) root.dataset.sidebar = "true";
      this._syncTheme();
    };
    frame.asmFetch = (path, options = {}) => {
      const session = this._hass;
      if (frame !== this._frame || !this.isConnected || !session?.fetchWithAuth) {
        throw new Error("Apri Alexa Surface Manager dalla barra laterale di Home Assistant.");
      }
      const url = new URL(path, location.origin);
      if (url.origin !== location.origin || url.username || url.password || url.hash) {
        throw new Error("Indirizzo non valido.");
      }
      const method = options.method || "GET";
      const init = {method, signal: options.signal, redirect: "error"};
      if (method === "POST" && url.pathname === "/api/alexa_surface_manager/action" && !url.search) {
        init.headers = {"Content-Type": "application/json"};
        init.body = options.body;
      } else if (method !== "GET" || url.pathname !== "/api/alexa_surface_manager/panel-data") {
        throw new Error("Richiesta non valida.");
      }
      return session.fetchWithAuth(url.pathname + url.search, init);
    };
    frame.src = "/api/alexa_surface_manager/panel";
    root.append(style, header, frame);
  }
}

if (!customElements.get("alexa-surface-manager-panel")) {
  customElements.define("alexa-surface-manager-panel", AlexaSurfaceManagerPanel);
}
"""
