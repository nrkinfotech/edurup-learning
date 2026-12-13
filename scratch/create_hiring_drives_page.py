import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Hiring Drives | Companies & Mentors | Edurup Learning</title>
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
    .notif-badge-num {
      position: absolute;
      top: -2px;
      right: -2px;
      min-width: 16px;
      height: 16px;
      border-radius: 999px;
      background: #EF4444;
      color: #FFFFFF;
      font-size: 9.5px;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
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
      gap: 15px;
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

    .header-title-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      flex-wrap: wrap;
    }

    .page-title-box { display: flex; align-items: flex-start; gap: 12px; }
    .page-icon-badge {
      width: 40px;
      height: 40px;
      border-radius: 11px;
      background: #EFF6FF;
      color: #2563EB;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 19px;
      flex-shrink: 0;
    }

    .page-title-text h1 { font-size: 22px; font-weight: 800; color: var(--text-main); line-height: 1.2; }
    .page-title-text p { font-size: 13px; color: var(--text-muted); margin-top: 3px; }

    .btn-primary {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 10px 18px;
      border: none;
      border-radius: 10px;
      background: var(--primary);
      color: #FFFFFF;
      font-size: 13px;
      font-weight: 700;
      cursor: pointer;
      box-shadow: 0 4px 10px rgba(37, 99, 235, 0.25);
    }
    .btn-primary:hover { background: var(--primary-hover); }

    /* ---------------- 4 KPI CARDS ---------------- */
    .kpi-grid-4 {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 14px;
    }

    @media (max-width: 1180px) { .kpi-grid-4 { grid-template-columns: repeat(2, 1fr); } }
    @media (max-width: 580px) { .kpi-grid-4 { grid-template-columns: 1fr; } }

    .kpi-card {
      border-radius: 14px;
      padding: 15px 18px;
      display: flex;
      align-items: center;
      gap: 14px;
      border: 1px solid var(--border);
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .kc-blue { background: #F0F7FF; border-color: #DBEAFE; }
    .kc-green { background: #F0FDF4; border-color: #DCFCE7; }
    .kc-purple { background: #F5F3FF; border-color: #EDE9FE; }
    .kc-amber { background: #FFFBEB; border-color: #FEF3C7; }

    .kpi-icon-box {
      width: 44px;
      height: 44px;
      border-radius: 12px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 18px;
      flex-shrink: 0;
    }

    .ki-blue { background: #DBEAFE; color: #2563EB; }
    .ki-green { background: #DCFCE7; color: #16A34A; }
    .ki-purple { background: #EDE9FE; color: #7C3AED; }
    .ki-amber { background: #FEF3C7; color: #D97706; }

    .kpi-val { font-size: 22px; font-weight: 800; color: var(--text-main); line-height: 1.15; }
    .kpi-lbl { font-size: 12px; font-weight: 600; color: var(--text-muted); margin-top: 2px; }

    /* ---------------- 2-COLUMN WORKSPACE ---------------- */
    .workspace-grid {
      display: grid;
      grid-template-columns: 2.05fr 0.95fr;
      gap: 16px;
      align-items: start;
    }

    @media (max-width: 1220px) { .workspace-grid { grid-template-columns: 1fr; } }

    .left-col {
      display: flex;
      flex-direction: column;
      gap: 14px;
      min-width: 0;
    }

    .right-col {
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    /* Tabs */
    .tabs-row {
      display: flex;
      align-items: center;
      gap: 9px;
      flex-wrap: wrap;
    }

    .tab-btn {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      padding: 9px 15px;
      border-radius: 10px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
    }

    .tab-btn.active {
      background: var(--primary);
      border-color: var(--primary);
      color: #FFFFFF;
      box-shadow: 0 4px 10px rgba(37, 99, 235, 0.25);
    }

    /* Card */
    .panel-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 17px 19px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .card-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      margin-bottom: 13px;
      flex-wrap: wrap;
    }

    .card-title {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 15px;
      font-weight: 800;
      color: var(--text-main);
    }

    .card-title i { color: var(--primary); }

    .table-tools {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .mini-search {
      position: relative;
      width: 210px;
    }

    .mini-search i {
      position: absolute;
      left: 10px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-sub);
      font-size: 12px;
    }

    .mini-search input {
      width: 100%;
      padding: 7px 10px 7px 30px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12px;
      background: #FAFBFD;
      outline: none;
    }

    .btn-filter {
      padding: 7px 12px;
      border: 1px solid var(--border);
      border-radius: 8px;
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }

    /* Table */
    .table-wrap { overflow-x: auto; }
    .hd-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
      text-align: left;
    }

    .hd-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11px;
      padding: 9px 8px;
      border-bottom: 1px solid var(--border);
      background: #FAFBFD;
      white-space: nowrap;
    }

    .hd-table td {
      padding: 12px 8px;
      border-bottom: 1px solid var(--border-light);
      vertical-align: middle;
    }

    .comp-cell {
      display: flex;
      align-items: center;
      gap: 10px;
      min-width: 135px;
    }

    .comp-logo {
      width: 34px;
      height: 34px;
      border-radius: 9px;
      font-size: 11px;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .comp-name { font-weight: 700; font-size: 12.5px; color: var(--text-main); }
    .comp-sub { font-size: 10.5px; color: var(--text-muted); }

    .roles-cell {
      font-weight: 600;
      color: var(--text-main);
      font-size: 11.5px;
      line-height: 1.35;
      max-width: 165px;
    }

    .prog-pill {
      display: inline-block;
      padding: 3px 9px;
      border-radius: 999px;
      font-size: 10.5px;
      font-weight: 700;
      white-space: nowrap;
    }

    .date-cell {
      display: flex;
      align-items: flex-start;
      gap: 6px;
      white-space: nowrap;
    }
    .date-cell i { color: var(--text-muted); margin-top: 2px; font-size: 11px; }
    .date-main { font-weight: 700; font-size: 11.5px; color: var(--text-main); }
    .date-time { font-size: 10.5px; color: var(--text-muted); }

    .mode-cell {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      font-size: 11.5px;
      font-weight: 600;
      color: var(--text-main);
      white-space: nowrap;
    }
    .mode-cell i { color: var(--text-muted); font-size: 11px; }

    .st-pill {
      display: inline-block;
      padding: 3px 10px;
      border-radius: 7px;
      font-size: 10.5px;
      font-weight: 700;
      white-space: nowrap;
    }
    .st-live { background: #DCFCE7; color: #15803D; }
    .st-upcoming { background: #DBEAFE; color: #1D4ED8; }
    .st-completed { background: #F1F5F9; color: #475569; }

    .act-btn {
      background: none;
      border: none;
      color: var(--text-muted);
      cursor: pointer;
      font-size: 13px;
      padding: 3px 5px;
    }
    .act-btn:hover { color: var(--primary); }

    .pagination-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-top: 14px;
      font-size: 12px;
      color: var(--text-muted);
      flex-wrap: wrap;
      gap: 10px;
    }

    .pg-btns { display: flex; gap: 5px; align-items: center; }
    .pg-btn {
      width: 29px;
      height: 29px;
      border-radius: 7px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
    }
    .pg-btn.active { background: var(--primary); border-color: var(--primary); color: #FFFFFF; }

    /* Right Widgets */
    .qa-stack {
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .qa-btn {
      width: 100%;
      padding: 9.5px 13px;
      border: 1px solid var(--border);
      border-radius: 10px;
      background: #FAFBFD;
      color: var(--text-main);
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 10px;
      transition: all 0.15s;
    }
    .qa-btn:hover { background: #EFF6FF; border-color: #93C5FD; color: var(--primary); }
    .qa-btn i { color: var(--primary); width: 16px; text-align: center; }

    .funnel-layout {
      display: flex;
      align-items: center;
      gap: 16px;
    }

    .funnel-graphic {
      width: 96px;
      flex-shrink: 0;
      display: flex;
      flex-direction: column;
      align-items: center;
    }

    .funnel-legend {
      flex: 1;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .leg-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 12px;
    }

    .leg-lbl { display: flex; align-items: center; gap: 7px; font-weight: 600; color: var(--text-muted); }
    .leg-dot { width: 8px; height: 8px; border-radius: 50%; }
    .leg-val { font-weight: 800; color: var(--text-main); }

    .next-drive-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 16px 18px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .next-drive-head {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 14px;
      font-weight: 800;
      color: var(--text-main);
      margin-bottom: 11px;
    }
    .next-drive-head i { color: #F97316; }

    .next-company {
      font-size: 17px;
      font-weight: 800;
      color: #0284C7;
      margin-bottom: 8px;
    }

    .next-meta {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
      font-size: 11.5px;
      color: var(--text-muted);
      font-weight: 600;
      margin-bottom: 13px;
    }
    .next-meta span {
      display: inline-flex;
      align-items: center;
      gap: 5px;
    }

    .btn-next-details {
      width: 100%;
      padding: 9px 14px;
      border-radius: 9px;
      border: 1px solid #BFDBFE;
      background: #EFF6FF;
      color: #1D4ED8;
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
    }
    .btn-next-details:hover { background: #DBEAFE; }

    /* Modals */
    .modal-backdrop {
      position: fixed;
      inset: 0;
      background: rgba(15, 23, 42, 0.55);
      display: none;
      align-items: center;
      justify-content: center;
      z-index: 999;
      padding: 16px;
    }
    .modal-backdrop.open { display: flex; }

    .modal-card {
      background: #FFFFFF;
      border-radius: 16px;
      width: 100%;
      max-width: 520px;
      padding: 22px;
      box-shadow: 0 20px 50px rgba(15, 23, 42, 0.25);
      display: flex;
      flex-direction: column;
      gap: 12px;
    }
    .modal-head { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--border-light); padding-bottom: 10px; }
    .modal-close { background: none; border: none; font-size: 18px; color: var(--text-muted); cursor: pointer; }
    .f-grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
    .m-field { display: flex; flex-direction: column; gap: 5px; }
    .m-field label { font-size: 11.5px; font-weight: 700; color: var(--text-main); }
    .m-field input, .m-field select, .m-field textarea {
      padding: 8px 10px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12.5px;
      outline: none;
      font-family: inherit;
    }

    .detail-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 10px;
      background: #F8FAFC;
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 12px;
    }
    .detail-item span { display: block; font-size: 10.5px; color: var(--text-muted); font-weight: 600; }
    .detail-item strong { font-size: 12.5px; color: var(--text-main); font-weight: 700; }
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
          <input type="text" id="topSearchInput" placeholder="Search students, courses, companies, drives..." onkeyup="onSearch(this.value)">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('3 live hiring drives currently accepting applications')" title="Notifications">
          <i class="fa-regular fa-bell"></i>
          <span class="notif-badge-num">3</span>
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

      <div class="breadcrumbs">
        <a href="admin-dashboard.html"><i class="fa-solid fa-house"></i></a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <a href="admin-companies.html">Companies & Mentors</a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <span class="current">Hiring Drives</span>
      </div>

      <div class="header-title-bar">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-regular fa-calendar-check"></i>
          </div>
          <div class="page-title-text">
            <h1>Company Hiring Drives</h1>
            <p>Plan, manage and track campus & virtual hiring drives with our partner companies.</p>
          </div>
        </div>

        <button class="btn-primary" onclick="openCreateModal()">
          <i class="fa-solid fa-plus"></i> Create Hiring Drive
        </button>
      </div>

      <!-- 4 KPI CARDS -->
      <div class="kpi-grid-4">
        <div class="kpi-card kc-blue">
          <div class="kpi-icon-box ki-blue"><i class="fa-regular fa-building"></i></div>
          <div>
            <div class="kpi-val" id="kpiTotal">42</div>
            <div class="kpi-lbl">Total Hiring Drives</div>
          </div>
        </div>

        <div class="kpi-card kc-green">
          <div class="kpi-icon-box ki-green"><i class="fa-regular fa-calendar-days"></i></div>
          <div>
            <div class="kpi-val" id="kpiUpcoming">12</div>
            <div class="kpi-lbl">Upcoming Drives</div>
          </div>
        </div>

        <div class="kpi-card kc-purple">
          <div class="kpi-icon-box ki-purple"><i class="fa-solid fa-tower-broadcast"></i></div>
          <div>
            <div class="kpi-val" id="kpiLive">3</div>
            <div class="kpi-lbl">Live Drives</div>
          </div>
        </div>

        <div class="kpi-card kc-amber">
          <div class="kpi-icon-box ki-amber"><i class="fa-solid fa-shield-halved"></i></div>
          <div>
            <div class="kpi-val" id="kpiCompleted">27</div>
            <div class="kpi-lbl">Completed Drives</div>
          </div>
        </div>
      </div>

      <!-- MAIN WORKSPACE -->
      <div class="workspace-grid">

        <!-- LEFT COL -->
        <div class="left-col">

          <div class="tabs-row">
            <button class="tab-btn active" onclick="switchTab(this, 'All')">
              <i class="fa-regular fa-calendar"></i> All Drives (<span id="cntAll">42</span>)
            </button>
            <button class="tab-btn" onclick="switchTab(this, 'Upcoming')">
              <i class="fa-regular fa-calendar-plus"></i> Upcoming (<span id="cntUpcoming">12</span>)
            </button>
            <button class="tab-btn" onclick="switchTab(this, 'Live')">
              <i class="fa-solid fa-tower-broadcast"></i> Live (<span id="cntLive">3</span>)
            </button>
            <button class="tab-btn" onclick="switchTab(this, 'Completed')">
              <i class="fa-regular fa-circle-check"></i> Completed (<span id="cntCompleted">27</span>)
            </button>
          </div>

          <div class="panel-card">
            <div class="card-head">
              <div class="card-title"><i class="fa-regular fa-building"></i> <span id="tableHeading">Hiring Drives</span></div>

              <div class="table-tools">
                <div class="mini-search">
                  <i class="fa-solid fa-magnifying-glass"></i>
                  <input type="text" id="tableSearchInput" placeholder="Search hiring drives..." onkeyup="onSearch(this.value)">
                </div>
                <button class="btn-filter" onclick="cycleModeFilter()">
                  <i class="fa-solid fa-filter"></i> <span id="filterLbl">Filter</span>
                </button>
              </div>
            </div>

            <div class="table-wrap">
              <table class="hd-table">
                <thead>
                  <tr>
                    <th>Company</th>
                    <th>Job Role(s)</th>
                    <th>Eligible Programs</th>
                    <th>Drive Date</th>
                    <th>Mode</th>
                    <th>Status</th>
                    <th>Applied</th>
                    <th>Actions</th>
                  </tr>
                </thead>
                <tbody id="drivesBody"></tbody>
              </table>
            </div>

            <div class="pagination-row">
              <div id="pgSummary">Showing 1 – 5 of 42 drives</div>
              <div class="pg-btns" id="pgControls"></div>
            </div>
          </div>

        </div>

        <!-- RIGHT COL -->
        <div class="right-col">

          <!-- Quick Actions -->
          <div class="panel-card">
            <div class="card-head" style="margin-bottom:10px;">
              <div class="card-title"><i class="fa-solid fa-bolt"></i> Quick Actions</div>
            </div>

            <div class="qa-stack">
              <button class="qa-btn" onclick="openCreateModal()"><i class="fa-solid fa-plus"></i> Create Hiring Drive</button>
              <button class="qa-btn" onclick="openInviteModal()"><i class="fa-regular fa-building"></i> Invite Company Partner</button>
              <button class="qa-btn" onclick="openNotifyModal()"><i class="fa-solid fa-users"></i> Notify Eligible Students</button>
              <button class="qa-btn" onclick="window.location.href='admin-placement-reports.html'"><i class="fa-solid fa-chart-column"></i> Drive Reports</button>
            </div>
          </div>

          <!-- Hiring Drive Funnel -->
          <div class="panel-card">
            <div class="card-head" style="margin-bottom:12px;">
              <div class="card-title"><i class="fa-solid fa-filter"></i> Hiring Drive Funnel</div>
            </div>

            <div class="funnel-layout">
              <div class="funnel-graphic" aria-hidden="true">
                <svg width="92" height="96" viewBox="0 0 92 96" fill="none" xmlns="http://www.w3.org/2000/svg">
                  <path d="M4 6H88L79 26H13L4 6Z" fill="#2563EB"/>
                  <path d="M15 29H77L68 49H24L15 29Z" fill="#6366F1"/>
                  <path d="M26 52H66L58 70H34L26 52Z" fill="#22C55E"/>
                  <path d="M36 73H56L50 90H42L36 73Z" fill="#38BDF8"/>
                </svg>
              </div>

              <div class="funnel-legend">
                <div class="leg-row">
                  <span class="leg-lbl"><span class="leg-dot" style="background:#2563EB;"></span> Eligible Students</span>
                  <span class="leg-val" id="fnEligible">412</span>
                </div>
                <div class="leg-row">
                  <span class="leg-lbl"><span class="leg-dot" style="background:#6366F1;"></span> Applied</span>
                  <span class="leg-val" id="fnApplied">286</span>
                </div>
                <div class="leg-row">
                  <span class="leg-lbl"><span class="leg-dot" style="background:#22C55E;"></span> Shortlisted</span>
                  <span class="leg-val" id="fnShortlisted">128</span>
                </div>
                <div class="leg-row">
                  <span class="leg-lbl"><span class="leg-dot" style="background:#38BDF8;"></span> Selected</span>
                  <span class="leg-val" id="fnSelected">54</span>
                </div>
              </div>
            </div>
          </div>

          <!-- Next Hiring Drive -->
          <div class="next-drive-card">
            <div class="next-drive-head">
              <i class="fa-regular fa-calendar"></i> Next Hiring Drive
            </div>
            <div class="next-company" id="nextDriveCompany">Infosys</div>
            <div class="next-meta">
              <span><i class="fa-regular fa-calendar"></i> <span id="nextDriveDate">Dec 28, 2026</span></span>
              <span>|</span>
              <span><span id="nextDriveTime">11:00 AM</span></span>
              <span>|</span>
              <span><i class="fa-solid fa-video"></i> <span id="nextDriveMode">Virtual</span></span>
            </div>
            <button class="btn-next-details" onclick="openNextDriveDetails()">
              View Details <i class="fa-solid fa-arrow-right"></i>
            </button>
          </div>

        </div>
      </div>
    </div>
  </main>

  <!-- CREATE / EDIT HIRING DRIVE MODAL -->
  <div class="modal-backdrop" id="driveModal">
    <div class="modal-card">
      <div class="modal-head">
        <h3 id="modalTitle" style="font-size:16px;font-weight:800;">Create Hiring Drive</h3>
        <button class="modal-close" onclick="closeModal('driveModal')">&times;</button>
      </div>
      <input type="hidden" id="editId">
      <div class="f-grid-2">
        <div class="m-field">
          <label>Company Name *</label>
          <input type="text" id="fCompany" placeholder="e.g., Infosys">
        </div>
        <div class="m-field">
          <label>Company Subtitle (Optional)</label>
          <input type="text" id="fCompanySub" placeholder="e.g., Tata Consultancy Services">
        </div>
      </div>
      <div class="m-field">
        <label>Job Role(s) *</label>
        <input type="text" id="fRoles" placeholder="e.g., Data Analyst, BI Analyst">
      </div>
      <div class="f-grid-2">
        <div class="m-field">
          <label>Eligible Programs</label>
          <select id="fProgram">
            <option value="Data Analytics">Data Analytics</option>
            <option value="Data Science">Data Science</option>
            <option value="Full Stack Dev">Full Stack Dev</option>
            <option value="Digital Marketing">Digital Marketing</option>
          </select>
        </div>
        <div class="m-field">
          <label>Status</label>
          <select id="fStatus">
            <option value="Upcoming">Upcoming</option>
            <option value="Live">Live</option>
            <option value="Completed">Completed</option>
          </select>
        </div>
        <div class="m-field">
          <label>Drive Date</label>
          <input type="text" id="fDate" value="Jan 20, 2027">
        </div>
        <div class="m-field">
          <label>Drive Time</label>
          <input type="text" id="fTime" value="10:00 AM">
        </div>
        <div class="m-field">
          <label>Mode</label>
          <select id="fMode">
            <option value="Virtual">Virtual</option>
            <option value="Onsite">Onsite</option>
            <option value="Hybrid">Hybrid</option>
          </select>
        </div>
        <div class="m-field">
          <label>Package (LPA)</label>
          <input type="text" id="fPackage" value="6.5 LPA">
        </div>
      </div>
      <div class="m-field">
        <label>Notes / Selection Process</label>
        <input type="text" id="fNotes" placeholder="Aptitude test + technical & HR round">
      </div>
      <div style="display:flex;justify-content:flex-end;gap:8px;margin-top:6px;">
        <button class="btn-filter" onclick="closeModal('driveModal')">Cancel</button>
        <button class="btn-primary" onclick="saveDrive()">Save Hiring Drive</button>
      </div>
    </div>
  </div>

  <!-- VIEW DETAILS MODAL -->
  <div class="modal-backdrop" id="detailsModal">
    <div class="modal-card">
      <div class="modal-head">
        <h3 id="detTitle" style="font-size:16px;font-weight:800;">Hiring Drive Details</h3>
        <button class="modal-close" onclick="closeModal('detailsModal')">&times;</button>
      </div>
      <div class="detail-grid" id="detBody"></div>
      <div style="font-size:12px;color:var(--text-muted);line-height:1.5;" id="detNotes"></div>
      <div style="display:flex;justify-content:space-between;gap:8px;margin-top:4px;">
        <button class="btn-filter" style="color:#DC2626;border-color:#FECACA;" onclick="deleteCurrentDrive()"><i class="fa-regular fa-trash-can"></i> Delete</button>
        <div style="display:flex;gap:8px;">
          <button class="btn-filter" onclick="closeModal('detailsModal')">Close</button>
          <button class="btn-primary" onclick="editFromDetails()"><i class="fa-solid fa-pen"></i> Edit Drive</button>
        </div>
      </div>
    </div>
  </div>

  <!-- NOTIFY STUDENTS MODAL -->
  <div class="modal-backdrop" id="notifyModal">
    <div class="modal-card">
      <div class="modal-head">
        <h3 style="font-size:16px;font-weight:800;">Notify Eligible Students</h3>
        <button class="modal-close" onclick="closeModal('notifyModal')">&times;</button>
      </div>
      <div class="m-field">
        <label>Target Drive</label>
        <select id="nDriveSelect"></select>
      </div>
      <div class="m-field">
        <label>Channel</label>
        <select id="nChannel">
          <option>Email + WhatsApp + Portal Alert</option>
          <option>WhatsApp Broadcast</option>
          <option>Email Notification</option>
        </select>
      </div>
      <div class="m-field">
        <label>Message Preview</label>
        <textarea rows="3" id="nMsg">Applications are open for the upcoming Hiring Drive! Please update your resume and confirm your slot in the student portal.</textarea>
      </div>
      <div style="display:flex;justify-content:flex-end;gap:8px;">
        <button class="btn-filter" onclick="closeModal('notifyModal')">Cancel</button>
        <button class="btn-primary" onclick="sendNotifications()"><i class="fa-regular fa-paper-plane"></i> Send Alert</button>
      </div>
    </div>
  </div>

  <!-- INVITE COMPANY PARTNER MODAL -->
  <div class="modal-backdrop" id="inviteModal">
    <div class="modal-card">
      <div class="modal-head">
        <h3 style="font-size:16px;font-weight:800;">Invite Company Partner</h3>
        <button class="modal-close" onclick="closeModal('inviteModal')">&times;</button>
      </div>
      <div class="m-field">
        <label>Company Name</label>
        <input type="text" id="invName" placeholder="e.g., Cognizant">
      </div>
      <div class="m-field">
        <label>HR / Recruiter Email</label>
        <input type="email" id="invEmail" placeholder="campus@company.com">
      </div>
      <div style="display:flex;justify-content:flex-end;gap:8px;">
        <button class="btn-filter" onclick="closeModal('inviteModal')">Cancel</button>
        <button class="btn-primary" onclick="sendInvite()">Send Invitation</button>
      </div>
    </div>
  </div>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let allDrives = [];
    let nextDriveObj = null;
    let activeTab = 'All';
    let searchTerm = '';
    let modeFilter = 'All';
    let currentPage = 1;
    const PAGE_SIZE = 5;
    let viewingId = null;

    const PROG_STYLES = {
      'Data Analytics': 'background:#DBEAFE;color:#1D4ED8;',
      'Data Science': 'background:#EDE9FE;color:#6D28D9;',
      'Full Stack Dev': 'background:#E0F2FE;color:#0369A1;',
      'Digital Marketing': 'background:#FFEDD5;color:#EA580C;'
    };

    function switchTab(btn, tab) {
      document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
      activeTab = tab;
      currentPage = 1;
      renderTable();
    }

    function onSearch(val) {
      searchTerm = (val || '').trim().toLowerCase();
      document.getElementById('topSearchInput').value = val;
      document.getElementById('tableSearchInput').value = val;
      currentPage = 1;
      renderTable();
    }

    function cycleModeFilter() {
      const order = ['All', 'Virtual', 'Onsite', 'Hybrid'];
      modeFilter = order[(order.indexOf(modeFilter) + 1) % order.length];
      document.getElementById('filterLbl').textContent = modeFilter === 'All' ? 'Filter' : modeFilter;
      currentPage = 1;
      renderTable();
    }

    function statusClass(status) {
      if (status === 'Live') return 'st-live';
      if (status === 'Completed') return 'st-completed';
      return 'st-upcoming';
    }

    function modeIcon(mode) {
      if (mode === 'Onsite') return 'fa-location-dot';
      if (mode === 'Hybrid') return 'fa-building-user';
      return 'fa-video';
    }

    function renderTable() {
      const filtered = allDrives.filter(d => {
        if (activeTab !== 'All' && d.status !== activeTab) return false;
        if (modeFilter !== 'All' && d.mode !== modeFilter) return false;
        if (searchTerm) {
          const hay = `${d.company} ${d.companySub} ${d.jobRoles} ${d.eligiblePrograms} ${d.mode} ${d.status}`.toLowerCase();
          if (!hay.includes(searchTerm)) return false;
        }
        return true;
      });

      const total = filtered.length;
      const totalPages = Math.max(1, Math.ceil(total / PAGE_SIZE));
      if (currentPage > totalPages) currentPage = totalPages;
      const startIdx = (currentPage - 1) * PAGE_SIZE;
      const pageRows = filtered.slice(startIdx, startIdx + PAGE_SIZE);

      const tbody = document.getElementById('drivesBody');
      tbody.innerHTML = pageRows.length === 0
        ? '<tr><td colspan="8" style="text-align:center;padding:24px;color:var(--text-muted);">No matching hiring drives found.</td></tr>'
        : pageRows.map(d => `
          <tr>
            <td>
              <div class="comp-cell">
                <span class="comp-logo" style="background:${d.logoBg || '#EFF6FF'};color:${d.logoColor || '#2563EB'};">${d.logoCode || 'HD'}</span>
                <div>
                  <div class="comp-name">${d.company}</div>
                  ${d.companySub ? `<div class="comp-sub">${d.companySub}</div>` : ''}
                </div>
              </div>
            </td>
            <td><div class="roles-cell">${d.jobRoles}</div></td>
            <td><span class="prog-pill" style="${PROG_STYLES[d.eligiblePrograms] || 'background:#EFF6FF;color:#2563EB;'}">${d.eligiblePrograms}</span></td>
            <td>
              <div class="date-cell">
                <i class="fa-regular fa-calendar"></i>
                <div>
                  <div class="date-main">${d.driveDate}</div>
                  <div class="date-time">${d.driveTime}</div>
                </div>
              </div>
            </td>
            <td><span class="mode-cell"><i class="fa-solid ${modeIcon(d.mode)}"></i> ${d.mode}</span></td>
            <td><span class="st-pill ${statusClass(d.status)}">${d.status}</span></td>
            <td style="font-weight:700;color:var(--text-main);">${d.appliedCount}</td>
            <td style="white-space:nowrap;">
              <button class="act-btn" title="View Details" onclick="openDetailsModal('${d._id}')"><i class="fa-regular fa-eye"></i></button>
              <button class="act-btn" title="Edit Drive" onclick="openEditModal('${d._id}')"><i class="fa-solid fa-ellipsis-vertical"></i></button>
            </td>
          </tr>
        `).join('');

      const dispTotal = activeTab === 'All' && !searchTerm && modeFilter === 'All'
        ? document.getElementById('cntAll').textContent
        : total;
      document.getElementById('pgSummary').textContent =
        `Showing ${total ? startIdx + 1 : 0} – ${startIdx + pageRows.length} of ${dispTotal} drives`;

      let pgHtml = `<button class="pg-btn" onclick="goPage(${Math.max(1, currentPage - 1)})"><i class="fa-solid fa-chevron-left"></i></button>`;
      for (let p = 1; p <= totalPages; p++) {
        pgHtml += `<button class="pg-btn ${p === currentPage ? 'active' : ''}" onclick="goPage(${p})">${p}</button>`;
      }
      pgHtml += `<button class="pg-btn" onclick="goPage(${Math.min(totalPages, currentPage + 1)})"><i class="fa-solid fa-chevron-right"></i></button>`;
      document.getElementById('pgControls').innerHTML = pgHtml;
    }

    function goPage(p) { currentPage = p; renderTable(); }

    function closeModal(id) { document.getElementById(id).classList.remove('open'); }

    function openCreateModal() {
      document.getElementById('modalTitle').textContent = 'Create Hiring Drive';
      document.getElementById('editId').value = '';
      document.getElementById('fCompany').value = '';
      document.getElementById('fCompanySub').value = '';
      document.getElementById('fRoles').value = '';
      document.getElementById('fProgram').value = 'Data Analytics';
      document.getElementById('fStatus').value = 'Upcoming';
      document.getElementById('fDate').value = 'Jan 20, 2027';
      document.getElementById('fTime').value = '10:00 AM';
      document.getElementById('fMode').value = 'Virtual';
      document.getElementById('fPackage').value = '6.5 LPA';
      document.getElementById('fNotes').value = '';
      document.getElementById('driveModal').classList.add('open');
    }

    function openEditModal(id) {
      const d = allDrives.find(x => x._id === id);
      if (!d) return;
      document.getElementById('modalTitle').textContent = `Edit Hiring Drive – ${d.company}`;
      document.getElementById('editId').value = d._id;
      document.getElementById('fCompany').value = d.company;
      document.getElementById('fCompanySub').value = d.companySub || '';
      document.getElementById('fRoles').value = d.jobRoles;
      document.getElementById('fProgram').value = d.eligiblePrograms;
      document.getElementById('fStatus').value = d.status;
      document.getElementById('fDate').value = d.driveDate;
      document.getElementById('fTime').value = d.driveTime;
      document.getElementById('fMode').value = d.mode;
      document.getElementById('fPackage').value = d.packageLpa || '6.5 LPA';
      document.getElementById('fNotes').value = d.notes || '';
      document.getElementById('driveModal').classList.add('open');
    }

    function saveDrive() {
      const id = document.getElementById('editId').value;
      const payload = {
        company: document.getElementById('fCompany').value.trim(),
        companySub: document.getElementById('fCompanySub').value.trim(),
        jobRoles: document.getElementById('fRoles').value.trim(),
        eligiblePrograms: document.getElementById('fProgram').value,
        status: document.getElementById('fStatus').value,
        driveDate: document.getElementById('fDate').value.trim(),
        driveTime: document.getElementById('fTime').value.trim(),
        mode: document.getElementById('fMode').value,
        packageLpa: document.getElementById('fPackage').value.trim(),
        notes: document.getElementById('fNotes').value.trim()
      };
      if (!payload.company || !payload.jobRoles) {
        showToast('Company name and job roles are required');
        return;
      }

      const url = id ? `/api/admin/hiring-drives/${id}` : '/api/admin/hiring-drives/create';
      const method = id ? 'PUT' : 'POST';
      fetch(url, {
        method,
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      })
      .then(r => r.json())
      .then(res => {
        if (res.success) {
          closeModal('driveModal');
          showToast(res.message);
          loadHiringDrives();
        } else {
          showToast(res.message || 'Could not save hiring drive');
        }
      });
    }

    function openDetailsModal(id) {
      const d = allDrives.find(x => x._id === id);
      if (!d) return;
      viewingId = id;
      document.getElementById('detTitle').textContent = `${d.company} – Hiring Drive`;
      document.getElementById('detBody').innerHTML = `
        <div class="detail-item"><span>Job Role(s)</span><strong>${d.jobRoles}</strong></div>
        <div class="detail-item"><span>Eligible Program</span><strong>${d.eligiblePrograms}</strong></div>
        <div class="detail-item"><span>Date & Time</span><strong>${d.driveDate} · ${d.driveTime}</strong></div>
        <div class="detail-item"><span>Mode & Status</span><strong>${d.mode} (${d.status})</strong></div>
        <div class="detail-item"><span>Applied / Eligible</span><strong>${d.appliedCount} / ${d.eligibleCount || 120}</strong></div>
        <div class="detail-item"><span>CTC / Package</span><strong>${d.packageLpa || '6.5 LPA'}</strong></div>
      `;
      document.getElementById('detNotes').textContent = d.notes || 'Standard campus / virtual screening process.';
      document.getElementById('detailsModal').classList.add('open');
    }

    function openNextDriveDetails() {
      if (nextDriveObj && nextDriveObj._id) {
        openDetailsModal(nextDriveObj._id);
      } else if (allDrives.length) {
        openDetailsModal(allDrives[0]._id);
      }
    }

    function editFromDetails() {
      closeModal('detailsModal');
      if (viewingId) openEditModal(viewingId);
    }

    function deleteCurrentDrive() {
      if (!viewingId) return;
      fetch(`/api/admin/hiring-drives/${viewingId}`, { method: 'DELETE' })
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            closeModal('detailsModal');
            showToast(res.message);
            loadHiringDrives();
          }
        });
    }

    function openNotifyModal() {
      const sel = document.getElementById('nDriveSelect');
      sel.innerHTML = allDrives.map(d => `<option value="${d.company}">${d.company} — ${d.jobRoles} (${d.driveDate})</option>`).join('');
      document.getElementById('notifyModal').classList.add('open');
    }

    function sendNotifications() {
      const target = document.getElementById('nDriveSelect').value;
      closeModal('notifyModal');
      showToast(`Notification queued for eligible students (${target})`);
    }

    function openInviteModal() {
      document.getElementById('invName').value = '';
      document.getElementById('invEmail').value = '';
      document.getElementById('inviteModal').classList.add('open');
    }

    function sendInvite() {
      const name = document.getElementById('invName').value.trim();
      if (!name) {
        showToast('Enter company name to invite');
        return;
      }
      closeModal('inviteModal');
      showToast(`Hiring Drive invitation sent to ${name}`);
    }

    function loadHiringDrives() {
      fetch('/api/admin/hiring-drives')
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            allDrives = res.drives || [];
            if (res.kpis) {
              document.getElementById('kpiTotal').textContent = res.kpis.totalDrives;
              document.getElementById('kpiUpcoming').textContent = res.kpis.upcomingDrives;
              document.getElementById('kpiLive').textContent = res.kpis.liveDrives;
              document.getElementById('kpiCompleted').textContent = res.kpis.completedDrives;
              document.getElementById('cntAll').textContent = res.kpis.totalDrives;
              document.getElementById('cntUpcoming').textContent = res.kpis.upcomingDrives;
              document.getElementById('cntLive').textContent = res.kpis.liveDrives;
              document.getElementById('cntCompleted').textContent = res.kpis.completedDrives;
            }
            if (res.funnel) {
              document.getElementById('fnEligible').textContent = res.funnel.eligible;
              document.getElementById('fnApplied').textContent = res.funnel.applied;
              document.getElementById('fnShortlisted').textContent = res.funnel.shortlisted;
              document.getElementById('fnSelected').textContent = res.funnel.selected;
            }
            if (res.nextDrive) {
              nextDriveObj = res.nextDrive;
              document.getElementById('nextDriveCompany').textContent = res.nextDrive.company;
              document.getElementById('nextDriveDate').textContent = res.nextDrive.driveDate;
              document.getElementById('nextDriveTime').textContent = res.nextDrive.driveTime;
              document.getElementById('nextDriveMode').textContent = res.nextDrive.mode;
            }
            renderTable();
          }
        });
    }

    window.addEventListener('DOMContentLoaded', loadHiringDrives);
  </script>
</body>
</html>
"""

for fname in [
    'admin-hiring-drives.html',
    'admin-companies-hiring-drives.html',
    'hiring-drives.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-hiring-drives.html and aliases successfully!")
