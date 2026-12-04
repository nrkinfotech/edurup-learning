import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Templates | Communications | Edurup Learning</title>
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

    .page-title-box { display: flex; align-items: flex-start; gap: 12px; }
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

    .page-title-text h1 { font-size: 22px; font-weight: 800; color: var(--text-main); line-height: 1.2; }
    .page-title-text p { font-size: 13px; color: var(--text-muted); margin-top: 4px; }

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

    @media (max-width: 1360px) { .kpi-grid { grid-template-columns: repeat(3, 1fr); } }
    @media (max-width: 768px) { .kpi-grid { grid-template-columns: repeat(2, 1fr); } }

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
    .kpi-purple { background: #F3E8FF; color: #7C3AED; }
    .kpi-amber { background: #FEF3C7; color: #D97706; }

    .kpi-body { min-width: 0; }
    .kpi-val { font-size: 17.5px; font-weight: 800; color: var(--text-main); line-height: 1.15; }
    .kpi-lbl { font-size: 11px; font-weight: 600; color: var(--text-muted); margin-top: 2px; }

    /* ---------------- CHANNEL FILTER BAR ---------------- */
    .filter-toolbar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
    }

    .channel-tabs-row {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }

    .subnav-tab {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      padding: 9px 14px;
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

    .toolbar-right-inputs {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    .inline-search-wrap { position: relative; width: 200px; }
    .inline-search-wrap i {
      position: absolute;
      left: 11px;
      top: 50%;
      transform: translateY(-50%);
      font-size: 12px;
      color: var(--text-sub);
    }
    .inline-search-wrap input {
      width: 100%;
      padding: 8px 10px 8px 32px;
      border: 1px solid var(--border);
      border-radius: 9px;
      font-size: 12px;
      background: #FFFFFF;
      outline: none;
    }

    .cat-select {
      padding: 8px 12px;
      border: 1px solid var(--border);
      border-radius: 9px;
      font-size: 12px;
      background: #FFFFFF;
      color: var(--text-main);
      font-weight: 600;
      outline: none;
    }

    /* ---------------- 3-COLUMN WORKSPACE ---------------- */
    .workspace-grid-3 {
      display: grid;
      grid-template-columns: 1.65fr 0.95fr 0.85fr;
      gap: 14px;
      align-items: start;
    }

    @media (max-width: 1320px) {
      .workspace-grid-3 { grid-template-columns: 1.3fr 1fr; }
    }

    @media (max-width: 960px) {
      .workspace-grid-3 { grid-template-columns: 1fr; }
    }

    .panel-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 16px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    /* Templates Table */
    .table-wrap { overflow-x: auto; }
    .tpl-table { width: 100%; border-collapse: collapse; font-size: 12px; text-align: left; }
    .tpl-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11px;
      padding: 9px 7px;
      border-bottom: 1px solid var(--border);
      white-space: nowrap;
      background: #FAFBFD;
    }
    .tpl-table td {
      padding: 9px 7px;
      border-bottom: 1px solid var(--border-light);
      color: var(--text-main);
      font-weight: 500;
      white-space: nowrap;
      vertical-align: middle;
    }
    .tpl-table tbody tr { cursor: pointer; transition: background 0.15s; }
    .tpl-table tbody tr:hover { background: #F8FAFC; }
    .tpl-table tbody tr.row-selected { background: #EFF6FF; }

    .tpl-name-cell { font-weight: 700; color: var(--text-main); }
    .cat-pill { display: inline-block; padding: 3px 8px; border-radius: 6px; font-size: 10.5px; font-weight: 600; }
    .st-active { display: inline-block; padding: 3px 8px; border-radius: 6px; font-size: 10.5px; font-weight: 700; background: #DCFCE7; color: #15803D; }
    .st-inactive { display: inline-block; padding: 3px 8px; border-radius: 6px; font-size: 10.5px; font-weight: 700; background: #F1F5F9; color: #475569; }

    .action-icons { display: inline-flex; align-items: center; gap: 8px; }
    .btn-row-icon { background: none; border: none; color: var(--primary); cursor: pointer; font-size: 12.5px; }
    .btn-row-more { background: none; border: none; color: var(--text-muted); cursor: pointer; font-size: 12.5px; }

    /* Pagination */
    .pagination-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding-top: 12px;
      font-size: 11.5px;
      color: var(--text-muted);
    }

    .page-btns { display: flex; align-items: center; gap: 4px; }
    .page-btn {
      min-width: 26px;
      height: 26px;
      padding: 0 6px;
      border-radius: 6px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 11.5px;
      font-weight: 600;
      cursor: pointer;
    }
    .page-btn.active { background: var(--primary); color: #FFFFFF; border-color: var(--primary); }

    /* ---------------- MIDDLE COLUMN: TEMPLATE PREVIEW ---------------- */
    .panel-head-row {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 14.5px;
      font-weight: 700;
      color: var(--text-main);
      margin-bottom: 12px;
    }

    .panel-head-row i { color: var(--primary); }

    .preview-channel-pills {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 6px;
      margin-bottom: 12px;
    }

    .pchan-pill {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 5px;
      padding: 6px 4px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      font-size: 11px;
      font-weight: 600;
      color: var(--text-muted);
      cursor: pointer;
    }

    .pchan-pill.active {
      background: #ECFDF5;
      border-color: #16A34A;
      color: #15803D;
    }

    /* WhatsApp Chat Canvas */
    .wa-canvas {
      background-color: #EFEAE2;
      background-image: radial-gradient(rgba(15, 23, 42, 0.04) 1px, transparent 1px);
      background-size: 14px 14px;
      border-radius: 12px;
      padding: 16px 14px;
      min-height: 315px;
      border: 1px solid #E2E8F0;
    }

    .wa-bubble {
      background: #FFFFFF;
      border-radius: 10px;
      padding: 12px 14px 10px;
      box-shadow: 0 1px 2px rgba(0, 0, 0, 0.08);
      font-size: 12px;
      line-height: 1.5;
      color: #111B21;
      white-space: pre-line;
      position: relative;
    }

    .wa-time {
      text-align: right;
      font-size: 10px;
      color: #667781;
      margin-top: 6px;
    }

    .email-canvas {
      background: #F8FAFC;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 14px;
      min-height: 315px;
      font-size: 12px;
      line-height: 1.5;
      color: var(--text-main);
      white-space: pre-line;
    }

    /* ---------------- RIGHT COLUMN: TEMPLATE DETAILS ---------------- */
    .details-form {
      display: flex;
      flex-direction: column;
      gap: 11px;
    }

    .field-grp { display: flex; flex-direction: column; gap: 4px; }
    .field-grp label { font-size: 11.5px; font-weight: 700; color: var(--text-main); display: flex; align-items: center; gap: 5px; }
    .field-input {
      width: 100%;
      padding: 8px 10px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12px;
      color: var(--text-main);
      background: #FFFFFF;
      outline: none;
    }

    .status-toggle-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 4px 0;
    }

    .switch-btn {
      position: relative;
      width: 40px;
      height: 22px;
      background: #CBD5E1;
      border-radius: 99px;
      border: none;
      cursor: pointer;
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
      transition: transform 0.2s;
    }

    .switch-btn.on { background: #16A34A; }
    .switch-btn.on::after { transform: translateX(18px); }

    .vars-wrap {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
    }

    .var-chip {
      background: #F1F5F9;
      color: #334155;
      border: 1px solid #E2E8F0;
      padding: 3px 8px;
      border-radius: 6px;
      font-size: 10.5px;
      font-weight: 700;
    }

    .btn-update-full {
      width: 100%;
      padding: 10px;
      border-radius: 9px;
      background: var(--primary);
      color: #FFFFFF;
      border: none;
      font-size: 13px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 7px;
      margin-top: 4px;
    }

    .btn-update-full:hover { background: var(--primary-hover); }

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
    .modal-footer { padding: 14px 20px; border-top: 1px solid var(--border); display: flex; justify-content: flex-end; gap: 10px; }
    .btn-outline { padding: 9px 15px; background: #FFFFFF; color: var(--text-main); font-size: 13px; font-weight: 600; border-radius: 8px; border: 1px solid var(--border); cursor: pointer; }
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
          <input type="text" id="topSearchInput" placeholder="Search templates by name, category or channel..." onkeyup="applyFilters()">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('56 reusable message templates available')" title="Notifications">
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
        <span class="current">Templates</span>
      </div>

      <!-- HEADER ROW -->
      <div class="page-header-row">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-regular fa-file-lines"></i>
          </div>
          <div class="page-title-text">
            <h1>Templates</h1>
            <p>Create, manage and reuse message templates for WhatsApp, Email, SMS and In-App notifications.</p>
          </div>
        </div>

        <button class="btn-primary" onclick="openModal('modalCreateTemplate')">
          <i class="fa-solid fa-plus"></i> Create Template
        </button>
      </div>

      <!-- 6 KPI CARDS ROW -->
      <div class="kpi-grid">
        <div class="kpi-card">
          <div class="kpi-icon-box kpi-blue"><i class="fa-solid fa-layer-group"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">56</div>
            <div class="kpi-lbl">Total Templates</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-green"><i class="fa-brands fa-whatsapp"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">18</div>
            <div class="kpi-lbl">WhatsApp</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-blue"><i class="fa-regular fa-envelope"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">16</div>
            <div class="kpi-lbl">Email</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-purple"><i class="fa-regular fa-comment-dots"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">10</div>
            <div class="kpi-lbl">SMS</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-purple"><i class="fa-regular fa-bell"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">8</div>
            <div class="kpi-lbl">In-App</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-amber"><i class="fa-regular fa-star"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">12</div>
            <div class="kpi-lbl">Active Templates</div>
          </div>
        </div>
      </div>

      <!-- FILTER & CHANNEL BAR -->
      <div class="filter-toolbar">
        <div class="channel-tabs-row">
          <button class="subnav-tab active" onclick="filterByChannelTab(this, 'All')">
            <i class="fa-solid fa-layer-group"></i> All Templates (56)
          </button>
          <button class="subnav-tab" onclick="filterByChannelTab(this, 'WhatsApp')">
            <i class="fa-brands fa-whatsapp" style="color:#16A34A;"></i> WhatsApp (18)
          </button>
          <button class="subnav-tab" onclick="filterByChannelTab(this, 'Email')">
            <i class="fa-regular fa-envelope" style="color:#2563EB;"></i> Email (16)
          </button>
          <button class="subnav-tab" onclick="filterByChannelTab(this, 'SMS')">
            <i class="fa-regular fa-comment-dots" style="color:#2563EB;"></i> SMS (10)
          </button>
          <button class="subnav-tab" onclick="filterByChannelTab(this, 'In-App')">
            <i class="fa-regular fa-bell" style="color:#7C3AED;"></i> In-App (8)
          </button>
        </div>

        <div class="toolbar-right-inputs">
          <div class="inline-search-wrap">
            <i class="fa-solid fa-magnifying-glass"></i>
            <input type="text" id="inlineSearchInput" placeholder="Search templates..." onkeyup="applyFilters()">
          </div>

          <select class="cat-select" id="filterCategory" onchange="applyFilters()">
            <option value="All Categories">All Categories</option>
            <option value="Enrollment">Enrollment</option>
            <option value="Marketing">Marketing</option>
            <option value="Payments">Payments</option>
            <option value="Batch">Batch</option>
            <option value="Class">Class</option>
            <option value="Academic">Academic</option>
            <option value="Projects">Projects</option>
            <option value="Internship">Internship</option>
            <option value="Completion">Completion</option>
            <option value="Certificate">Certificate</option>
          </select>
        </div>
      </div>

      <!-- MAIN 3-COLUMN WORKSPACE -->
      <div class="workspace-grid-3">

        <!-- COLUMN 1: TEMPLATES TABLE -->
        <div class="panel-card">
          <div class="table-wrap">
            <table class="tpl-table">
              <thead>
                <tr>
                  <th><input type="checkbox" onclick="toggleAllRows(this.checked)"></th>
                  <th>Template Name</th>
                  <th>Channel</th>
                  <th>Category</th>
                  <th>Usage</th>
                  <th>Status</th>
                  <th>Updated</th>
                  <th>Actions</th>
                </tr>
              </thead>
              <tbody id="templatesTableBody">
                <!-- Populated via JS / API -->
              </tbody>
            </table>
          </div>

          <div class="pagination-bar">
            <div id="paginationSummary">Showing 1 to 10 of 56 templates</div>
            <div class="page-btns">
              <button class="page-btn" onclick="showToast('First page')"><i class="fa-solid fa-chevron-left"></i></button>
              <button class="page-btn active">1</button>
              <button class="page-btn" onclick="showToast('Page 2 selected')">2</button>
              <button class="page-btn" onclick="showToast('Page 3 selected')">3</button>
              <span style="padding:0 3px;">...</span>
              <button class="page-btn" onclick="showToast('Page 6 selected')">6</button>
              <button class="page-btn" onclick="showToast('Next page')"><i class="fa-solid fa-chevron-right"></i></button>
            </div>
          </div>
        </div>

        <!-- COLUMN 2: TEMPLATE PREVIEW -->
        <div class="panel-card">
          <div class="panel-head-row">
            <i class="fa-regular fa-eye"></i> Template Preview
          </div>

          <div class="preview-channel-pills">
            <button type="button" class="pchan-pill active" id="prevTabWhatsApp" onclick="switchPreviewChannel('WhatsApp')">
              <i class="fa-brands fa-whatsapp"></i> WhatsApp
            </button>
            <button type="button" class="pchan-pill" id="prevTabEmail" onclick="switchPreviewChannel('Email')">
              <i class="fa-regular fa-envelope"></i> Email
            </button>
            <button type="button" class="pchan-pill" id="prevTabSMS" onclick="switchPreviewChannel('SMS')">
              <i class="fa-regular fa-comment-dots"></i> SMS
            </button>
            <button type="button" class="pchan-pill" id="prevTabInApp" onclick="switchPreviewChannel('In-App')">
              <i class="fa-regular fa-bell"></i> In-App
            </button>
          </div>

          <div id="previewCanvasContainer">
            <!-- Rendered by JS -->
          </div>
        </div>

        <!-- COLUMN 3: TEMPLATE DETAILS FORM -->
        <div class="panel-card">
          <div class="panel-head-row">
            <i class="fa-regular fa-file-lines"></i> Template Details
          </div>

          <div class="details-form">
            <div class="field-grp">
              <label>Template Name</label>
              <input type="text" class="field-input" id="detNameInput">
            </div>

            <div class="field-grp">
              <label>Channel</label>
              <select class="field-input" id="detChannelSelect">
                <option value="WhatsApp">WhatsApp</option>
                <option value="Email">Email</option>
                <option value="SMS">SMS</option>
                <option value="In-App">In-App</option>
              </select>
            </div>

            <div class="field-grp">
              <label>Category</label>
              <select class="field-input" id="detCategorySelect">
                <option value="Enrollment">Enrollment</option>
                <option value="Marketing">Marketing</option>
                <option value="Payments">Payments</option>
                <option value="Batch">Batch</option>
                <option value="Class">Class</option>
                <option value="Academic">Academic</option>
                <option value="Projects">Projects</option>
                <option value="Internship">Internship</option>
                <option value="Completion">Completion</option>
                <option value="Certificate">Certificate</option>
              </select>
            </div>

            <div class="field-grp">
              <label>Status</label>
              <div class="status-toggle-row">
                <span class="st-active" id="detStatusBadge">Active</span>
                <button type="button" class="switch-btn on" id="detStatusSwitch" onclick="toggleDetailsStatus()"></button>
              </div>
            </div>

            <div class="field-grp">
              <label>Variables (Placeholders) <i class="fa-solid fa-circle-info" style="color:var(--text-sub);font-size:11px;"></i></label>
              <div class="vars-wrap" id="detVarsWrap"></div>
            </div>

            <div class="field-grp">
              <label>Description</label>
              <textarea class="field-input" id="detDescInput" rows="3"></textarea>
            </div>

            <button type="button" class="btn-update-full" onclick="saveTemplateDetails()">
              <i class="fa-solid fa-pen"></i> Update Template
            </button>
          </div>
        </div>

      </div>
    </div>
  </main>

  <!-- ================= CREATE TEMPLATE MODAL ================= -->
  <div class="modal-overlay" id="modalCreateTemplate" onclick="handleBackdrop(event, 'modalCreateTemplate')">
    <div class="modal-dialog">
      <div class="modal-head">
        <h3>Create Message Template</h3>
        <button class="btn-modal-close" onclick="closeModal('modalCreateTemplate')"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <div class="modal-body">
        <div class="field-grp">
          <label>Template Name *</label>
          <input type="text" class="field-input" id="newTplName" placeholder="e.g. Placement Interview Alert">
        </div>
        <div class="field-grp">
          <label>Channel</label>
          <select class="field-input" id="newTplChannel">
            <option value="WhatsApp">WhatsApp</option>
            <option value="Email">Email</option>
            <option value="SMS">SMS</option>
            <option value="In-App">In-App</option>
          </select>
        </div>
        <div class="field-grp">
          <label>Category</label>
          <select class="field-input" id="newTplCategory">
            <option value="Enrollment">Enrollment</option>
            <option value="Marketing">Marketing</option>
            <option value="Payments">Payments</option>
            <option value="Batch">Batch</option>
            <option value="Internship">Internship</option>
          </select>
        </div>
        <div class="field-grp">
          <label>Message Body *</label>
          <textarea class="field-input" id="newTplBody" rows="4">Hi {{First Name}},\n\nGreetings from Edurup Learning! Your {{Course Name}} update is ready.\n\n– Team Edurup Learning</textarea>
        </div>
      </div>
      <div class="modal-footer">
        <button class="btn-outline" onclick="closeModal('modalCreateTemplate')">Cancel</button>
        <button class="btn-primary" onclick="submitCreateTemplate()">Save Template</button>
      </div>
    </div>
  </div>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let allTemplates = [];
    let selectedId = null;
    let activeChannelTab = 'All';
    let previewChannel = 'WhatsApp';

    function getChannelIconHtml(ch) {
      if (ch === 'WhatsApp') return '<i class="fa-brands fa-whatsapp" style="color:#16A34A;font-size:15px;"></i>';
      if (ch === 'Email') return '<i class="fa-regular fa-envelope" style="color:#2563EB;font-size:14px;"></i>';
      if (ch === 'SMS') return '<i class="fa-regular fa-comment-dots" style="color:#7C3AED;font-size:14px;"></i>';
      return '<i class="fa-regular fa-bell" style="color:#0F172A;font-size:14px;"></i>';
    }

    function renderTable(rows) {
      const tbody = document.getElementById('templatesTableBody');
      if (!tbody) return;
      if (!rows.length) {
        tbody.innerHTML = '<tr><td colspan="8" style="text-align:center;padding:24px;color:var(--text-muted);">No matching templates found.</td></tr>';
        return;
      }

      tbody.innerHTML = rows.map(tpl => {
        const isSel = tpl._id === selectedId;
        return `
          <tr class="${isSel ? 'row-selected' : ''}" onclick="selectTemplate('${tpl._id}')">
            <td onclick="event.stopPropagation()"><input type="checkbox" class="row-chk"></td>
            <td class="tpl-name-cell">${tpl.name}</td>
            <td>${getChannelIconHtml(tpl.channel)}</td>
            <td><span class="cat-pill" style="background:${tpl.categoryBg};color:${tpl.categoryColor};">${tpl.category}</span></td>
            <td>${Number(tpl.usageCount || 0).toLocaleString()}</td>
            <td><span class="${tpl.status === 'Active' ? 'st-active' : 'st-inactive'}">${tpl.status}</span></td>
            <td>${tpl.updatedDate}</td>
            <td>
              <div class="action-icons">
                <button class="btn-row-icon" title="Edit Template" onclick="event.stopPropagation(); selectTemplate('${tpl._id}')"><i class="fa-solid fa-pen"></i></button>
                <button class="btn-row-more" title="Copy Message" onclick="event.stopPropagation(); copyTplText('${tpl._id}')"><i class="fa-solid fa-ellipsis"></i></button>
              </div>
            </td>
          </tr>
        `;
      }).join('');
    }

    function renderPreview(tpl, mode) {
      const container = document.getElementById('previewCanvasContainer');
      if (!tpl || !container) return;

      ['WhatsApp', 'Email', 'SMS', 'In-App'].forEach(ch => {
        const id = 'prevTab' + ch.replace('-', '');
        const btn = document.getElementById(id);
        if (btn) btn.classList.toggle('active', ch === mode);
      });

      if (mode === 'WhatsApp') {
        container.innerHTML = `
          <div class="wa-canvas">
            <div class="wa-bubble">${tpl.bodyText}<div class="wa-time">10:30 AM</div></div>
          </div>
        `;
      } else if (mode === 'Email') {
        container.innerHTML = `
          <div class="email-canvas">
            <div style="padding-bottom:8px;border-bottom:1px solid #E2E8F0;margin-bottom:10px;">
              <strong>Subject:</strong> ${tpl.name} | Edurup Learning
            </div>
            ${tpl.bodyText}
          </div>
        `;
      } else {
        container.innerHTML = `
          <div class="email-canvas" style="background:#EFF6FF;border-color:#BFDBFE;">
            <div style="font-weight:700;color:#1D4ED8;margin-bottom:6px;"><i class="fa-regular fa-bell"></i> ${mode} Notification</div>
            ${tpl.bodyText}
          </div>
        `;
      }
    }

    function selectTemplate(id) {
      const tpl = allTemplates.find(t => t._id === id);
      if (!tpl) return;
      selectedId = id;
      previewChannel = tpl.channel || 'WhatsApp';
      renderTable(getFilteredRows());
      renderPreview(tpl, previewChannel);

      document.getElementById('detNameInput').value = tpl.name;
      document.getElementById('detChannelSelect').value = tpl.channel;
      document.getElementById('detCategorySelect').value = tpl.category;

      const isActive = tpl.status === 'Active';
      const badge = document.getElementById('detStatusBadge');
      badge.textContent = tpl.status;
      badge.className = isActive ? 'st-active' : 'st-inactive';
      document.getElementById('detStatusSwitch').classList.toggle('on', isActive);

      document.getElementById('detVarsWrap').innerHTML = (tpl.variables || []).map(v => `<span class="var-chip">${v}</span>`).join('');
      document.getElementById('detDescInput').value = tpl.description || '';
    }

    function switchPreviewChannel(ch) {
      previewChannel = ch;
      const tpl = allTemplates.find(t => t._id === selectedId);
      if (tpl) renderPreview(tpl, ch);
    }

    function toggleDetailsStatus() {
      const sw = document.getElementById('detStatusSwitch');
      const badge = document.getElementById('detStatusBadge');
      const isNowActive = !sw.classList.contains('on');
      sw.classList.toggle('on', isNowActive);
      badge.textContent = isNowActive ? 'Active' : 'Inactive';
      badge.className = isNowActive ? 'st-active' : 'st-inactive';
    }

    function saveTemplateDetails() {
      if (!selectedId) return;
      const name = document.getElementById('detNameInput').value.trim();
      const channel = document.getElementById('detChannelSelect').value;
      const category = document.getElementById('detCategorySelect').value;
      const status = document.getElementById('detStatusSwitch').classList.contains('on') ? 'Active' : 'Inactive';
      const description = document.getElementById('detDescInput').value.trim();

      fetch(`/api/admin/communications/templates/${selectedId}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ name, channel, category, status, description })
      })
      .then(r => r.json())
      .then(res => {
        if (res.success && res.templates) {
          allTemplates = res.templates;
          applyFilters();
          selectTemplate(selectedId);
          showToast(res.message);
        }
      });
    }

    function getFilteredRows() {
      const cat = document.getElementById('filterCategory').value;
      const q = (document.getElementById('inlineSearchInput').value || document.getElementById('topSearchInput').value || '').trim().toLowerCase();

      return allTemplates.filter(tpl => {
        if (activeChannelTab !== 'All' && tpl.channel !== activeChannelTab) return false;
        if (cat !== 'All Categories' && tpl.category !== cat) return false;
        if (q) {
          const hay = `${tpl.name} ${tpl.channel} ${tpl.category} ${tpl.description}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      });
    }

    function applyFilters() {
      const rows = getFilteredRows();
      renderTable(rows);
      document.getElementById('paginationSummary').textContent = `Showing 1 to ${rows.length} of 56 templates`;
    }

    function filterByChannelTab(btn, ch) {
      document.querySelectorAll('.subnav-tab').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      activeChannelTab = ch;
      applyFilters();
    }

    function submitCreateTemplate() {
      const name = document.getElementById('newTplName').value.trim() || 'Placement Interview Alert';
      const channel = document.getElementById('newTplChannel').value;
      const category = document.getElementById('newTplCategory').value;
      const bodyText = document.getElementById('newTplBody').value;

      fetch('/api/admin/communications/templates/create', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ name, channel, category, bodyText })
      })
      .then(r => r.json())
      .then(res => {
        closeModal('modalCreateTemplate');
        if (res.success && res.templates) {
          allTemplates = res.templates;
          if (res.template) selectedId = res.template._id;
          applyFilters();
          if (selectedId) selectTemplate(selectedId);
          showToast(res.message);
        }
      });
    }

    function copyTplText(id) {
      const tpl = allTemplates.find(t => t._id === id);
      if (tpl && navigator.clipboard) {
        navigator.clipboard.writeText(tpl.bodyText);
        showToast(`Copied "${tpl.name}" text to clipboard`);
      }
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
      fetch('/api/admin/communications/templates')
        .then(r => r.json())
        .then(res => {
          if (res.success && res.templates) {
            allTemplates = res.templates;
            if (allTemplates.length > 0) {
              selectedId = allTemplates[0]._id;
              applyFilters();
              selectTemplate(selectedId);
            }
          }
        });
    });
  </script>
</body>
</html>
"""

for fname in [
    'admin-communication-templates.html',
    'admin-comm-templates.html',
    'admin-communications-templates.html',
    'communication-templates.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-communication-templates.html and aliases successfully!")
