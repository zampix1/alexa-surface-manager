"""AlexaSurfaceManager panel styles."""

PANEL_CSS = """    :root {
      color-scheme: dark;
      --bg: #0e1821;
      --panel: #162430;
      --panel-2: #203443;
      --line: #354c5c;
      --field: #7993a5;
      --text: #f1f6fc;
      --muted: #b6c8d6;
      --accent: #60e2cf;
      --accent-soft: #173a40;
      --on-accent: #092824;
      --warn: #ffca78;
      --bad: #ff9a9f;
      --on-bad: #3e0a14;
      --ok: #80e6a8;
    }
    /* A profile setting outranks the OS, including on native form controls. */
    :root[data-theme="light"], :root:not([data-theme])[data-system-light] {
      color-scheme: light;
      --bg: #f3f6fa;
      --panel: #ffffff;
      --panel-2: #eaf0f6;
      --line: #ccd9e3;
      --field: #718392;
      --text: #142b40;
      --muted: #495f71;
      --accent: #006a62;
      --accent-soft: #dff4ef;
      --on-accent: #ffffff;
      --warn: #8a4800;
      --bad: #b22435;
      --on-bad: #ffffff;
      --ok: #156737;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      background: var(--bg);
      color: var(--text);
      accent-color: var(--accent);
      font: 14px/1.45 system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }
    header {
      position: static;
      background: var(--panel);
      border-bottom: 1px solid var(--line);
      padding: 14px 18px;
    }
    h1 { margin: 0 0 10px; font-size: 22px; font-weight: 650; letter-spacing: 0; }
    h2 { margin: 22px 0 10px; font-size: 16px; font-weight: 650; letter-spacing: 0; }
    button, select {
      border: 1px solid var(--line);
      background: var(--panel-2);
      color: var(--text);
      border-radius: 6px;
      padding: 7px 10px;
      font: inherit;
    }
    button { cursor: pointer; }
    button:hover:not(:disabled) { border-color: var(--accent); }
    button.primary {
      background: var(--accent); border: 1px solid var(--accent); color: var(--on-accent); font-weight: 650;
    }
    button.primary:hover:not(:disabled) {
      background: color-mix(in srgb, var(--accent) 84%, var(--text));
    }
    button.danger { border-color: var(--bad); color: var(--bad); }
    button.danger:hover:not(:disabled), #queue-execute-confirm { background: var(--bad); color: var(--on-bad); border-color: var(--bad); }
    #queue-execute-confirm { font-weight: 650; }
    input::placeholder, textarea::placeholder { color: var(--muted); opacity: 1; }
    a:focus-visible, button:focus-visible, select:focus-visible, input:focus-visible,
    [tabindex]:focus-visible {
      outline: 2px solid var(--accent);
      outline-offset: 2px;
    }
    .badge-mode {
      display: inline-block; padding: 1px 8px; border-radius: 999px;
      font-size: 11px; font-weight: 650; border: 1px solid var(--line);
    }
    .badge-dryrun { color: var(--muted); }
    .badge-execute { color: var(--bad); border-color: var(--bad); }
    .hashline {
      margin: 6px 0 0; padding: 4px 8px; border: 1px solid var(--line);
      border-radius: 6px; background: var(--panel-2);
      font: 12px/1.4 ui-monospace, SFMono-Regular, Menlo, monospace;
      color: var(--muted); word-break: break-all; user-select: all;
    }
    .hashline:empty { display: none; }
    .attention-banner { display: none; }
    .attention-banner.warn, .attention-banner.bad {
      display: block; margin: 8px 0 0; padding: 8px 12px; border-radius: 6px;
      font-size: 13px; font-weight: 600; border: 1px solid var(--line);
      background: var(--panel-2);
    }
    .attention-banner.warn { color: var(--warn); border-color: var(--warn); }
    .attention-banner.bad { color: var(--bad); border-color: var(--bad); }
    .task-landing { margin: 0 0 18px; }
    .landing-strip { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 12px; }
    .lchip { border: 1px solid var(--line); background: var(--panel-2); border-radius: 999px; padding: 5px 12px; font-size: 12px; }
    .lchip.ok { border-color: var(--ok); color: var(--ok); }
    .lchip.warn { border-color: var(--warn); color: var(--warn); }
    .lchip.bad { border-color: var(--bad); color: var(--bad); }
    .task-cards { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 14px; }
    .task-card { border: 1px solid var(--line); background: var(--panel); border-radius: 12px; padding: 16px; display: flex; flex-direction: column; gap: 10px; }
    .task-card h3 { margin: 0; font-size: 16px; }
    .task-card p { margin: 0; color: var(--muted); font-size: 13px; flex: 1; }
    .task-card button { align-self: flex-start; }
    .risk-badge { align-self: flex-start; font-size: 11px; font-weight: 700; letter-spacing: .03em; padding: 3px 9px; border-radius: 6px; text-transform: uppercase; }
    .risk-ro, .overview-badge.ok { background: var(--panel); color: var(--ok); }
    .risk-dry, .overview-badge.attenzione { background: var(--panel); color: var(--warn); }
    .risk-mut { background: var(--panel-2); color: var(--warn); }
    .risk-del, .overview-badge.critico { background: var(--panel); color: var(--bad); }
    .safe-apply-guide { border: 1px solid var(--line); background: var(--panel); border-radius: 12px; padding: 16px; margin: 0 0 18px; }
    .safe-apply-guide h2 { margin: 0 0 4px; font-size: 16px; }
    .guide-intro { margin: 0 0 12px; color: var(--muted); font-size: 13px; }
    .guide-steps { display: grid; grid-template-columns: repeat(auto-fill, minmax(180px, 1fr)); gap: 10px; }
    .guide-step { border: 1px solid var(--line); background: var(--panel-2); border-radius: 8px; padding: 10px; display: flex; flex-direction: column; gap: 6px; }
    .guide-step p { margin: 0; color: var(--muted); font-size: 12px; flex: 1; }
    .guide-step .gnum { color: var(--accent); font-weight: 700; font-size: 13px; }
    .guide-step.guide-exec { border-color: var(--bad); }
    .guide-step button { align-self: flex-start; }
    .hash-block { font-family: ui-monospace, monospace; background: var(--panel); border: 1px solid var(--line); border-radius: 6px; padding: 1px 6px; font-size: 11px; user-select: all; word-break: break-all; }
    .muted-note { color: var(--muted); font-size: 11px; }
    .quick-actions, .section-nav { margin: 4px 0; }
    .quick-actions > summary, .section-nav > summary { cursor: pointer; color: var(--muted); font-size: 13px; padding: 6px 0; }
    .quick-actions > .quickbar { margin-top: 6px; }
    .section-nav > .view-tabs { margin-top: 6px; }
    main { padding: 18px; }
    .toolbar, .filters { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
    .quickbar {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      align-items: center;
      margin-bottom: 8px;
    }
    .mode-bar {
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
      margin: 4px 0 10px;
    }
    .mode-bar button {
      min-height: 38px;
      padding: 0 16px;
      font-weight: 600;
    }
    .view-tabs {
      display: flex;
      gap: 6px;
      overflow-x: auto;
      padding: 2px 0 8px;
      scrollbar-width: thin;
    }
    .view-tabs button {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      white-space: nowrap;
      min-height: 34px;
    }
    .tab-count {
      display: inline-grid;
      place-items: center;
      min-width: 22px;
      height: 20px;
      padding: 0 6px;
      border-radius: 999px;
      background: var(--panel);
      color: var(--muted);
      font-size: 12px;
      font-weight: 700;
    }
    button.primary .tab-count {
      background: rgba(0, 0, 0, 0.16);
      color: inherit;
    }
    .metrics {
      display: grid;
      grid-template-columns: repeat(5, minmax(0, 1fr));
      gap: 10px;
      margin: 16px 0;
    }
    .metric {
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 10px 12px;
      min-height: 72px;
    }
    .metric .label { color: var(--muted); font-size: 12px; }
    .metric .value { margin-top: 4px; font-size: 26px; font-weight: 700; letter-spacing: 0; }
    .metric.ok .value { color: var(--ok); }
    .metric.warn .value { color: var(--warn); }
    .metric.bad .value { color: var(--bad); }
    .dashboard-focus {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
      gap: 12px;
      margin: 0 0 16px;
    }
    .workflow-card {
      display: grid;
      gap: 12px;
      align-content: space-between;
      min-height: 150px;
      border: 1px solid var(--line);
      border-radius: 8px;
      background: var(--panel);
      padding: 13px;
    }
    .workflow-card-head {
      display: flex;
      justify-content: space-between;
      gap: 12px;
      align-items: flex-start;
    }
    .workflow-card-title {
      margin: 0;
      font-size: 15px;
      font-weight: 700;
      letter-spacing: 0;
    }
    .workflow-card-state {
      font-size: 12px;
      font-weight: 750;
      letter-spacing: 0;
      text-transform: uppercase;
      white-space: nowrap;
    }
    .workflow-card.ok .workflow-card-state { color: var(--ok); }
    .workflow-card.warn .workflow-card-state { color: var(--warn); }
    .workflow-card.bad .workflow-card-state { color: var(--bad); }
    .workflow-card-value {
      font-size: 26px;
      line-height: 1;
      font-weight: 800;
      letter-spacing: 0;
    }
    .workflow-card.ok .workflow-card-value { color: var(--ok); }
    .workflow-card.warn .workflow-card-value { color: var(--warn); }
    .workflow-card.bad .workflow-card-value { color: var(--bad); }
    .workflow-card-detail {
      color: var(--muted);
      min-height: 38px;
      overflow-wrap: anywhere;
    }
    .workflow-card-actions {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 8px;
    }
    .workflow-card-actions button {
      width: 100%;
      min-width: 0;
      white-space: normal;
    }
    .workbench {
      display: grid;
      grid-template-columns: minmax(220px, 0.34fr) minmax(0, 1fr);
      gap: 14px;
      margin-bottom: 18px;
    }
    .workbench-master {
      border-right: 1px solid var(--line);
      padding-right: 14px;
    }
    .workbench-title {
      margin: 0;
      font-size: 18px;
      font-weight: 700;
      letter-spacing: 0;
    }
    .workbench-copy {
      margin: 6px 0 12px;
      color: var(--muted);
    }
    .workbench-count {
      display: flex;
      align-items: baseline;
      gap: 7px;
      margin-bottom: 12px;
    }
    .workbench-count strong {
      color: var(--warn);
      font-size: 30px;
      line-height: 1;
    }
    .priority-list {
      display: grid;
      gap: 8px;
    }
    .priority-item {
      border: 1px solid var(--line);
      border-radius: 8px;
      background: var(--panel);
    }
    .priority-item[open] { border-color: var(--field); }
    .priority-item > summary {
      display: grid;
      grid-template-columns: auto minmax(0, 1fr) auto;
      gap: 9px;
      align-items: center;
      cursor: pointer;
      list-style: none;
      padding: 10px 11px;
    }
    .priority-item > summary::-webkit-details-marker { display: none; }
    .priority-rank {
      color: var(--muted);
      font-size: 12px;
      font-weight: 750;
    }
    .priority-heading { min-width: 0; }
    .priority-title {
      display: block;
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
      font-weight: 700;
    }
    .priority-meta {
      display: block;
      overflow: hidden;
      color: var(--muted);
      font-size: 12px;
      text-overflow: ellipsis;
      white-space: nowrap;
    }
    .priority-body {
      display: grid;
      gap: 8px;
      border-top: 1px solid var(--line);
      padding: 10px 11px;
    }
    .priority-detail { color: var(--muted); overflow-wrap: anywhere; }
    .priority-entity { overflow-wrap: anywhere; }
    .priority-body button { justify-self: start; }
    .workbench-empty {
      border: 1px dashed var(--line);
      border-radius: 8px;
      color: var(--muted);
      padding: 18px;
      text-align: center;
    }
    .report-detail {
      border: 1px solid var(--line);
      border-radius: 8px;
      background: var(--panel);
      margin-top: 12px;
    }
    .report-detail > summary {
      display: flex;
      justify-content: space-between;
      gap: 12px;
      align-items: center;
      cursor: pointer;
      list-style: none;
      padding: 12px 14px;
      font-weight: 700;
    }
    .report-detail > summary::-webkit-details-marker { display: none; }
    .report-detail > summary::before {
      content: "+";
      color: var(--accent);
      width: 16px;
    }
    .report-detail[open] > summary::before { content: "-"; }
    .report-detail-title { flex: 1; }
    .detail-count {
      color: var(--muted);
      font-size: 12px;
      font-weight: 650;
    }
    .report-detail-body {
      border-top: 1px solid var(--line);
      padding: 0 12px 12px;
    }
    .report-detail-body > h2 { margin-top: 14px; }
    .voice-overview {
      border: 1px solid var(--line);
      border-radius: 8px;
      background: var(--panel);
      padding: 12px;
      margin-bottom: 16px;
    }
    .voice-overview.dashboard-mode {
      display: grid;
      grid-template-columns: minmax(260px, 0.9fr) minmax(320px, 1.4fr);
      gap: 12px;
      align-items: stretch;
    }
    .voice-overview-head {
      display: flex;
      justify-content: space-between;
      gap: 12px;
      align-items: flex-start;
      margin-bottom: 12px;
    }
    .voice-overview.dashboard-mode .voice-overview-head {
      margin: 0;
      padding-right: 12px;
      border-right: 1px solid var(--line);
    }
    .voice-title {
      margin: 0;
      font-size: 18px;
      font-weight: 700;
      letter-spacing: 0;
    }
    .voice-file {
      color: var(--muted);
      font-size: 12px;
      word-break: break-all;
      margin-top: 3px;
    }
    .voice-state {
      font-size: 24px;
      font-weight: 750;
      letter-spacing: 0;
      text-align: right;
      white-space: nowrap;
    }
    .voice-actions {
      display: grid;
      gap: 8px;
      justify-items: end;
    }
    .voice-state.ok { color: var(--ok); }
    .voice-state.warn { color: var(--warn); }
    .voice-state.bad { color: var(--bad); }
    .voice-overview-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
      gap: 8px;
      margin-bottom: 10px;
    }
    .voice-overview.dashboard-mode .voice-overview-grid {
      margin: 0;
      grid-template-columns: repeat(3, minmax(92px, 1fr));
    }
    .voice-stat {
      border: 1px solid var(--line);
      border-radius: 6px;
      padding: 8px 9px;
      background: var(--panel);
      min-height: 58px;
    }
    .voice-stat .label { color: var(--muted); font-size: 12px; }
    .voice-stat .value { margin-top: 2px; font-size: 22px; font-weight: 700; }
    .voice-stat.ok .value { color: var(--ok); }
    .voice-stat.warn .value { color: var(--warn); }
    .voice-stat.bad .value { color: var(--bad); }
    .voice-focus {
      display: grid;
      gap: 6px;
      margin-top: 10px;
    }
    .voice-focus-row {
      display: grid;
      grid-template-columns: minmax(170px, max-content) minmax(0, 1fr) 64px;
      gap: 8px;
      align-items: center;
      border-top: 1px solid var(--line);
      padding-top: 7px;
    }
    .voice-focus-row .tag { white-space: nowrap; }
    .voice-focus-row .detail {
      color: var(--muted);
      min-width: 0;
      overflow-wrap: anywhere;
    }
    .voice-focus-row .count {
      text-align: right;
      font-weight: 650;
    }
    .voice-next {
      display: grid;
      gap: 7px;
      margin-top: 12px;
      border-top: 1px solid var(--line);
      padding-top: 10px;
    }
    .voice-overview.dashboard-mode .voice-next {
      grid-column: 1 / -1;
      margin-top: 0;
    }
    .voice-next-title {
      color: var(--muted);
      font-size: 12px;
      font-weight: 650;
    }
    .voice-next-actions {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
      gap: 8px;
    }
    .voice-next-actions button {
      width: 100%;
      min-height: 36px;
      white-space: normal;
      text-align: left;
      overflow-wrap: anywhere;
    }
    .status { min-height: 24px; color: var(--muted); margin-top: 8px; }
    .status.bad { color: var(--bad); }
    .status.ok { color: var(--ok); }
    .status.warn { color: var(--warn); }
    .table-wrap { overflow: auto; border: 1px solid var(--line); border-radius: 8px; background: var(--panel); }
    table { width: 100%; border-collapse: collapse; min-width: 980px; }
    th, td { border-bottom: 1px solid var(--line); padding: 8px 9px; text-align: left; vertical-align: top; }
    th { position: sticky; top: 0; background: var(--panel); color: var(--muted); font-size: 12px; font-weight: 650; }
    tr:last-child td { border-bottom: 0; }
    code { color: var(--accent); word-break: break-word; }
    .tag { display: inline-block; border: 1px solid var(--line); border-radius: 999px; padding: 2px 7px; color: var(--muted); }
    .tag.ok { color: var(--ok); border-color: currentColor; }
    .tag.warn { color: var(--warn); border-color: currentColor; }
    .tag.bad { color: var(--bad); border-color: currentColor; }
    .muted { color: var(--muted); }
    .file { color: var(--muted); margin: 8px 0 0; word-break: break-all; }
    input[type="text"], textarea {
      border: 1px solid var(--line);
      background: var(--panel-2);
      color: var(--text);
      border-radius: 6px;
      padding: 7px 10px;
      font: inherit;
    }
    textarea {
      width: 100%;
      min-height: 120px;
      margin-top: 10px;
      font-family: ui-monospace, SFMono-Regular, Consolas, "Liberation Mono", monospace;
      font-size: 12px;
    }
    .queue-panel {
      border: 1px solid var(--line);
      border-radius: 8px;
      background: var(--panel);
      padding: 12px;
      margin: 12px 0;
    }
    .queue-panel input[type="text"] { width: 180px; }
    #group-rename { scroll-margin-top: 80px; }
    #group-rename h2, #group-rename-review { margin: 0 0 8px; font-size: 16px; }
    #group-rename-review { overflow-wrap: anywhere; white-space: pre-line; font-weight: 600; }
    #group-rename-form { display: flex; flex-wrap: wrap; align-items: end; gap: 12px; }
    #group-rename-form label { display: grid; gap: 6px; flex: 1 1 220px; min-width: 0; }
    #group-rename-form input, #group-rename-form select { min-width: 0; width: 100%; min-height: 40px; box-sizing: border-box; }
    #group-rename-hint { margin-bottom: 0; }
    .device-tools { margin-bottom: 10px; }
    #device-editor, #device-review { scroll-margin-top: 85px; overflow-wrap: anywhere; }
    #device-editor { padding: clamp(12px, 2vw, 22px); }
    #device-editor .toolbar { justify-content: space-between; }
    .device-fields { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 240px), 1fr)); gap: 12px; }
    .device-fields label { display: grid; gap: 6px; min-width: 0; font-weight: 600; }
    .device-fields input, .device-fields select { width: 100%; min-width: 0; min-height: 42px; font-weight: 400; }
    #device-current, #device-review { padding: 12px; background: var(--panel-2); border-inline-start: 3px solid var(--accent); border-radius: 6px; margin: 14px 0; white-space: pre-line; }
    #device-review { font-weight: 600; }
    #device-review.bad { border-color: var(--bad); }
    #device-review.verified { border-color: var(--ok); }
    #device-result { margin-bottom: 12px; }
    #device-hint { white-space: pre-line; }
    .device-filter { align-items: end; grid-template-columns: minmax(0, 1fr) auto; }
    .device-filter .device-toggle { display: flex; align-items: center; gap: 8px; min-height: 42px; cursor: pointer; }
    .device-toggle input { width: 18px; min-height: 18px; margin: 0; accent-color: var(--accent); }
    #device-duplicate-count { border-radius: 12px; background: var(--panel-2); padding: 2px 9px; white-space: nowrap; }
    .device-pages { margin: 10px 0; }
    #device-duplicate-info { color: var(--warn); margin: 8px 0; }
    @media (max-width: 620px) {
      .device-filter { grid-template-columns: minmax(0, 1fr); gap: 4px; }
      .device-pages { margin-top: 0; }
    }
    @media (max-width: 540px) {
      #group-rename-form label, #group-rename-form button { flex-basis: 100%; }
    }
    .execute-dialog {
      border: 1px solid var(--line);
      border-radius: 8px;
      background: var(--panel);
      color: var(--text);
      width: min(680px, calc(100vw - 28px));
      padding: 16px;
    }
    .execute-dialog::backdrop { background: rgba(0, 0, 0, 0.72); }
    .execute-dialog h2 { margin-top: 0; }
    #guided-devices[hidden], #queue-select-filtered[hidden], #queue-check-rooms[hidden] {display: none;}
    #queue-move-result, #guided-devices {overflow-wrap: anywhere;}
    #guided-devices .guided-object {width: 100%; margin: 4px 0;}
    #room-read-list {max-height: 55vh; overflow-y: auto; overflow-wrap: anywhere;}
    #room-read-list li {margin: 6px 0;}
    .execute-dialog .toolbar { justify-content: flex-end; margin-top: 12px; }
    .approval-wizard {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
      gap: 8px;
      margin-top: 10px;
    }
    .approval-wizard.hidden { display: none; }
    .approval-item {
      border: 1px solid var(--line);
      border-radius: 6px;
      background: var(--panel);
      padding: 8px;
      min-height: 58px;
    }
    .approval-item .label {
      color: var(--muted);
      font-size: 12px;
    }
    .approval-item .value {
      font-size: 18px;
      font-weight: 650;
      margin-top: 2px;
      word-break: break-word;
    }
    .approval-item.ok .value { color: var(--ok); }
    .approval-item.warn .value { color: var(--warn); }
    .approval-item.bad .value { color: var(--bad); }
    .approval-detail-wrap {
      margin-top: 10px;
      max-height: 220px;
      overflow: auto;
      border: 1px solid var(--line);
      border-radius: 8px;
    }
    .approval-detail-wrap.hidden { display: none; }
    .approval-detail-table {
      min-width: 760px;
      font-size: 12px;
    }
    .approval-detail-table th { top: 0; }
    .action-panel {
      border: 1px solid var(--line);
      border-radius: 8px;
      background: var(--panel);
      padding: 12px;
      margin: 12px 0;
    }
    .history-diff-panel {
      border: 1px solid var(--line);
      border-radius: 8px;
      background: var(--panel);
      padding: 12px;
      margin: 12px 0;
    }
    .form-grid {
      display: grid;
      grid-template-columns: minmax(280px, 2fr) minmax(120px, 0.7fr) minmax(220px, 1.2fr) auto;
      gap: 10px;
      align-items: end;
    }
    .field {
      display: flex;
      flex-direction: column;
      gap: 5px;
      color: var(--muted);
      font-size: 12px;
      font-weight: 650;
    }
    .field input,
    .field select {
      width: 100%;
      box-sizing: border-box;
    }
    .history-diff-grid {
      display: grid;
      grid-template-columns: minmax(220px, 1fr) minmax(220px, 1fr) auto;
      gap: 10px;
      align-items: end;
    }
    .checkbox-cell { text-align: center; }
    .checkbox-cell input { width: 18px; height: 18px; }
    section + section { margin-top: 24px; }
    .view-hidden { display: none !important; }
    @media (max-width: 900px) {
      .table-wrap {
        overflow: visible;
        border: 0;
        background: transparent;
      }
      .table-wrap table {
        min-width: 0;
      }
      .table-wrap thead {
        display: none;
      }
      .table-wrap tbody {
        display: grid;
        gap: 8px;
      }
      .table-wrap tr {
        display: block;
        border: 1px solid var(--line);
        border-radius: 8px;
        background: var(--panel);
        padding: 6px 0;
      }
      .table-wrap td {
        display: grid;
        grid-template-columns: minmax(96px, 0.36fr) minmax(0, 1fr);
        overflow-wrap: anywhere;
        gap: 8px;
        border-bottom: 0;
        padding: 6px 10px;
        align-items: start;
      }
      .table-wrap td::before {
        content: attr(data-label);
        color: var(--muted);
        font-size: 11px;
        font-weight: 700;
      }
      .table-wrap td[colspan] { display: block; }
      .table-wrap td[colspan]::before { content: none; }
      .table-wrap td:empty {
        display: none;
      }
      .table-wrap .checkbox-cell {
        text-align: left;
      }
      .table-wrap button {
        width: fit-content;
        max-width: 100%;
      }
    }
    @media (max-width: 720px) {
      header, main { padding-left: 10px; padding-right: 10px; }
      h1 { font-size: 20px; }
      button, select { padding: 8px; }
      .form-grid { grid-template-columns: 1fr; }
      header { padding-top: 10px; padding-bottom: 10px; }
      h1 { margin-bottom: 8px; }
      .history-diff-grid { grid-template-columns: 1fr; }
      .quickbar {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 6px;
      }
      .view-tabs {
        margin-left: -2px;
        margin-right: -2px;
        padding-bottom: 7px;
      }
      .view-tabs button {
        padding: 7px 9px;
      }
      .quickbar button {
        min-width: 0;
        white-space: normal;
      }
      .dashboard-focus {
        grid-template-columns: 1fr;
        gap: 8px;
      }
      .workbench { grid-template-columns: 1fr; gap: 10px; }
      .workbench-master {
        border-right: 0;
        border-bottom: 1px solid var(--line);
        padding: 0 0 10px;
      }
      .workbench-copy { margin-bottom: 8px; }
      .workbench-count { margin-bottom: 0; }
      .priority-item > summary { grid-template-columns: auto minmax(0, 1fr); }
      .priority-item > summary .tag { grid-column: 2; width: fit-content; }
      .report-detail > summary { padding: 11px 10px; }
      .report-detail-body { padding: 0 8px 8px; }
      .workflow-card {
        min-height: 0;
        padding: 10px;
      }
      .workflow-card-actions {
        grid-template-columns: 1fr;
      }
      .voice-overview-head {
        display: grid;
        grid-template-columns: 1fr;
      }
      .voice-overview.dashboard-mode {
        display: block;
      }
      .voice-overview.dashboard-mode .voice-overview-head {
        display: grid;
        grid-template-columns: minmax(0, 1fr) auto;
        gap: 8px;
        align-items: start;
        border-right: 0;
        border-bottom: 0;
        padding-right: 0;
        padding-bottom: 0;
        margin-bottom: 8px;
      }
      .voice-overview.dashboard-mode .voice-overview-grid {
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 6px;
      }
      .voice-overview.dashboard-mode .voice-title {
        font-size: 16px;
      }
      .voice-overview.dashboard-mode .voice-file {
        font-size: 11px;
      }
      .voice-overview.dashboard-mode .voice-stat {
        min-height: 46px;
        padding: 6px 7px;
      }
      .voice-overview.dashboard-mode .voice-stat .label {
        font-size: 11px;
      }
      .voice-overview.dashboard-mode .voice-stat .value {
        font-size: 18px;
      }
      .voice-overview.dashboard-mode .voice-next {
        margin-top: 8px;
        padding-top: 8px;
      }
      .voice-overview.dashboard-mode .voice-next-actions {
        display: flex;
        overflow-x: auto;
        gap: 6px;
      }
      .voice-overview.dashboard-mode .voice-next-actions button {
        flex: 0 0 150px;
        min-height: 34px;
        padding: 7px 8px;
      }
      .voice-actions { justify-items: end; gap: 5px; }
      .voice-actions button { padding: 6px 8px; }
      .voice-state { text-align: right; font-size: 19px; }
      .voice-focus-row {
        grid-template-columns: 1fr;
        align-items: start;
      }
      .voice-focus-row .count { text-align: left; }
      .voice-next-actions { grid-template-columns: 1fr; }
      .status {
        min-height: 18px;
        margin-top: 6px;
        font-size: 12px;
      }
    }
    .tutorial { border: 1px solid var(--line); background: var(--panel); border-radius: 12px; padding: 4px 16px; margin: 0 0 16px; }
    .tutorial > summary { cursor: pointer; padding: 12px 0; font-weight: 650; }
    .tutorial-intro { color: var(--muted); margin: 4px 0 10px; }
    .guided-steps { margin: 0 0 10px; padding-left: 20px; display: grid; gap: 6px; }
    .guided-steps li { line-height: 1.5; }
    .step-link { border: 1px solid var(--line); background: var(--panel-2); color: var(--text); border-radius: 6px; padding: 2px 8px; font: inherit; font-size: 12px; cursor: pointer; }
    .step-link:hover { border-color: var(--accent); }
    .tutorial-warn { border-top: 1px solid var(--line); padding-top: 8px; margin-bottom: 8px; }
    .tutorial-warn p { margin: 3px 0; color: var(--warn); font-size: 13px; }
    /* N6-C1 simplified overview */
    .overview { display: flex; flex-direction: column; gap: 10px; max-width: 1000px; }
    .overview-hero { border: 1px solid var(--line); border-left: 4px solid var(--muted); background: var(--panel); border-radius: 12px; padding: 18px 20px; }
    .overview-hero.ok { border-left-color: var(--ok); }
    .overview-hero.attenzione { border-left-color: var(--warn); }
    .overview-hero.critico { border-left-color: var(--bad); }
    .overview-hero.stale { border-left-color: var(--muted); }
    .overview-badge { display: inline-block; font-size: 12px; font-weight: 800; letter-spacing: .05em; padding: 3px 10px; border-radius: 999px; margin-bottom: 8px; }
    .overview-badge, .risk-badge { border: 1px solid currentColor; background: color-mix(in srgb, currentColor 7%, var(--panel)); }
    .overview-badge.stale { background: var(--panel-2); color: var(--muted); }
    .overview-title { margin: 4px 0 6px; font-size: 22px; }
    .overview-sentence { margin: 0 0 10px; color: var(--text); font-size: 15px; line-height: 1.45; }
    .overview-meta { color: var(--muted); font-size: 13px; margin-bottom: 14px; }
    .overview-hero-actions { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; }
    .link-button { border: none; background: none; color: var(--accent); font: inherit; font-size: 14px; cursor: pointer; padding: 6px 2px; }
    .link-button:hover { text-decoration: underline; }
    .overview-recs { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 12px; }
    .overview-rec { display: flex; flex-direction: column; gap: 8px; border: 1px solid var(--line); background: var(--panel); border-radius: 12px; padding: 14px 16px; }
    .overview-rec-title { margin: 0; font-size: 16px; }
    .overview-rec-explain { margin: 0; color: var(--muted); font-size: 13px; line-height: 1.4; flex: 1; }
    .overview-rec button.primary { align-self: flex-start; }
    .overview-more { justify-self: start; }
    .overview-metrics { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 10px; }
    .overview-metric { border: 1px solid var(--line); background: var(--panel-2); border-radius: 10px; padding: 10px 12px; }
    .overview-metric .label { color: var(--muted); font-size: 12px; }
    .overview-metric .value { font-size: 24px; font-weight: 700; margin-top: 2px; }
    .overview-metric.warn .value { color: var(--warn); }
    .overview-metric.bad .value { color: var(--bad); }
    .overview-help { border: 1px solid var(--line); border-radius: 10px; padding: 6px 14px; }
    .overview-help summary { cursor: pointer; font-weight: 600; padding: 6px 0; }
    .overview-help-list { margin: 6px 0 10px; padding-left: 18px; color: var(--text); font-size: 13px; line-height: 1.55; }
    @media (max-width: 720px) {
      .overview-recs { grid-template-columns: 1fr; }
      .overview-metrics { grid-template-columns: repeat(2, 1fr); }
    }
    .resolve-groups { display: grid; gap: 14px; margin-bottom: 18px; }
    .resolve-intro { margin: 0; color: var(--muted); font-size: 13px; }
    .resolve-group { border: 1px solid var(--line); background: var(--panel); border-radius: 12px; padding: 14px 16px; min-width: 0; }
    .resolve-group h2 { margin: 0; font-size: 17px; }
    .resolve-copy { margin: 4px 0 8px; font-size: 13px; }
    .resolve-count { color: var(--muted); font-size: 12px; margin-bottom: 10px; }
    .resolve-empty { color: var(--muted); font-size: 13px; border: 1px dashed var(--line); border-radius: 8px; padding: 10px 12px; }
    .resolve-row { border: 1px solid var(--line); background: var(--panel-2); border-radius: 10px; padding: 10px 12px; margin-bottom: 8px; min-width: 0; }
    .resolve-row-head { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
    .resolve-row-title { margin: 0; font-size: 14px; font-weight: 650; overflow-wrap: anywhere; }
    .resolve-row-object { margin-top: 2px; font-size: 13px; font-weight: 600; color: var(--accent); overflow-wrap: anywhere; }
    .resolve-row-desc { margin: 4px 0 0; color: var(--muted); font-size: 13px; line-height: 1.4; overflow-wrap: anywhere; }
    .resolve-row-action { margin: 4px 0 0; font-size: 13px; }
    .resolve-row-controls { margin-top: 8px; }
    .resolve-toggle { margin-top: 4px; }
    .tech-details { margin-top: 8px; font-size: 12px; color: var(--muted); min-width: 0; }
    .tech-details > summary { cursor: pointer; font-size: 12px; color: var(--muted); }
    .tech-details-list { display: grid; grid-template-columns: minmax(90px, max-content) minmax(0, 1fr); gap: 2px 10px; margin: 6px 0 2px; font-size: 12px; }
    .tech-details-list dt { color: var(--muted); }
    .tech-details-list dd { margin: 0; min-width: 0; }
    .tech-details-list code { font-size: 11px; overflow-wrap: anywhere; word-break: break-all; }
    .tech-row.hidden { display: none; }
    .tech-row > td { background: var(--panel-2); }
    .tech-toggle { margin-left: 6px; font-size: 11px; }
    .plan-group-heading td { background: var(--panel-2); font-weight: 650; font-size: 13px; }
    .plan-group-toggle td { text-align: left; }
    .detail-open-hint { margin-left: auto; color: var(--accent); font-size: 12px; font-weight: 600; }
    .execute-controls { border: 1px solid var(--line); border-radius: 8px; padding: 6px 10px; margin-top: 8px; }
    .execute-controls > summary { cursor: pointer; font-size: 13px; color: var(--muted); }
    @media (max-width: 720px) {
      .resolve-row-head { align-items: flex-start; }
      .tech-details-list { grid-template-columns: 1fr; }
    }
    .metrics.metrics-stacked { display: block; }
    .metrics-grid {
      display: grid;
      grid-template-columns: repeat(5, minmax(0, 1fr));
      gap: 10px;
    }
    .metrics-tech { margin-top: 10px; }
    .metrics-tech > summary { cursor: pointer; font-size: 13px; color: var(--muted); }
    .metrics-tech .metrics-grid { margin-top: 10px; }
    .advanced-tools { margin: 16px 0; }
    .advanced-tools-intro { color: var(--muted); margin: 4px 0 12px; }
    .tool-controls { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; margin-bottom: 14px; }
    .tool-controls input[type="search"] {
      flex: 1 1 260px;
      min-width: 200px;
      max-width: 420px;
      background: var(--panel);
      color: var(--text);
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 8px 10px;
      font-size: 14px;
    }
    #tool-count { flex-basis: 100%; font-size: 12px; }
    .tool-groups { display: flex; flex-direction: column; gap: 10px; }
    .tool-group {
      border: 1px solid var(--line);
      border-radius: 10px;
      background: var(--panel);
      padding: 8px 12px;
    }
    .tool-group > summary {
      cursor: pointer;
      display: flex;
      align-items: baseline;
      gap: 10px;
      flex-wrap: wrap;
    }
    .tool-group-title { font-weight: 650; font-size: 15px; }
    .tool-group-count { color: var(--muted); font-size: 12px; }
    .tool-group-desc { margin: 6px 0 0; font-size: 13px; }
    .tool-group-mut { border-color: var(--bad); }
    .tool-group-mut .tool-group-title::before { content: "⚠ "; }
    .tool-cards {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(270px, 1fr));
      gap: 10px;
      margin-top: 10px;
    }
    .tool-card {
      display: flex;
      flex-direction: column;
      gap: 6px;
      border: 1px solid var(--line);
      border-radius: 10px;
      background: var(--panel-2);
      padding: 10px 12px;
      min-width: 0;
    }
    .tool-card-mut { border-color: var(--bad); }
    .tool-card-head { display: flex; justify-content: space-between; gap: 8px; align-items: flex-start; }
    .tool-card-title { font-weight: 650; font-size: 14px; min-width: 0; }
    .tool-card-head .risk-badge { flex-shrink: 0; }
    .tool-card-desc { margin: 0; font-size: 13px; color: var(--muted); }
    .tool-card-meta { margin-top: auto; font-size: 13px; color: var(--muted); }
    .tool-card-meta summary { cursor: pointer; }
    .tool-card-meta[open] summary { margin-bottom: 6px; }
    .tool-card-meta code { font-size: 11px; color: var(--muted); overflow-wrap: anywhere; word-break: break-all; }
    .tool-card-foot { display: flex; }
    .tool-availability { margin: 0; font-size: 12px; font-style: italic; }
    @media (min-width: 1900px) {
      .tool-cards { grid-template-columns: repeat(5, minmax(0, 1fr)); }
    }
    @media (max-width: 1100px) {
      .metrics, .metrics-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); }
    }
    @media (max-width: 720px) {
      .metrics, .metrics-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
      .tool-controls input[type="search"] { max-width: none; }
    }
    @media (max-width: 460px) {
      .metrics, .metrics-grid { grid-template-columns: 1fr; }
    }

    [hidden] { display: none !important; }
    body[data-starting] main,
    body[data-starting] header > :not(.workspace-title),
    body[data-starting] .workspace-title > :not(h1) { display:none !important; }
    #panel-start {
      max-width: 36rem; margin: clamp(16px, 6vh, 60px) auto; padding: 20px;
      border: 1px solid var(--line); border-radius: 12px; background: var(--panel);
    }
    #panel-start h2 { margin: 0; font-size: 19px; }
    #panel-start p { line-height: 1.55; }
    #panel-retry { min-height: 44px; }
    @media (max-width: 620px) { #panel-start { margin: 16px 12px; } }
    .overview { max-width: 1180px; margin: 0 auto; }
    .overview-path { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; padding: 0; margin: 18px 0 28px; list-style: none; }
    .overview-path li { border-top: 2px solid var(--line); padding: 12px 0; }
    .overview-path b, .overview-path span { display: block; }
    .overview-path span { color: var(--muted); margin-top: 5px; font-size: 13px; }
    .guided-worklist { display: grid; grid-template-columns: minmax(230px, 1fr) minmax(0, 2fr); gap: 18px; align-items: start; }
    .guided-object-list { display: grid; gap: 8px; }
    .guided-object { text-align: left; padding: 12px; background: var(--panel); }
    .guided-object strong, .guided-object span { display: block; overflow-wrap: anywhere; }
    .guided-object span { color: var(--muted); margin-top: 4px; font-size: 13px; }
    .guided-object[aria-pressed="true"] { border: 2px solid var(--accent); padding: 11px; }
    .guided-object-detail { padding: 20px; background: var(--panel); border: 1px solid var(--line); border-radius: 10px; overflow-wrap: anywhere; }
    .guided-object-detail h3 { margin-top: 0; }
    .guided-proposal { border-top: 1px solid var(--line); padding-top: 10px; margin-top: 15px; }
    .guided-proposal h4 { margin: 8px 0; }
    .guided-proposal button { display: block; margin: 12px 0 6px; max-width: 100%; white-space: normal; }
    button:disabled { opacity: .55; cursor: default; }
    .functional-evidence { margin: 30px 0 20px; }
    .functional-evidence-list { border: 1px solid var(--line); border-radius: 10px; overflow: hidden; }
    .functional-evidence-row { display: grid; grid-template-columns: minmax(210px, 1fr) minmax(0, 2fr); gap: 18px; padding: 14px 18px; background: var(--panel); border-top: 1px solid var(--line); }
    .functional-evidence-row:first-child { border-top: 0; }
    .functional-evidence-row small { display: block; color: var(--muted); margin-top: 5px; }
    .functional-evidence-row p { color: var(--muted); margin: 5px 0 0; }
    .functional-evidence-row.failed > div:last-child > strong { color: var(--bad); }
    .overview-count-details { color: var(--muted); margin: 25px 0; }
    .overview-count-details summary { cursor: pointer; }
    .muted { color: var(--muted); }
    @media (max-width: 750px) {
      .overview-path { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px 16px; }
      .guided-worklist, .functional-evidence-row { grid-template-columns: minmax(0, 1fr); }
      .guided-object-detail { padding: 16px; }
      header { padding: 12px; }
      main { padding: 12px; }
    }

    .guided-search-label { display: block; font-weight: 600; margin: 10px 0 0; }
    .guided-search { width: min(100%, 520px); padding: 10px 12px; border: 1px solid var(--line); border-radius: 6px; background: var(--panel); color: var(--text); font: inherit; }

    /* One catalogue. Only the three mode switches follow a narrow viewport. */
    #status[hidden], #attention-banner:empty, .quick-actions[hidden] { display: none; }
    #status { overflow-wrap: anywhere; min-height: 0; }
    .path-help, .evidence-help { padding: 12px 0; border-bottom: 1px solid var(--line); }
    .path-help > summary, .evidence-help > summary, .review-guide > summary,
    .catalog-filters > summary, #discovery-form > summary { cursor: pointer; font-weight: 600; }
    .review-guide[open] > summary, .catalog-filters[open] > summary { margin-bottom: 10px; }
    .catalog-filters { padding: 8px 0; }
    .catalog-filters .filters { margin: 10px 0; }
    .tool-card, .guided-worklist > *, .tool-controls, .tool-group { min-width: 0; }
    .guided-object-list { max-height: 60vh; overflow-y: auto; }
    .guided-object-detail, #execute-controls, .report-detail, #discovery-form { scroll-margin-top: 68px; }
    #discovery-form[open] summary { padding-bottom: 12px; }
    #tool-search, .guided-search { min-height: 42px; }
    :focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; }
    @media (max-width: 760px) {
      header { display: contents; }
      header h1 { font-size: 17px; margin: 10px 12px 2px; }
      .mode-bar {
        position: sticky; top: 0; z-index: 20; margin: 0; padding: 7px 10px;
        background: var(--bg); display: grid; grid-template-columns: auto auto minmax(0, 1fr);
        border-bottom: 1px solid var(--line); gap: 5px;
      }
      .mode-bar button { padding: 5px 8px; font-size: 13px; min-height: 40px; white-space: normal; }
      header .attention-banner, header .section-nav, header #status { margin: 6px 12px; overflow-wrap: anywhere; }
      .section-nav .view-tabs { display: flex; flex-wrap: wrap; gap: 4px; }
      .guided-object-list { max-height: 40vh; }
      .guided-object-detail, .overview-hero { padding: 14px; }
      .overview-title { font-size: 20px; }
      .tool-controls, .tool-controls input, .catalog-filters { width: 100%; }
      .guided-worklist, .tool-cards { grid-template-columns: minmax(0, 1fr); }
      .advanced-tools, .action-panel, .safe-apply-guide { overflow-wrap: anywhere; }
    }
    /* Home Assistant light and dark palette, one reading path and a shared comparison grid. */
    #home-content { display: grid; grid-template-columns: minmax(0, 1fr); gap: 14px; }
    #guided-start, #device-card { overflow-wrap: anywhere; min-width: 0; scroll-margin-top: 68px; }
    #guided-start { display: grid; gap: 10px 22px; background: var(--panel); padding: 20px 22px;
      border: 1px solid var(--line); border-radius: 12px; }
    #guided-start.home-ready { background: linear-gradient(110deg, var(--accent-soft), var(--panel) 70%); }
    #guided-start.home-ready { grid-template-columns: minmax(0,1fr) auto; align-items: center; }
    #guided-start > p, #guided-start > details { grid-column: 1 / -1; margin: 0; }
    #guided-start h2, #device-card h2 { font-size: clamp(20px, 2vw, 25px); margin: 0; line-height: 1.25; letter-spacing: -.02em; }
    #device-card h2 { margin-top: 16px; }
    #guided-start p, #device-card p { margin: 5px 0; max-width: 75ch; }
    .start-track { display: flex; grid-column: 1 / -1; padding: 0; list-style: none; gap: 16px; margin: 0 0 6px; counter-reset: step; }
    .start-track li { flex: 1; border-top: 3px solid var(--line); padding-top: 9px; color: var(--muted); font-size: 13px; }
    .start-track li::before { counter-increment: step; content: counter(step) ". "; }
    .start-track [aria-current], .start-track .done { color: var(--accent); border-color: var(--accent); font-weight: 650; }
    .start-track .done::before { content: "✓ "; }
    .home-info { color: var(--muted); font-size: 13px; }
    .home-info summary { width: fit-content; color: var(--accent); cursor: pointer; font-weight: 600; padding: 4px 0; }
    .home-actions { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
    .home-actions button, .home-actions a, #device-back { min-height: 40px; }
    .home-actions a { display: inline-flex; align-items: center; color: var(--accent); font-weight: 600; margin-right: 6px; }
    #device-browser .device-tools { display: grid; grid-template-columns: minmax(0,1fr) auto auto; align-items: center; gap: 8px 18px; margin-top: 8px; }
    #device-browser .device-tools > label:first-child { grid-column: 1 / -1; font-weight: 650; font-size: 16px; }
    #device-browser .guided-search { width: 100%; }
    #guided-search, #tool-search, #room-studio select, #workspace-filters select {
      border-color: var(--field); border-radius: 8px; background-color: var(--panel);
    }
    #guided-search, #tool-search {
      min-height: 44px; padding-inline-start: 39px;
      background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23758996' stroke-width='2'%3E%3Ccircle cx='10' cy='10' r='7'/%3E%3Cpath d='M15 15l6 6'/%3E%3C/svg%3E");
      background-repeat: no-repeat; background-size: 19px; background-position: 12px center;
    }
    #device-clear-filters:disabled { opacity: 1; color: var(--muted); }
    #device-browser .device-filter { display: flex; gap: 6px; align-items: center; cursor: pointer; min-height: 40px; }
    #device-browser .device-filter input[type="checkbox"] { width: 18px; height: 18px; margin: 0; accent-color: var(--accent); }
    #workspace-filters { grid-column: 1 / -1; grid-row: 3; }
    #queue-status:focus, #device-review:focus, #group-rename-review:focus { outline: 2px solid var(--accent); outline-offset: 3px; }
    #queue-status, #device-review, #group-rename-review, #device-editor, #studio-results, #device-card-title { scroll-margin-block: 70px; }
    #guided-devices { scroll-margin-top: 64px; }
    #guided-devices h2 { font-size: 14px; color: var(--muted); margin: 18px 0 8px; }
    #guided-devices .guided-object { display: grid; grid-template-columns: minmax(0, 1fr) auto; margin: 0;
      padding: 13px 16px; border-radius: 0; border: 1px solid var(--line); align-items: center; column-gap: 12px; }
    #guided-devices .guided-object + .guided-object { border-top: 0; }
    #guided-devices .guided-object:first-of-type { border-radius: 9px 9px 0 0; }
    #guided-devices .guided-object:last-of-type { border-radius: 0 0 9px 9px; }
    #guided-devices .guided-object:only-of-type { border-radius: 9px; }
    #guided-devices .guided-object:hover { background: var(--panel-2); }
    #guided-devices .guided-object:focus-visible { position: relative; z-index: 1; }
    #guided-devices .guided-object span { margin-top: 2px; grid-column: 1; }
    #guided-devices .guided-object .device-open { grid-column: 2; grid-row: 1 / span 3; color: var(--accent); font-weight: 600; }
    #guided-devices .guided-object .device-warning, .home-warning { color: var(--warn); }
    #guided-devices .home-actions, #device-card .home-actions { margin-top: 14px; }
    .device-comparison { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); margin: 16px 0 10px;
      border-radius: 12px; border: 1px solid var(--line); background: var(--panel); }
    .device-comparison > section { margin: 0; padding: 18px 22px; }
    .device-comparison section + section { border-left: 1px solid var(--line); }
    .device-comparison h3 { margin: 0 0 14px; font-size: 17px; color: var(--accent); }
    .device-comparison dl { margin: 0; }
    .device-comparison dt { color: var(--muted); font-size: 13px; margin-top: 10px; }
    .device-comparison dd { font-weight: 600; margin: 1px 0 0; }
    @media (max-width: 840px) {
      #guided-start, #guided-start.home-ready, .device-comparison { grid-template-columns: minmax(0,1fr); }
      #guided-start, .device-comparison > section { padding: 15px; }
      .start-track { gap: 9px; }
      .device-comparison section + section { border: 0; border-top: 1px solid var(--line); }
      #device-browser .device-tools { grid-template-columns: minmax(0, 1fr) auto; gap: 5px; font-size: 13px; }
      #device-browser .guided-search { grid-column: 1 / -1; }
      #device-browser .device-filter { overflow-wrap: anywhere; }
      #device-browser .workspace-filters { margin: 4px 0; }
      .history-diff-grid { grid-template-columns: minmax(0, 1fr); }
      .history-diff-panel, .history-diff-panel .field, .history-diff-panel select { min-width: 0; max-width: 100%; overflow-wrap: anywhere; }
      #guided-devices .guided-object { padding: 12px; }
      #guided-devices .guided-object .device-open { grid-column: 1; grid-row: auto; margin-top: 5px; }
      .home-actions button { min-height: 44px; }
    }

    .workspace-title, .workspace-links, .workspace-filters {
      display:flex; flex-wrap:wrap; align-items:center; gap:10px;
    }
    .workspace-title { justify-content:space-between; margin-bottom:8px; }
    .workspace-title h1, .workspace-links h2 { margin:0; }
    /* The HA sidebar already displays the application name above the frame. */
    :root[data-sidebar] body:not([data-starting]) .workspace-title h1 {
      position:absolute; width:1px; height:1px; padding:0; margin:-1px; overflow:hidden; clip-path:inset(50%); white-space:nowrap;
    }
    #workspace-nav { display:grid; grid-template-columns:repeat(5,auto); gap:4px; max-width:760px; }
    #workspace-nav button {
      display:flex; align-items:center; justify-content:center; gap:7px; color:var(--muted);
      padding:10px 7px; border:0; border-radius:8px; background:transparent; min-width:0; min-height:44px; font-weight:600;
    }
    #workspace-nav svg { width:19px; height:19px; flex:none; fill:none; stroke:currentColor; stroke-width:1.9; stroke-linejoin:round; stroke-linecap:round; }
    #workspace-nav button:hover { color:var(--text); background:var(--panel-2); }
    #workspace-nav button[aria-current] { color:var(--accent); background:var(--accent-soft); box-shadow:inset 0 -3px currentColor; }
    @media (min-width: 961px) {
      :root[data-sidebar] body[data-space]:not([data-space=""]) header {
        display:grid; grid-template-columns:minmax(0,1fr) auto; gap:0 12px; align-items:center;
        padding:10px max(18px, (100% - 1180px)/2);
      }
      :root[data-sidebar] #workspace-nav { grid-row:1; grid-column:1; }
      :root[data-sidebar] .workspace-title { grid-row:1; grid-column:2; justify-content:flex-end; margin-bottom:0; }
      header > :is(#attention-banner,#status) { grid-column:1 / -1; }
    }
    body[data-space]:not([data-space=""]) main { max-width:1216px; margin-inline:auto; }
    #room-studio > h2, #activity-studio h2, #workspace-device-tools h2 { font-size:20px; margin-top:0; }
    #room-studio .studio-controls { padding:16px; border:1px solid var(--line); background:var(--panel); border-radius:12px; }
    #room-studio .studio-controls label { font-weight:600; }
    #room-studio .studio-controls select { font-weight:400; }
    #room-studio .studio-line strong { font-size:15px; }
    .workspace-links button, .overview-hero-actions button { min-height:40px; }
    @media (max-width: 960px) {
      :root[data-sidebar] .workspace-title { justify-content:flex-end; margin:0 12px; }
      #workspace-toggle { min-height:36px; }
    }
    body[data-space]:not([data-space=""]) .section-nav,
    body[data-space="home"] #guided-start[data-first="true"] ~ :is(.path-help,.evidence-help,.overview-count-details),
    body[data-space="home"] #device-browser:not([data-searching]) #guided-devices,
    body[data-space="devices"] #home-content > :not(#device-browser, #workspace-device-tools, #guided-start),
    body[data-space="devices"] #guided-start.home-ready:has(~ #device-browser:not([hidden])),
    body[data-space="rooms"] #resolve-groups { display:none; }
    .workspace-panel, .workspace-links { margin:0 0 16px; }
    .workspace-filters { margin:10px 0; align-items:end; }
    .workspace-filters label:not(.device-filter) { display:grid; gap:4px; min-width:0; color:var(--muted); }
    .workspace-filters select { max-width:100%; min-height:40px; }
    #workspace-shortcuts, #workspace-directory { flex:1 0 100%; margin:0; }
    #workspace-directory summary { padding:10px 0; font-weight:600; cursor:pointer; }
    #workspace-index { display:grid; gap:16px; grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr)); }
    #workspace-index section { min-width:0; margin:0; padding:0; }
    #workspace-index h3 { margin:8px 0; }
    #workspace-index button { display:block; width:100%; background:transparent; text-align:left; border:0; border-radius:0; border-top:1px solid var(--line); padding:10px 0; }
    #workspace-index button:hover { color:var(--accent); }
    #workspace-index small { display:block; color:var(--muted); }
    .tool-card:focus, #workspace-nav button:focus-visible { outline:2px solid var(--accent); outline-offset:2px; }
    .tool-requirement { font-size:13px; margin:4px 0; }
    .workspace-links h2 { margin-right:auto; }
    #composite-lights { flex:1 0 100%; min-width:0; }
    #composite-lights summary { cursor:pointer; padding:10px 0; font-weight:600; }
    .light-observation { padding:12px 0; border-top:1px solid var(--line); overflow-wrap:anywhere; }
    .light-observation p, .light-observation h3 { margin:4px 0; }
    .light-reading { display:flex; flex-wrap:wrap; gap:8px; align-items:center; justify-content:space-between; }
    @media (max-width:640px) {
      .workspace-title { gap:3px; margin:10px 12px 4px; }
      .workspace-title h1 { font-size:16px; margin:0; }
      #workspace-toggle { padding:8px 0; font-size:13px; }
      #workspace-nav { gap:0; position:sticky; top:0; background:var(--panel); z-index:12; border-block:1px solid var(--line); }
      #workspace-nav button { flex-direction:column; gap:3px; border-radius:0; font-size:clamp(12px,3.5vw,14px); padding:8px 0; }
      #room-studio .studio-controls { padding:12px; }
      .workspace-filters label { flex:1 0 100%; }
      .workspace-links h2 { width:100%; }
    }
    @media (max-width: 760px), (pointer: coarse) {
      body :is(input:not([type=checkbox],[type=radio]),select,textarea) { font-size:16px; min-width:0; max-width:100%; }
      #guided-search, #tool-search, #room-studio select, #workspace-filters select { font-size:16px; }
      .workspace-links button, .overview-hero-actions button, .home-actions a { min-height:44px; }
    }
    @media (max-width: 480px) {
      #guided-start .home-actions { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); }
      #guided-start .home-actions > :is(.primary, a, :only-child, :nth-last-child(1):nth-child(2)) { grid-column:1/-1; }
      #guided-start .home-actions button { padding-inline:5px; white-space:normal; }
      #guided-start .home-actions a { justify-content:center; }
    }

    #room-studio { min-width:0; overflow-wrap:anywhere; }
    #room-studio .studio-controls { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1.3fr) auto; gap:12px; align-items:end; }
    #room-studio .studio-controls label { display:grid; gap:6px; min-width:0; }
    #room-studio select { width:100%; min-width:0; min-height:44px; }
    #room-studio button { min-height:44px; }
    #room-studio .studio-note { font-size:.94em; line-height:1.55; color:var(--muted); }
    #room-studio .studio-line { display:flex; align-items:flex-start; justify-content:space-between; gap:10px; padding:14px 0; border-top:1px solid var(--line); }
    #room-studio .studio-line > div { min-width:0; }
    #room-studio .studio-line button { flex:none; white-space:nowrap; }
    #room-studio .studio-line details { margin:6px 0 0; }
    #room-studio .studio-line summary { cursor:pointer; font-size:.92em; }
    #room-studio .studio-warning { border-left:3px solid var(--warn, #b7791f); margin:7px 0; padding:2px 9px; font-size:.95em; }
    #studio-results h3 { margin:20px 0 10px; }
    @media (max-width:680px) {
      #room-studio .studio-controls { grid-template-columns:minmax(0,1fr); gap:8px; }
    }

    #activity-studio:not([hidden]) {
      display: grid;
      grid-template-columns: minmax(0, 3fr) minmax(290px, 2fr);
      gap: 20px;
      overflow-wrap: anywhere;
      margin-bottom: 20px;
    }
    #activity-studio .activity-actions { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }
    #activity-studio h2 { margin: 0 auto 0 0; }
    #activity-studio p { margin: 6px 0 12px; }
    #activity-studio aside { padding-inline-start: 20px; border-inline-start: 1px solid var(--line); }
    #activity-studio h3 { margin: 20px 0 0; }
    #activity-studio h3:first-child { margin-top: 0; }
    #activity-studio ol { list-style: none; padding: 0; margin: 10px 0; }
    #activity-studio li {
      padding: 4px 12px;
      border-inline-start: 3px solid var(--line);
      margin: 0 0 14px;
      line-height: 1.45;
    }
    #activity-studio li[data-category="review"] { border-color: var(--warn); }
    #activity-studio li[data-category="changes"] { border-color: var(--accent); }
    #activity-studio strong { display: block; }
    #activity-studio li button, #activity-studio details { margin-top: 8px; }
    #activity-studio button, #activity-studio select { max-width: 100%; white-space: normal; }
    @media (max-width: 820px) {
      #activity-studio:not([hidden]) { grid-template-columns: minmax(0, 1fr); }
      #activity-studio aside { padding: 14px 0 0; border: 0; border-top: 1px solid var(--line); }
    }

    #light-plan {width:min(760px,94vw);max-height:90dvh;overflow:auto;overflow-wrap:anywhere;line-height:1.45}
    #light-plan h3 {margin:16px 0 8px;padding-top:12px;border-top:1px solid var(--line);font-size:16px}
    #light-plan .light-fields {display:grid;grid-template-columns:repeat(auto-fit,minmax(min(230px,100%),1fr));gap:12px;margin-bottom:8px}
    #light-plan .field {display:grid;grid-template-columns:minmax(0,1fr);gap:4px;min-width:0;font-size:14px;color:var(--text)}
    #light-plan input[type=text], #light-plan select, #light-plan textarea {min-width:0;width:100%;box-sizing:border-box;background:var(--panel-2);color:var(--text);font-weight:400}
    #light-plan details {margin:12px 0}
    #light-plan summary {cursor:pointer;color:var(--accent)}
    #light-plan fieldset {margin:12px 0;border:1px solid var(--line);min-width:0}
    #light-plan fieldset label {display:inline-flex;align-items:center;gap:4px;padding:6px 12px 6px 0}
    #light-plan p {margin:8px 0 12px}
    #light-capabilities {display:grid;grid-template-columns:repeat(auto-fit,minmax(min(170px,100%),1fr));gap:6px;margin-bottom:12px}
    #light-capabilities div {background:var(--panel-2);padding:8px 12px;border-radius:8px}
    #light-capabilities strong {display:block}
    #light-warnings {padding:10px 12px 10px 28px;border-inline-start:3px solid var(--warn);background:var(--panel-2)}
    #light-warnings:empty, #light-plan .light-result:empty {display:none}
    #light-plan .light-result {margin-top:14px;padding-inline-start:12px;border-inline-start:3px solid var(--accent)}
    #light-plan .light-result:focus {outline:2px solid var(--accent);outline-offset:3px}

    /* A direct review uses the same controls and dialog as the full plan. */
    #insight-help { margin: 0 14px 12px; max-width: 72ch; }
    #insight-filter-menu { margin-block: 8px; }
    #insight-filter-menu summary { padding: 10px 0; cursor: pointer; }
    #insight-summary .muted { grid-column: 1 / -1; margin: 0; max-width: 70ch; }
    main[data-insights] #resolve-groups,
    main[data-editing] > :is(#resolve-groups, #detail-plans, #detail-apply),
    main[data-editing] #safe-apply-guide > :is(.device-tools, details),
    main[data-queue-focus] > :not(#detail-plans),
    main[data-queue-focus] #detail-plans > summary,
    main[data-queue-focus] #detail-plans > .report-detail-body > :not(.queue-panel, dialog) {display:none}
    main[data-queue-focus] #detail-plans {
      max-width: 680px; margin:clamp(12px,4vw,36px) auto; background:none; border:0;
    }
    main[data-queue-focus] #detail-plans > .report-detail-body {border:0;padding:0}
    main[data-queue-focus] .queue-panel {margin:0;padding:clamp(14px,3vw,26px)}
    .queue-heading {display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap}
    .queue-heading h2 {margin:0;font-size:19px;line-height:1.25}
    .queue-panel, .execute-dialog, #device-hint {overflow-wrap:anywhere;min-width:0}
    .queue-panel .toolbar:not(:has(> button:not([hidden]))) {display:none}
    .queue-panel .toolbar, .queue-panel > button {margin:10px 0}
    .queue-panel button, .execute-dialog button {min-height:42px}
    .queue-panel button.link-button {padding:0;min-height:32px}
    #device-review {font-weight:400;line-height:1.45;padding:14px 16px}
    .change-name {font-size:17px}
    .change-source {display:block;font-size:12px;margin:2px 0 12px}
    .change-line {display:grid;grid-template-columns:minmax(65px,32%) 1fr;gap:8px;padding:7px 0;border-top:1px solid var(--line)}
    #device-review p {margin:8px 0}
    .change-outcome {display:block;color:var(--accent);margin-top:8px}
    #device-review.bad .change-outcome {color:var(--bad)}
    #device-review.verified .change-outcome {color:var(--ok)}
    #queue-status:empty {display:none}
    #queue-status {margin-top:10px}
    #queue-confirm {font:600 16px/1.35 ui-monospace,monospace;letter-spacing:1px;max-width:100%;min-height:42px}
    #queue-confirm[aria-invalid="true"] {border-color:var(--warn)}
    #queue-confirm-note {font-size:13px;margin:0}
    .execute-controls {padding:12px 14px}
    .execute-controls > summary {font-weight:650;font-size:15px;color:var(--text)}
    .execute-controls label {display:block;margin:10px 0 0}
    .queue-list, .execute-dialog ol, .execute-dialog ul {
      margin:12px 0; padding:0 12px 0 34px; max-height:min(34vh,300px); overflow:auto;
      border:1px solid var(--line);border-radius:8px;background:var(--panel-2);
    }
    .queue-list li, .execute-dialog li {padding:10px 0;margin:0}
    .queue-list li + li, .execute-dialog li + li {border-top:1px solid var(--line)}
    .queue-list li::marker, .execute-dialog ol li::marker {color:var(--accent);font-weight:700}
    .queue-line-note {display:block;color:var(--muted);font-size:12px}
    #queue-excluded {color:var(--muted);font-size:13px}
    .execute-dialog {width:min(550px,calc(100vw - 28px));padding:clamp(16px,3vw,24px);max-height:90dvh}
    .execute-dialog h2 {font-size:20px;line-height:1.3}
    #device-find {margin:0 0 8px;padding-inline:0}
    #queue-resume {margin-inline-start:auto;border-color:var(--accent)}
    #group-rename-review {margin:12px 0;padding:14px;background:var(--panel-2);border-inline-start:3px solid var(--accent)}
    #group-rename-review:focus-visible {outline:2px solid var(--accent)}
    #queue-execute:disabled {background:var(--panel-2);border-color:var(--line);color:var(--muted);opacity:1}
    #device-hint {white-space:pre-line}
    @media (max-width:540px) {
      .queue-heading h2 {font-size:18px}
      .queue-heading {gap:4px}
      .execute-controls .toolbar {display:grid;grid-template-columns:minmax(0,1fr)}
      .queue-panel #queue-confirm {width:100%}
      .queue-panel .queue-actions > button, .execute-dialog button {flex:1 1 auto}
      .queue-panel button, .execute-dialog button {min-height:44px}
    }
"""
