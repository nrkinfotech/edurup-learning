import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Automations | Communications | Edurup Learning</title>
  <link rel="icon" type="image/png" href="assets/logo.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">

  <style>
    :root {
      --bg-sidebar: #0B132B;
      --bg-body: #F4F7FC;
      --card-bg: #FFFFFF;
      --border: #E2E8F0;
      --border-light: #F1F5F9;
      --text-main: #0F172A;
      --text-muted: #64748B;
      --text-sub: #94A3B8;
      --primary: #2563EB;
      --primary-hover: #1D4ED8;
      --primary-light: #EFF6FF;
      --success: #16A34A;
      --success-light: #DCFCE7;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    body {
      background: var(--bg-body);
      color: var(--text-main);
      display: flex;
      min-height: 100vh;
      overflow-x: hidden;
    }

    main.main-content {
      flex: 1;
      display: flex;
      flex-direction: column;
      min-width: 0;
      background: var(--bg-body);
    }

    /* ---------------- TOP NAVBAR ---------------- */
    .top-header {
      background: #FFFFFF;
      height: 68px;
      padding: 0 28px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-bottom: 1px solid var(--border);
      position: sticky;
      top: 0;
      z-index: 40;
    }

    .header-left { display: flex; align-items: center; gap: 16px; }

    .mobile-toggle-btn {
      display: none;
      background: none;
      border: 1px solid var(--border);
      border-radius: 8px;
      width: 38px;
      height: 38px;
      font-size: 16px;
      color: var(--text-main);
      cursor: pointer;
      align-items: center;
      justify-content: center;
    }

    .search-bar-wrap { position: relative; width: 440px; max-width: 100%; }
    .search-bar-wrap i {
      position: absolute;
      left: 15px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-sub);
      font-size: 14px;
    }
    .search-bar-wrap input {
      width: 100%;
      padding: 10px 16px 10px 42px;
      border: 1px solid #E2E8F0;
      border-radius: 10px;
      font-size: 13.5px;
      background: #F1F5F9;
      color: var(--text-main);
      outline: none;
    }

    .header-right { display: flex; align-items: center; gap: 18px; }
    .header-icon-btn {
      position: relative;
      width: 40px;
      height: 40px;
      border-radius: 50%;
      border: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: center;
      color: var(--text-muted);
      cursor: pointer;
      background: #FFFFFF;
    }
    .notif-dot {
      position: absolute;
      top: 8px;
      right: 9px;
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: #EF4444;
      border: 2px solid #FFFFFF;
    }

    .user-profile {
      display: flex;
      align-items: center;
      gap: 10px;
      cursor: pointer;
      padding: 4px 8px;
      border-radius: 10px;
    }

    .user-avatar {
      width: 38px;
      height: 38px;
      border-radius: 50%;
      background: linear-gradient(135deg, #6366F1, #4F46E5);
      color: #FFFFFF;
      font-weight: 700;
      font-size: 13px;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .user-info { line-height: 1.25; }
    .user-info .name { font-size: 13.5px; font-weight: 700; color: var(--text-main); }
    .user-info .role { font-size: 11px; font-weight: 500; color: var(--text-muted); }

    /* ---------------- PAGE CONTENT ---------------- */
    .page-content {
      padding: 18px 26px 48px;
      max-width: 1580px;
      margin: 0 auto;
      width: 100%;
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    .breadcrumbs {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 12.5px;
      color: var(--text-muted);
      font-weight: 500;
    }

    .breadcrumbs a {
      color: var(--text-muted);
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 5px;
    }

    .breadcrumbs .sep { font-size: 10px; color: var(--text-sub); }
    .breadcrumbs .current { color: var(--primary); font-weight: 600; }

    /* Header Row */
    .page-header-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      flex-wrap: wrap;
    }

    .page-title-box {
      display: flex;
      align-items: flex-start;
      gap: 12px;
    }

    .page-icon-badge {
      width: 38px;
      height: 38px;
      border-radius: 10px;
      background: #EFF6FF;
      color: #2563EB;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 18px;
      flex-shrink: 0;
      margin-top: 2px;
    }

    .page-title-text h1 {
      font-size: 22px;
      font-weight: 800;
      color: var(--text-main);
      letter-spacing: -0.02em;
      line-height: 1.2;
    }

    .page-title-text p {
      font-size: 13px;
      color: var(--text-muted);
      margin-top: 4px;
    }

    .btn-primary {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      padding: 10px 18px;
      background: var(--primary);
      color: #FFFFFF;
      font-size: 13px;
      font-weight: 700;
      border-radius: 10px;
      border: none;
      cursor: pointer;
      box-shadow: 0 4px 12px rgba(37, 99, 235, 0.25);
    }

    /* ---------------- 6 KPI CARDS ROW ---------------- */
    .kpi-grid {
      display: grid;
      grid-template-columns: repeat(6, 1fr);
      gap: 12px;
    }

    @media (max-width: 1360px) {
      .kpi-grid { grid-template-columns: repeat(3, 1fr); }
    }

    @media (max-width: 768px) {
      .kpi-grid { grid-template-columns: repeat(2, 1fr); }
    }

    .kpi-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 13px 14px;
      display: flex;
      align-items: center;
      gap: 11px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .kpi-icon-box {
      width: 40px;
      height: 40px;
      border-radius: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 16px;
      flex-shrink: 0;
    }

    .kpi-blue { background: #DBEAFE; color: #2563EB; }
    .kpi-green { background: #DCFCE7; color: #16A34A; }
    .kpi-amber { background: #FEF3C7; color: #D97706; }
    .kpi-rose { background: #FFE4E6; color: #E11D48; }

    .kpi-body { min-width: 0; }
    .kpi-val {
      font-size: 17px;
      font-weight: 800;
      color: var(--text-main);
      line-height: 1.15;
    }
    .kpi-lbl {
      font-size: 11px;
      font-weight: 600;
      color: var(--text-muted);
      margin-top: 2px;
    }
    .kpi-pill {
      display: inline-block;
      margin-top: 3px;
      padding: 1px 7px;
      border-radius: 5px;
      font-size: 10px;
      font-weight: 700;
    }
    .kp-green { background: #DCFCE7; color: #15803D; }
    .kp-amber { background: #FEF3C7; color: #B45309; }
    .kp-purple { background: #F3E8FF; color: #7C3AED; }

    /* ---------------- SUB-NAV 6 TABS ---------------- */
    .subnav-tabs {
      display: grid;
      grid-template-columns: repeat(6, 1fr);
      gap: 10px;
    }

    @media (max-width: 1100px) {
      .subnav-tabs { grid-template-columns: repeat(3, 1fr); }
    }

    @media (max-width: 600px) {
      .subnav-tabs { grid-template-columns: repeat(2, 1fr); }
    }

    .subnav-tab {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      padding: 10px 12px;
      border-radius: 10px;
      font-size: 12.5px;
      font-weight: 600;
      cursor: pointer;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--text-main);
      transition: all 0.2s ease;
    }

    .subnav-tab.active {
      background: var(--primary);
      color: #FFFFFF;
      border-color: var(--primary);
      box-shadow: 0 4px 10px rgba(37, 99, 235, 0.25);
    }

    /* ---------------- 2-COLUMN WORKSPACE ---------------- */
    .workspace-grid {
      display: grid;
      grid-template-columns: 1.55fr 1fr;
      gap: 16px;
      align-items: start;
    }

    @media (max-width: 1220px) {
      .workspace-grid { grid-template-columns: 1fr; }
    }

    .panel-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 16px 18px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    /* Automations Table */
    .table-wrap { overflow-x: auto; }

    .auto-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
      text-align: left;
    }

    .auto-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11px;
      padding: 10px 8px;
      border-bottom: 1px solid var(--border);
      white-space: nowrap;
      background: #FAFBFD;
    }

    .auto-table td {
      padding: 10px 8px;
      border-bottom: 1px solid var(--border-light);
      color: var(--text-main);
      font-weight: 500;
      white-space: nowrap;
      vertical-align: middle;
    }

    .auto-table tbody tr {
      cursor: pointer;
      transition: background 0.15s;
    }

    .auto-table tbody tr:hover { background: #F8FAFC; }
    .auto-table tbody tr.row-selected { background: #EFF6FF; }

    .auto-name-cell { font-weight: 700; color: var(--text-main); }

    .trigger-cell {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      color: var(--text-main);
      font-weight: 500;
    }

    .channels-cell {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      font-size: 14px;
    }

    .status-pill {
      display: inline-block;
      padding: 3px 9px;
      border-radius: 6px;
      font-size: 11px;
      font-weight: 700;
    }

    .st-active { background: #DCFCE7; color: #15803D; }
    .st-paused { background: #FEF3C7; color: #B45309; }
    .st-draft { background: #F1F5F9; color: #475569; }

    .action-icons { display: inline-flex; align-items: center; gap: 10px; }
    .btn-row-icon { background: none; border: none; color: var(--primary); cursor: pointer; font-size: 13px; }
    .btn-row-more { background: none; border: none; color: var(--text-muted); cursor: pointer; font-size: 13px; }

    /* Pagination */
    .pagination-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding-top: 14px;
      font-size: 12px;
      color: var(--text-muted);
    }

    .page-btns { display: flex; align-items: center; gap: 5px; }
    .page-btn {
      min-width: 28px;
      height: 28px;
      padding: 0 7px;
      border-radius: 7px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
    }
    .page-btn.active {
      background: var(--primary);
      color: #FFFFFF;
      border-color: var(--primary);
    }

    /* ---------------- RIGHT COLUMN: DETAILS + WORKFLOW ---------------- */
    .right-column {
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    .details-head-bar {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 14.5px;
      font-weight: 700;
      color: var(--text-main);
      padding-bottom: 10px;
      border-bottom: 1px solid var(--border-light);
      margin-bottom: 12px;
    }

    .details-head-bar i { color: var(--primary); }

    .details-title-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      margin-bottom: 8px;
    }

    .details-wf-title {
      font-size: 15.5px;
      font-weight: 800;
      color: var(--text-main);
    }

    .switch-btn {
      position: relative;
      width: 40px;
      height: 22px;
      background: #CBD5E1;
      border-radius: 99px;
      border: none;
      cursor: pointer;
      transition: background 0.2s;
    }

    .switch-btn::after {
      content: '';
      position: absolute;
      top: 3px;
      left: 3px;
      width: 16px;
      height: 16px;
      background: #FFFFFF;
      border-radius: 50%;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.2);
      transition: transform 0.2s;
    }

    .switch-btn.on { background: #2563EB; }
    .switch-btn.on::after { transform: translateX(18px); }

    .details-desc {
      font-size: 12px;
      color: var(--text-muted);
      line-height: 1.45;
      margin-bottom: 12px;
    }

    .meta-table {
      display: flex;
      flex-direction: column;
      gap: 6px;
      font-size: 12px;
    }

    .meta-row {
      display: grid;
      grid-template-columns: 112px 10px 1fr;
      align-items: center;
    }

    .meta-k {
      display: flex;
      align-items: center;
      gap: 7px;
      color: var(--text-muted);
      font-weight: 500;
    }

    .meta-v { font-weight: 700; color: var(--text-main); }

    /* Workflow Sequence Card */
    .workflow-list {
      position: relative;
      display: flex;
      flex-direction: column;
      gap: 10px;
      margin-bottom: 16px;
      padding-left: 16px;
    }

    .workflow-list::before {
      content: '';
      position: absolute;
      left: 5px;
      top: 14px;
      bottom: 14px;
      width: 2px;
      background: #DBEAFE;
    }

    .wf-step-item {
      position: relative;
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .wf-step-dot {
      position: absolute;
      left: -15px;
      width: 10px;
      height: 10px;
      border-radius: 50%;
      background: #FFFFFF;
      border: 2.5px solid #2563EB;
    }

    .wf-step-badge {
      background: #2563EB;
      color: #FFFFFF;
      font-size: 10.5px;
      font-weight: 700;
      padding: 3px 8px;
      border-radius: 6px;
      white-space: nowrap;
    }

    .wf-delay-lbl {
      font-size: 11px;
      font-weight: 600;
      color: var(--text-muted);
      min-width: 70px;
      white-space: nowrap;
    }

    .wf-msg-card {
      flex: 1;
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 8px 11px;
      background: #FAFBFD;
      display: flex;
      align-items: flex-start;
      gap: 9px;
      min-width: 0;
    }

    .wf-msg-icon {
      width: 26px;
      height: 26px;
      border-radius: 7px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 13px;
      flex-shrink: 0;
      margin-top: 2px;
    }

    .wf-msg-title { font-size: 12px; font-weight: 700; color: var(--text-main); }
    .wf-msg-prev {
      font-size: 10.5px;
      color: var(--text-muted);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      margin-top: 2px;
    }

    /* Bottom 4 Action Buttons */
    .wf-actions-row {
      display: grid;
      grid-template-columns: 1.25fr 1fr 0.85fr 0.85fr;
      gap: 8px;
    }

    .btn-wf-edit {
      padding: 8px 6px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: #EFF6FF;
      color: var(--primary);
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
    }

    .btn-wf-dup {
      padding: 8px 6px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 11px;
      font-weight: 600;
      cursor: pointer;
    }

    .btn-wf-pause {
      padding: 8px 6px;
      border-radius: 8px;
      border: 1px solid #FDE68A;
      background: #FEF3C7;
      color: #B45309;
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
    }

    .btn-wf-delete {
      padding: 8px 6px;
      border-radius: 8px;
      border: 1px solid #FECACA;
      background: #FFE4E6;
      color: #DC2626;
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
    }

    /* ---------------- MODAL ---------------- */
    .modal-overlay {
      position: fixed;
      inset: 0;
      background: rgba(15, 23, 42, 0.5);
      backdrop-filter: blur(4px);
      display: none;
      align-items: center;
      justify-content: center;
      z-index: 1000;
      padding: 20px;
    }

    .modal-overlay.open { display: flex; }

    .modal-dialog {
      background: #FFFFFF;
      border-radius: 16px;
      width: 100%;
      max-width: 480px;
      box-shadow: 0 20px 40px rgba(0, 0, 0, 0.2);
      overflow: hidden;
    }

    .modal-head {
      padding: 16px 20px;
      border-bottom: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .modal-head h3 { font-size: 15.5px; font-weight: 700; }
    .btn-modal-close { background: none; border: none; font-size: 17px; color: var(--text-muted); cursor: pointer; }
    .modal-body { padding: 18px 20px; display: flex; flex-direction: column; gap: 12px; }
    .form-group { display: flex; flex-direction: column; gap: 5px; }
    .form-group label { font-size: 12px; font-weight: 600; color: var(--text-muted); }
    .form-input { padding: 9px 12px; border: 1px solid var(--border); border-radius: 8px; font-size: 13px; outline: none; }
    .modal-footer { padding: 14px 20px; border-top: 1px solid var(--border); display: flex; justify-content: flex-end; gap: 10px; }
    .btn-outline {
      padding: 9px 15px;
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 13px;
      font-weight: 600;
      border-radius: 8px;
      border: 1px solid var(--border);
      cursor: pointer;
    }
  </style>
</head>
<body>

  <!-- ================= SIDEBAR PLACEHOLDER ================= -->
  <aside class="sidebar" id="adminSidebar">
    <!-- Populated by scratch/unify_admin_sidebar.py -->
  </aside>

  <!-- ================= MAIN CONTENT ================= -->
  <main class="main-content">

    <!-- TOP NAVBAR -->
    <header class="top-header">
      <div class="header-left">
        <button class="mobile-toggle-btn" onclick="toggleSidebarMobile()" aria-label="Toggle Sidebar">
          <i class="fa-solid fa-bars"></i>
        </button>
        <div class="search-bar-wrap">
          <i class="fa-solid fa-magnifying-glass"></i>
          <input type="text" id="topSearchInput" placeholder="Search automations by name, trigger or course..." onkeyup="applyFilters()">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('22 active workflows running smoothly')" title="Notifications">
          <i class="fa-regular fa-bell"></i>
          <span class="notif-dot"></span>
        </button>

        <div class="user-profile" onclick="showToast('Signed in as Admin (Super Admin)')">
          <div class="user-avatar">AD</div>
          <div class="user-info">
            <div class="name">Admin</div>
            <div class="role">Super Admin</div>
          </div>
          <i class="fa-solid fa-chevron-down" style="font-size:11px; color:var(--text-muted); margin-left:4px;"></i>
        </div>
      </div>
    </header>

    <!-- PAGE CONTENT -->
    <div class="page-content">

      <!-- BREADCRUMBS -->
      <div class="breadcrumbs">
        <a href="admin-dashboard.html"><i class="fa-solid fa-house"></i> Dashboard</a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <a href="admin-communication-logs.html">Communications</a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <span class="current">Automations</span>
      </div>

      <!-- HEADER ROW -->
      <div class="page-header-row">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-solid fa-gear"></i>
          </div>
          <div class="page-title-text">
            <h1>Automations</h1>
            <p>Create automated communication workflows for students, leads and batches based on triggers and conditions.</p>
          </div>
        </div>

        <button class="btn-primary" onclick="openModal('modalCreateAutomation')">
          <i class="fa-solid fa-plus"></i> Create Automation
        </button>
      </div>

      <!-- 6 KPI CARDS ROW -->
      <div class="kpi-grid">
        <div class="kpi-card">
          <div class="kpi-icon-box kpi-blue"><i class="fa-solid fa-bolt"></i></div>
          <div class="kpi-body">
            <div class="kpi-val" id="kpiTotal">28</div>
            <div class="kpi-lbl">Total Automations</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-green"><i class="fa-regular fa-circle-play"></i></div>
          <div class="kpi-body">
            <div class="kpi-val" id="kpiActive">22</div>
            <div class="kpi-lbl">Active</div>
            <span class="kpi-pill kp-green">(78.6%)</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-amber"><i class="fa-regular fa-circle-pause"></i></div>
          <div class="kpi-body">
            <div class="kpi-val" id="kpiPaused">4</div>
            <div class="kpi-lbl">Paused</div>
            <span class="kpi-pill kp-amber">(14.3%)</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-rose"><i class="fa-regular fa-square"></i></div>
          <div class="kpi-body">
            <div class="kpi-val" id="kpiDraft">2</div>
            <div class="kpi-lbl">Draft</div>
            <span class="kpi-pill kp-purple">(7.1%)</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-blue"><i class="fa-regular fa-envelope"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">1,48,320</div>
            <div class="kpi-lbl">Messages Sent</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-green"><i class="fa-regular fa-circle-check"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">1,41,870</div>
            <div class="kpi-lbl">Delivered</div>
            <span class="kpi-pill kp-green">(95.6%)</span>
          </div>
        </div>
      </div>

      <!-- 6 CATEGORY TABS -->
      <div class="subnav-tabs">
        <button class="subnav-tab active" onclick="filterByCategory(this, 'All')">
          <i class="fa-solid fa-layer-group"></i> All Automations (28)
        </button>
        <button class="subnav-tab" onclick="filterByCategory(this, 'Enrollment')">
          <i class="fa-solid fa-users"></i> Enrollment (6)
        </button>
        <button class="subnav-tab" onclick="filterByCategory(this, 'Payments')">
          <i class="fa-regular fa-credit-card"></i> Payments (5)
        </button>
        <button class="subnav-tab" onclick="filterByCategory(this, 'Learning')">
          <i class="fa-solid fa-graduation-cap"></i> Learning (6)
        </button>
        <button class="subnav-tab" onclick="filterByCategory(this, 'Internship')">
          <i class="fa-solid fa-briefcase"></i> Internship (4)
        </button>
        <button class="subnav-tab" onclick="filterByCategory(this, 'Others')">
          <i class="fa-solid fa-ellipsis"></i> Others (7)
        </button>
      </div>

      <!-- MAIN 2-COLUMN WORKSPACE -->
      <div class="workspace-grid">

        <!-- LEFT: AUTOMATIONS TABLE -->
        <div class="panel-card">
          <div class="table-wrap">
            <table class="auto-table">
              <thead>
                <tr>
                  <th><input type="checkbox" onclick="toggleAllRows(this.checked)"></th>
                  <th>Automation Name</th>
                  <th>Trigger</th>
                  <th>Channel(s)</th>
                  <th>Status</th>
                  <th>Last Updated</th>
                  <th>Actions</th>
                </tr>
              </thead>
              <tbody id="automationsTableBody">
                <!-- Populated via JS / API -->
              </tbody>
            </table>
          </div>

          <div class="pagination-bar">
            <div id="paginationSummary">Showing 1 to 10 of 28 automations</div>
            <div class="page-btns">
              <button class="page-btn" onclick="showToast('First page')"><i class="fa-solid fa-chevron-left"></i></button>
              <button class="page-btn active">1</button>
              <button class="page-btn" onclick="showToast('Page 2 selected')">2</button>
              <button class="page-btn" onclick="showToast('Page 3 selected')">3</button>
              <button class="page-btn" onclick="showToast('Next page')"><i class="fa-solid fa-chevron-right"></i></button>
            </div>
          </div>
        </div>

        <!-- RIGHT COLUMN: AUTOMATION DETAILS + WORKFLOW SEQUENCE -->
        <div class="right-column">

          <!-- Top Card: Automation Details -->
          <div class="panel-card">
            <div class="details-head-bar">
              <i class="fa-solid fa-gear"></i> Automation Details
            </div>

            <div class="details-title-row">
              <div class="details-wf-title" id="detName">Welcome After Enrollment</div>
              <div style="display:flex;align-items:center;gap:10px;">
                <span class="status-pill st-active" id="detStatusPill">Active</span>
                <button type="button" class="switch-btn on" id="detStatusSwitch" onclick="toggleSelectedAutomation()"></button>
              </div>
            </div>

            <div class="details-desc" id="detDesc">
              Sends a welcome message and course details to the student immediately after successful enrollment.
            </div>

            <div class="meta-table">
              <div class="meta-row">
                <span class="meta-k"><i class="fa-solid fa-graduation-cap" style="color:#2563EB;"></i> Trigger</span>
                <span>:</span>
                <span class="meta-v" id="detTrigger">Student Enrolled</span>
              </div>
              <div class="meta-row">
                <span class="meta-k"><i class="fa-brands fa-whatsapp" style="color:#16A34A;"></i> Channels</span>
                <span>:</span>
                <span class="meta-v" id="detChannels">WhatsApp, Email</span>
              </div>
              <div class="meta-row">
                <span class="meta-k"><i class="fa-solid fa-users" style="color:#2563EB;"></i> Audience</span>
                <span>:</span>
                <span class="meta-v" id="detAudience">Students (All Courses)</span>
              </div>
              <div class="meta-row">
                <span class="meta-k"><i class="fa-regular fa-calendar" style="color:#64748B;"></i> Created On</span>
                <span>:</span>
                <span class="meta-v" id="detCreatedOn">Oct 10, 2026</span>
              </div>
              <div class="meta-row">
                <span class="meta-k"><i class="fa-regular fa-clock" style="color:#64748B;"></i> Last Updated</span>
                <span>:</span>
                <span class="meta-v" id="detUpdated">Nov 26, 2026</span>
              </div>
            </div>
          </div>

          <!-- Bottom Card: Workflow (Message Sequence) -->
          <div class="panel-card">
            <div class="details-head-bar">
              <i class="fa-regular fa-paper-plane"></i> Workflow (Message Sequence)
            </div>

            <div class="workflow-list" id="workflowStepsList">
              <!-- Populated dynamically -->
            </div>

            <div class="wf-actions-row">
              <button class="btn-wf-edit" onclick="showToast('Workflow step editor opened')"><i class="fa-solid fa-pen"></i> Edit Automation</button>
              <button class="btn-wf-dup" onclick="duplicateSelected()"><i class="fa-regular fa-copy"></i> Duplicate</button>
              <button class="btn-wf-pause" id="btnPauseAction" onclick="toggleSelectedAutomation()"><i class="fa-regular fa-circle-pause"></i> Pause</button>
              <button class="btn-wf-delete" onclick="deleteSelected()"><i class="fa-regular fa-trash-can"></i> Delete</button>
            </div>
          </div>

        </div>
      </div>
    </div>
  </main>

  <!-- ================= CREATE AUTOMATION MODAL ================= -->
  <div class="modal-overlay" id="modalCreateAutomation" onclick="handleBackdrop(event, 'modalCreateAutomation')">
    <div class="modal-dialog">
      <div class="modal-head">
        <h3>Create Communication Automation</h3>
        <button class="btn-modal-close" onclick="closeModal('modalCreateAutomation')"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <div class="modal-body">
        <div class="form-group">
          <label>Automation Name *</label>
          <input type="text" class="form-input" id="newAutoName" placeholder="e.g. Placement Drive Alert">
        </div>
        <div class="form-group">
          <label>Category</label>
          <select class="form-input" id="newAutoCat">
            <option value="Enrollment">Enrollment</option>
            <option value="Payments">Payments</option>
            <option value="Learning">Learning</option>
            <option value="Internship">Internship</option>
            <option value="Others">Others</option>
          </select>
        </div>
        <div class="form-group">
          <label>Trigger Event *</label>
          <input type="text" class="form-input" id="newAutoTrigger" value="Student Enrolled">
        </div>
        <div class="form-group">
          <label>Audience</label>
          <input type="text" class="form-input" id="newAutoAudience" value="Students (All Courses)">
        </div>
      </div>
      <div class="modal-footer">
        <button class="btn-outline" onclick="closeModal('modalCreateAutomation')">Cancel</button>
        <button class="btn-primary" onclick="submitCreateAutomation()">Create Workflow</button>
      </div>
    </div>
  </div>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let allAutomations = [];
    let selectedId = null;
    let currentCategory = 'All';

    function getChannelIconsHtml(channels) {
      return (channels || []).map(ch => {
        if (ch === 'WhatsApp') return '<i class="fa-brands fa-whatsapp" style="color:#16A34A;"></i>';
        if (ch === 'Email') return '<i class="fa-regular fa-envelope" style="color:#2563EB;"></i>';
        if (ch === 'SMS') return '<i class="fa-regular fa-comment-dots" style="color:#8B5CF6;"></i>';
        return '<i class="fa-regular fa-bell" style="color:#64748B;"></i>';
      }).join('');
    }

    function getStatusClass(st) {
      if (st === 'Active') return 'st-active';
      if (st === 'Paused') return 'st-paused';
      return 'st-draft';
    }

    function renderTable(rows) {
      const tbody = document.getElementById('automationsTableBody');
      if (!tbody) return;
      if (!rows.length) {
        tbody.innerHTML = '<tr><td colspan="7" style="text-align:center;padding:24px;color:var(--text-muted);">No matching automations found.</td></tr>';
        return;
      }

      tbody.innerHTML = rows.map(wf => {
        const isSel = wf._id === selectedId;
        return `
          <tr class="${isSel ? 'row-selected' : ''}" onclick="selectAutomation('${wf._id}')">
            <td onclick="event.stopPropagation()"><input type="checkbox" class="row-chk"></td>
            <td class="auto-name-cell">${wf.name}</td>
            <td>
              <span class="trigger-cell">
                <i class="${wf.triggerIcon.includes('fa-') ? (wf.triggerIcon.startsWith('fa-') ? 'fa-solid ' + wf.triggerIcon : wf.triggerIcon) : 'fa-solid fa-bolt'}" style="color:${wf.triggerColor || '#2563EB'};"></i>
                <span>${wf.trigger}</span>
              </span>
            </td>
            <td><span class="channels-cell">${getChannelIconsHtml(wf.channels)}</span></td>
            <td><span class="status-pill ${getStatusClass(wf.status)}">${wf.status}</span></td>
            <td>${wf.lastUpdated}</td>
            <td>
              <div class="action-icons">
                <button class="btn-row-icon" title="Inspect Workflow" onclick="event.stopPropagation(); selectAutomation('${wf._id}')"><i class="fa-solid fa-pen"></i></button>
                <button class="btn-row-more" title="Toggle Status" onclick="event.stopPropagation(); selectedId='${wf._id}'; toggleSelectedAutomation()"><i class="fa-solid fa-ellipsis"></i></button>
              </div>
            </td>
          </tr>
        `;
      }).join('');
    }

    function selectAutomation(id) {
      const wf = allAutomations.find(a => a._id === id);
      if (!wf) return;
      selectedId = id;
      renderTable(getFilteredRows());

      document.getElementById('detName').textContent = wf.name;
      const pill = document.getElementById('detStatusPill');
      pill.textContent = wf.status;
      pill.className = 'status-pill ' + getStatusClass(wf.status);

      const sw = document.getElementById('detStatusSwitch');
      sw.classList.toggle('on', wf.status === 'Active');

      const pauseBtn = document.getElementById('btnPauseAction');
      pauseBtn.innerHTML = wf.status === 'Active'
        ? '<i class="fa-regular fa-circle-pause"></i> Pause'
        : '<i class="fa-regular fa-circle-play"></i> Resume';

      document.getElementById('detDesc').textContent = wf.description;
      document.getElementById('detTrigger').textContent = wf.trigger;
      document.getElementById('detChannels').textContent = (wf.channels || []).join(', ');
      document.getElementById('detAudience').textContent = wf.audience;
      document.getElementById('detCreatedOn').textContent = wf.createdOn;
      document.getElementById('detUpdated').textContent = wf.lastUpdated;

      const wfList = document.getElementById('workflowStepsList');
      wfList.innerHTML = (wf.steps || []).map(st => {
        const isWa = st.channel === 'WhatsApp';
        return `
          <div class="wf-step-item">
            <span class="wf-step-dot"></span>
            <span class="wf-step-badge">Step ${st.stepNumber}</span>
            <span class="wf-delay-lbl">${st.delayLabel}</span>
            <div class="wf-msg-card">
              <div class="wf-msg-icon" style="background:${isWa ? '#DCFCE7' : '#DBEAFE'};color:${isWa ? '#16A34A' : '#2563EB'};">
                <i class="${isWa ? 'fa-brands fa-whatsapp' : 'fa-regular fa-envelope'}"></i>
              </div>
              <div style="min-width:0;">
                <div class="wf-msg-title">${st.title}</div>
                <div class="wf-msg-prev">${st.preview}</div>
              </div>
            </div>
          </div>
        `;
      }).join('');
    }

    function getFilteredRows() {
      const q = (document.getElementById('topSearchInput').value || '').trim().toLowerCase();
      return allAutomations.filter(wf => {
        if (currentCategory !== 'All' && wf.category !== currentCategory) return false;
        if (q) {
          const hay = `${wf.name} ${wf.trigger} ${wf.audience} ${wf.category}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      });
    }

    function applyFilters() {
      const rows = getFilteredRows();
      renderTable(rows);
      document.getElementById('paginationSummary').textContent = `Showing 1 to ${rows.length} of 28 automations`;
    }

    function filterByCategory(btn, cat) {
      document.querySelectorAll('.subnav-tab').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      currentCategory = cat;
      applyFilters();
    }

    function toggleSelectedAutomation() {
      if (!selectedId) return;
      fetch(`/api/admin/communications/automations/${selectedId}/toggle`, { method: 'PUT' })
        .then(r => r.json())
        .then(res => {
          if (res.success && res.automations) {
            allAutomations = res.automations;
            applyFilters();
            selectAutomation(selectedId);
            showToast(res.message);
          }
        });
    }

    function duplicateSelected() {
      if (!selectedId) return;
      fetch(`/api/admin/communications/automations/${selectedId}/duplicate`, { method: 'POST' })
        .then(r => r.json())
        .then(res => {
          if (res.success && res.automations) {
            allAutomations = res.automations;
            if (res.automation) selectedId = res.automation._id;
            applyFilters();
            if (res.automation) selectAutomation(res.automation._id);
            showToast(res.message);
          }
        });
    }

    function deleteSelected() {
      if (!selectedId) return;
      fetch(`/api/admin/communications/automations/${selectedId}`, { method: 'DELETE' })
        .then(r => r.json())
        .then(res => {
          if (res.success && res.automations) {
            allAutomations = res.automations;
            selectedId = allAutomations[0] ? allAutomations[0]._id : null;
            applyFilters();
            if (selectedId) selectAutomation(selectedId);
            showToast(res.message);
          }
        });
    }

    function submitCreateAutomation() {
      const name = document.getElementById('newAutoName').value.trim() || 'Placement Drive Alert';
      const category = document.getElementById('newAutoCat').value;
      const trigger = document.getElementById('newAutoTrigger').value.trim() || 'Student Enrolled';
      const audience = document.getElementById('newAutoAudience').value.trim() || 'Students';

      fetch('/api/admin/communications/automations/create', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ name, category, trigger, audience, channels: ['WhatsApp', 'Email'] })
      })
      .then(r => r.json())
      .then(res => {
        closeModal('modalCreateAutomation');
        if (res.success && res.automations) {
          allAutomations = res.automations;
          if (res.automation) selectedId = res.automation._id;
          applyFilters();
          if (res.automation) selectAutomation(res.automation._id);
          showToast(res.message);
        }
      });
    }

    function toggleAllRows(checked) {
      document.querySelectorAll('.row-chk').forEach(c => c.checked = checked);
    }

    function openModal(id) {
      const el = document.getElementById(id);
      if (el) el.classList.add('open');
    }

    function closeModal(id) {
      const el = document.getElementById(id);
      if (el) el.classList.remove('open');
    }

    function handleBackdrop(e, id) {
      if (e.target.id === id) closeModal(id);
    }

    window.addEventListener('DOMContentLoaded', () => {
      fetch('/api/admin/communications/automations')
        .then(r => r.json())
        .then(res => {
          if (res.success && res.automations) {
            allAutomations = res.automations;
            if (allAutomations.length > 0) {
              selectedId = allAutomations[0]._id;
              applyFilters();
              selectAutomation(selectedId);
            }
          }
        });
    });
  </script>
</body>
</html>
"""

for fname in [
    'admin-automations.html',
    'admin-communication-automations.html',
    'admin-communications-automations.html',
    'automations.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-automations.html and aliases successfully!")
